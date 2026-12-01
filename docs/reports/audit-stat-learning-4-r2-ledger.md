# Claim ledger: stat-learning Level 4, audit round 2 (blind)

Written by `docs/reports/stat-learning-L4-concepts-r2.py --ledger`. One row per key, slip value, accept line, option, hint, why, explain, feedback and summary line of l15 to l19, review-4, homework-4, problems-4 and the four fluency files, plus one row per replayed wrong program.

Rows: 1652. Verdicts: correct 1647, imprecise 3, misleading 2.

## Basis codes

Each row names what kind of line it is, the basis code of its screen or item, and how many script checks read that screen or item.

| code | source, derivation or simulation |
|---|---|
| B1 | read against the screens of the same file that it summarises, each of which has its own rows |
| B2 | ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC; derivation: distance abs(w.x + b) / norm(w), margin 1 / norm(w); hard-margin SVC on the six loans (script l15) |
| B3 | ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC (ISLP 9.2.2: its C is a budget, scikit-learn C a cost); table refitted; 25 fresh make_street seeds (script l15) |
| B4 | ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC (9.3.2 kernels); every figure refitted on make_rings(300, 7) and tested on seed 8 (script l15) |
| B5 | ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10; validation scores refitted; tie at C = 100 confirmed; 25 fresh ring pairs for the tie rule; mutants replayed (script l15, mutants) |
| B6 | ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC; each summary claim is the checked claim of screens 0 to 8 |
| B7 | ISLP 12.4.2 (scaling) and 9.3; 40/0.3; refit with one column times 100; 20 fresh seeds (script l15) |
| B8 | ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6; the two steps run by hand and in code; best inertia by enumeration of the sorted cuts; NumPy mean of an empty slice is nan; scikit-learn relocates empty clusters (_k_means_lloyd) (script l16) |
| B9 | ISLP 12.4.2 (scaling the features); KMeans refitted raw (10 and 200 starts) and scaled; 40 fresh make_stocks seeds (script l16) |
| B10 | ISLP 12.4.2 (hierarchical clustering, linkages, dendrogram); SciPy linkage on the screen matrix, cut at 0.70 with fcluster; the drawn segments read back (script l16) |
| B11 | ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6; scaled inertias refitted for the shares and for make_noise(300, 4) (script l16) |
| B12 | derivation: S'(c) = -2 sum(x - c) = 0 at the mean, S'' = 2n > 0; monotone objective on finitely many partitions (ESL 14.3.6) |
| B13 | C(20, 2) = 190, C(60, 2) = 1770; pairs trading needs a cointegration test on fresh data (Tsay, Analysis of Financial Time Series 8.6) |
| B14 | ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6; ISLP 12.4.2 (hierarchical clustering, linkages, dendrogram) |
| B15 | ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5 (XOR is not linearly separable: Deep Learning 6.1); forward pass and counts recomputed (script l17) |
| B16 | ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5; slopes by central finite difference of the screen's loss; the step replayed at 0.1 and 0.5 (script l17) |
| B17 | MLPClassifier refitted for seeds 0 to 19 at 2, 3 and 8 units, natively and in Pyodide 0.27.7 (script l17 and --pyodide); a ReLU unit is one hinge line |
| B18 | ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10; noise table refitted natively (within 4 rows) and in Pyodide (exact); 64 units on noise; 10-16-16-1 on 12 noise samples (script l17) |
| B19 | ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5 |
| B20 | ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer (truncated power basis, ISLP 7.4.3); least-squares fits on make_impact(200, 21) repeated (script l18) |
| B21 | ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer; rank of the truncated power basis is K + 4; SplineTransformer returns n_knots + degree - 1 columns (script l18) |
| B22 | ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer; ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10; bars, validation split, linear extrapolation and the ridge fit repeated (script l18) |
| B23 | ISLP 7.7 (additive models miss interactions unless a term is added); fits repeated; 25 fresh seed pairs (script l18) |
| B24 | square-root impact law (Almgren, Thum, Hauptmann, Li 2005); saving f(s) - f(s/2) of the fitted 5-knot spline solved with brentq (script l18) |
| B25 | ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer; nested knot sets checked on 200 random cases (script l18) |
| B26 | ISLP 2.2 and ESL 2.5 (curse of dimension for nearest neighbours); every cell refitted; fresh seed pairs per problem (script l19, --pyodide for the network cells) |
| B27 | one-sample z statistic for a proportion under the null rate (Casella and Berger 10.3); base rate read from make_noise(300, 5) (script l19) |
| B28 | each learner refitted with one feature times 1000 and no scaler; a B-spline basis built from the feature's own range is invariant to an affine change of units (script l19) |
| B29 | ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10; validation scores refitted; mutants replayed in Pyodide (script l19, mutants) |
| B30 | ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10; ISLP 2.2.2 (bias-variance trade-off); the table refitted (script l19) |
| B31 | recomputed in script review(): ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC; ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6; ISLP 12.4.2 (hierarchical clustering, linkages, dendrogram); one-sample z statistic for a proportion under the null rate (Casella and Berger 10.3) |
| B32 | recomputed in script homework(): ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC; ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer; ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5; one-sample z statistic for a proportion under the null rate (Casella and Berger 10.3) |
| B33 | recomputed in script problems(), each slip from the mistake its line names: ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC; ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6; ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5; one-sample z statistic for a proportion under the null rate (Casella and Berger 10.3) |
| B34 | 150 random draws against an independent calculation, slips kept out of the key band (script fluency()) |

## Rows

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l15-widest-street | `objectives[0]` | Fit a support vector machine, read its margin and support vectors, and bend the boundary with a kernel. | correct | statement; basis B1; 0 script checks on this node |
| l15-widest-street | `objectives[1]` | Explain what the cost $C$ and the reach $\gamma$ trade, and choose them on a validation split. | correct | statement; basis B1; 0 script checks on this node |
| l15-widest-street | `screens[0].prose` | Six past loans on two credit scores, both standardised. Three defaulted and three repaid. Many lines separate ... | correct | statement; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].question` | Set the slope and intercept of your line to make the empty street as wide as you can. | correct | statement; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].widget.check` | 2*min(m+b-1, b-1, 2*m+b, 3-3*m-b, 3-4*m-b, 5-3*m-b)/sqrt(m*m+1) | correct | statement; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].widget.value` | 2.828 | correct | key, recomputed; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].widget.wrong[0].check` | min(m+b-1, b-1, 2*m+b, 3-3*m-b, 3-4*m-b, 5-3*m-b) <= 0 | correct | statement; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].hints[0].text` | The street ends at the first loan it touches on either side. | correct | hint, followed step by step; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].hints[1].text` | Three loans sit closest to the gap: $(1, 1)$, $(2, 0)$ and $(3, 3)$. | correct | hint, followed step by step; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].hints[2].text` | Run the line through the middle of that gap, parallel to the line from $(1, 1)$ to $(2, 0)$: slope $-1$, inter... | correct | hint, followed step by step; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].feedback.correct` | A street $2\sqrt{2} \approx 2.83$ wide, almost three times the vertical line's. | correct | feedback line; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].feedback.generic` | Wider is possible. Watch which loan touches the street first and tilt away from it. | correct | feedback line; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].feedback.byKey.crosses` | Your line has loans of both kinds on one side, so there is no street at all. Move it into the gap first. | correct | feedback line; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].feedback.byKey.off` | Your street is narrower than it could be. The closest loan on each side sets the width, so balance the gap. | correct | feedback line; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[0].explain.text` | The line $x_1 + x_2 = 4$ is $\sqrt{2}$ from $(1, 1)$, $(2, 0)$ and $(3, 3)$, so the street is $2\sqrt{2} \appr... | correct | worked explanation; basis B2; 6 script checks on this node |
| l15-widest-street | `screens[1].prose` | Here is the widest street with its two edges. Use the control to move one loan at a time and watch the street. | correct | statement; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].question` | Tap the loans that hold the street in place as fitted. | correct | statement; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].widget.answer` | ["p0", "p2", "p3"] | correct | key, recomputed; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].hints[0].text` | Which loans touch an edge? | correct | hint, followed step by step; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].hints[1].text` | Moving $(3, 5)$ changed nothing. Moving $(3, 3)$ changed everything. | correct | hint, followed step by step; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].hints[2].text` | Tap the three loans on the dashed edges: $(1, 1)$, $(2, 0)$ and $(3, 3)$. | correct | hint, followed step by step; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].feedback.correct` | These three are the **support vectors**: the street depends on them and on nothing else. | correct | feedback line; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].feedback.generic` | Tap only the loans that sit on a dashed edge. | correct | feedback line; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].feedback.byKey.p5` | You tapped $(3, 5)$, but moving it left the street where it was. | correct | feedback line; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].feedback.byKey.p1` | You tapped $(0, 1)$, which sits well clear of the edge. | correct | feedback line; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].feedback.byKey.p4` | You tapped $(4, 3)$, which sits well clear of the edge. | correct | feedback line; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[1].explain.text` | The street touches $(1, 1)$, $(2, 0)$ and $(3, 3)$: these are the support vectors, and the other three loans c... | correct | worked explanation; basis B2; 3 script checks on this node |
| l15-widest-street | `screens[2].prose` | Write the centre line as $w \cdot x + b = 0$ with $w = (0.5, 0.5)$ and $b = -2$. On the three support vectors ... | correct | statement; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].question` | The **margin** is the distance from the centre line to either edge. What is it? Give four decimal places. | correct | statement; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].widget.answer` | 1.4142 | correct | key, recomputed; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].widget.wrong[0].value` | 0.7071 | correct | slip value, recomputed from the mistake its line names; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].widget.wrong[1].value` | 2.8284 | correct | slip value, recomputed from the mistake its line names; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].widget.wrong[2].value` | 1 | correct | slip value, recomputed from the mistake its line names; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].widget.accept` | $1/\lVert w \rVert = 1/\sqrt{0.5} \approx 1.4142$ | correct | statement; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].hints[0].text` | Distance from a line is $/w \cdot x + b/$ divided by the length of $w$. | correct | hint, followed step by step; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].hints[1].text` | On an edge, $/w \cdot x + b/ = 1$. | correct | hint, followed step by step; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].hints[2].text` | $\lVert w \rVert = \sqrt{0.25 + 0.25} = 0.7071$, so the margin is $1 / 0.7071$. | correct | hint, followed step by step; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].feedback.correct` | The margin is $1/\lVert w \rVert \approx 1.4142$, half the street of 2.83. | correct | feedback line; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].feedback.generic` | Divide the decision value on an edge, 1, by the length of $w$. | correct | feedback line; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].feedback.byKey.norm` | You gave $\lVert w \rVert$ itself. The margin is its reciprocal. | correct | feedback line; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].feedback.byKey.street` | You gave the whole street. The margin is half of it. | correct | feedback line; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].feedback.byKey.value` | You gave the decision value on the edge. Divide it by $\lVert w \rVert$ to get a distance. | correct | feedback line; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[2].explain.text` | The distance from $x$ to the line is $/w \cdot x + b/ / \lVert w \rVert$. On an edge the top is 1 and $\lVert ... | correct | worked explanation; basis B2; 12 script checks on this node |
| l15-widest-street | `screens[3].prose` | Two checks you can run on any fitted line. `X6` and `y6` hold the six loans, with 0 for a default and 1 for a ... | correct | statement; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].question` | Complete `margin_width(w, b)` and `support_points(X, y, w, b, tol)`. | correct | statement; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].widget.how` | Check runs 7 hidden tests: three margins, then support points for four lines. They are the widest line, the ve... | correct | statement; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].hints[0].text` | `np.linalg.norm(w)` is the length of $w$. | correct | hint, followed step by step; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].hints[1].text` | Turn the labels into signs with `np.where(y == 1, 1, -1)`. | correct | hint, followed step by step; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].hints[2].text` | Multiply the signs by `X @ w + b` and keep the indices where the result is within `tol` of 1. | correct | hint, followed step by step; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].feedback.correct` | Both checks pass, including the vertical line, whose support vectors are $(2, 0)$, $(3, 3)$ and $(3, 5)$. | correct | feedback line; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].feedback.generic` | Some tests failed. `support_points(X6, y6, [0.5, 0.5], -2)` should be `[0, 2, 3]`. Check that both functions e... | correct | feedback line; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[3].explain.text` | The vertical street $x_1 = 2.5$ scaled to $w = (2, 0)$, $b = -5$ has margin 0.5 and rests on $(2, 0)$, $(3, 3)... | correct | worked explanation; basis B2; 4 script checks on this node |
| l15-widest-street | `screens[4].prose` | Real classes overlap, so no empty street exists. A **support vector classifier** lets points into the street, ... | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].question` | What does the small cost $C = 0.01$ buy? | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[0].text` | A wide street that many points hold up, so one point moves it little | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[1].text` | Fewer support vectors, so a simpler model | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[1].why` | You read the column the wrong way: $C = 0.01$ has 94 support vectors, the most. | correct | wrong option, shown false; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[2].text` | A narrow street that fits the training rows tightly | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[2].why` | You have $C$ backwards. A large $C$ charges more for each intrusion, so it narrows the street. | correct | wrong option, shown false; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[3].text` | The best test accuracy on any data set | correct | statement; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].widget.options[3].why` | You turned one split into a rule. On another sample or a curved boundary a larger $C$ can win. | correct | wrong option, shown false; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].hints[0].text` | $C$ is the price of a point inside the street. | correct | hint, followed step by step; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].hints[1].text` | A cheap intrusion lets the street widen until many points sit inside it. | correct | hint, followed step by step; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].hints[2].text` | Each point inside the street is a support vector, so the street rests on 94 points at once. | correct | hint, followed step by step; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].feedback.correct` | A cheap $C$ gives a wide, stable street: more bias, less variance. | correct | feedback line; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].feedback.generic` | Read the support vector and width columns together. | correct | feedback line; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].feedback.byKey.c` | You have $C$ backwards: $C = 100$ makes intrusions dear and gives the narrowest street, 0.80. | correct | feedback line; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[4].explain.text` | scikit-learn's $C$ prices each unit of intrusion, so a small $C$ buys a wide street; ISLP's $C$ is a budget fo... | correct | worked explanation; basis B3; 5 script checks on this node |
| l15-widest-street | `screens[5].prose` | `make_rings(300, 7)` puts class 1 near the centre and class 0 in a ring. On test rows a linear SVM scores 0.65... | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].question` | Drawn back in the plane of $x_1$ and $x_2$, what shape is the boundary of that linear SVM? | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[0].text` | A circle round the centre | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[1].text` | A straight line | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[1].why` | You read linear as straight in the plane. It is straight in the three columns, and the new column is curved in... | correct | wrong option, shown false; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[2].text` | Two parallel lines | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[2].why` | You pictured the two edges of a street. The boundary is one curve where the decision value is 0. | correct | wrong option, shown false; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[3].text` | A parabola open upwards | correct | statement; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].widget.options[3].why` | You kept $x_1^2$ and dropped $x_2^2$. The new column treats both directions alike. | correct | wrong option, shown false; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].hints[0].text` | Set $w_1 x_1 + w_2 x_2 + w_3 (x_1^2 + x_2^2) + b = 0$. | correct | hint, followed step by step; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].hints[1].text` | Both squares carry the same weight $w_3$. | correct | hint, followed step by step; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].hints[2].text` | Equal weights on $x_1^2$ and $x_2^2$ make a circle. | correct | hint, followed step by step; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].feedback.correct` | A circle of radius about 1.41: straight in three columns, round in two. | correct | feedback line; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].feedback.generic` | Write the boundary out with the new column and look at the squared terms. | correct | feedback line; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[5].explain.text` | The fit gives $w_3 = -2.26$ and $b = 4.50$ with small $w_1, w_2$, so the boundary is $x_1^2 + x_2^2 \approx 1.... | correct | worked explanation; basis B4; 11 script checks on this node |
| l15-widest-street | `screens[6].prose` | One function to report a fit. `Xs_tr, ys_tr` and `Xs_te, ys_te` are the street data, `Xr_tr` and the rest the ... | correct | statement; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].question` | Complete `svm_report`, which returns the number of support vectors and the two accuracies. | correct | statement; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].widget.how` | Check runs 6 hidden tests: three costs on the street data, then the rings with a linear kernel and with RBF ke... | correct | statement; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].hints[0].text` | Choose the kernel with one `if`. | correct | hint, followed step by step; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].hints[1].text` | `m.support_` lists the support vectors' row indices. | correct | hint, followed step by step; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].hints[2].text` | Fit, then return `len(m.support_)`, `round(m.score(X_train, y_train), 4)` and the same on the test rows. | correct | hint, followed step by step; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].feedback.correct` | The three $C$ rows and the rings match: the RBF kernel lifts the rings from 0.65 to 0.98. | correct | feedback line; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].feedback.generic` | Some tests failed. `svm_report(Xs_tr, ys_tr, Xs_te, ys_te, 1)` should give `(24, 0.965, 0.965)`. Check the ker... | correct | feedback line; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[6].explain.text` | A linear kernel on the rings keeps 298 of 300 points as support vectors: the street is useless there. The RBF ... | correct | worked explanation; basis B4; 6 script checks on this node |
| l15-widest-street | `screens[7].prose` | $\gamma$ sets how far one point's influence reaches in the RBF kernel: large $\gamma$, short reach. Here are t... | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].question` | A colleague picks $\gamma = 1000$ because its training accuracy is 1.0. What do you tell them? | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[0].text` | Every one of the 300 points is a support vector: it memorised the rows, and test accuracy is 0.64 | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[1].text` | Right choice: a perfect training score shows the kernel found the shape | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[1].why` | You trusted training accuracy. At $\gamma = 1000$ each point is its own island, and test accuracy falls to 0.6... | correct | wrong option, shown false; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[2].text` | Right choice, but only after scaling the two features | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[2].why` | You blamed scaling. Both features are already on one scale; the trouble is the short reach. | correct | wrong option, shown false; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[3].text` | Any $\gamma$ will do, since $\gamma$ only changes the fitting time | correct | statement; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].widget.options[3].why` | You treated $\gamma$ as a speed setting. It changes the shape of the boundary, from 0.61 to 0.98 on test rows. | correct | wrong option, shown false; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].hints[0].text` | Compare the two bars at $\gamma = 1000$. | correct | hint, followed step by step; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].hints[1].text` | Training accuracy rises to 1.0 from $\gamma = 100$ on. | correct | hint, followed step by step; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].hints[2].text` | Test accuracy peaks at $\gamma = 1$ and falls on both sides. | correct | hint, followed step by step; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].feedback.correct` | A small reach memorises: 1.0 on training rows, 0.64 on test rows. | correct | feedback line; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].feedback.generic` | Look at the test bar, not the training bar. | correct | feedback line; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].feedback.byKey.b` | That is the trap: training accuracy rewards memorising. With $\gamma = 1000$ all 300 points are support vector... | correct | feedback line; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[7].explain.text` | Large $\gamma$ makes each point's influence tiny, so the boundary wraps every training point. Training accurac... | correct | worked explanation; basis B4; 9 script checks on this node |
| l15-widest-street | `screens[8].prose` | Choose $\gamma$ on a validation split carved from the training rows, as we chose $\lambda$ for ridge. Fit on a... | correct | statement; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].question` | Complete `pick_gamma`, sending a tie to the smaller $\gamma$. | correct | statement; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].widget.how` | Check runs 6 hidden tests on the rings' 300 training rows: four costs, one list of $\gamma$ values given large... | correct | statement; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].hints[0].text` | Slice with `X[:-n_val]` and `X[-n_val:]`. | correct | hint, followed step by step; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].hints[1].text` | Loop over `sorted(gammas)` so the smaller value comes first. | correct | hint, followed step by step; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].hints[2].text` | Replace the best only when the new accuracy is strictly larger: `if acc > best_acc`. | correct | hint, followed step by step; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].feedback.correct` | At $C = 100$ the values 0.01 and 0.1 both validate at 1.0, and the smaller one wins. | correct | feedback line; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].feedback.generic` | Some tests failed. `pick_gamma(Xr_tr, yr_tr, 100)` should be `(0.01, 1.0)`. Check the slices and the `return`. | correct | feedback line; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].feedback.byKey.test-6` | Your split ignores `n_val`. Slice with `X[:-n_val]` and `X[-n_val:]`, not a fixed 100. | correct | feedback line; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[8].explain.text` | A strict `>` over the sorted list keeps the first, smaller $\gamma$ on a tie. The smaller $\gamma$ gives a smo... | correct | worked explanation; basis B5; 16 script checks on this node |
| l15-widest-street | `screens[9].prose` | Why is the widest street the line with the shortest $w$? Put the argument in order. One line does not belong. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].question` | Put the steps in order and leave out the one that does not belong. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[0].text` | The distance from $x$ to the line $w \cdot x + b = 0$ is $\dfrac{/w \cdot x + b/}{\lVert w \rVert}$: project $... | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[1].text` | Multiplying $w$ and $b$ by the same positive number leaves the line where it is, so we may choose the scale. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[2].text` | Choose the scale so that the nearest points give $w \cdot x + b = \pm 1$. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[3].text` | Their distance, the margin, is then $\dfrac{1}{\lVert w \rVert}$: put $/w \cdot x + b/ = 1$ into the distance. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[4].text` | So the widest street minimises $\lVert w \rVert$ subject to $s_i (w \cdot x_i + b) \ge 1$ for every point: eac... | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.lines[5].text` | The scale of $w$ is fixed by the data, so the margin is $\lVert w \rVert$ itself. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].widget.answer` | ["d1", "d2", "d3", "d4", "d5"] | correct | key, recomputed; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].hints[0].text` | Start from the distance of a point to a line. | correct | hint, followed step by step; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].hints[1].text` | The free scale is what lets us set the nearest value to 1. | correct | hint, followed step by step; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].hints[2].text` | Distance, free scale, choose the scale, the margin, then the optimisation. | correct | hint, followed step by step; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].feedback.correct` | Widening the street is shortening $w$, under one constraint per point. | correct | feedback line; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].feedback.generic` | Distance first, then the free scale, then the margin. | correct | feedback line; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].feedback.byKey.x1` | You fixed the scale of $w$. Doubling $w$ and $b$ draws the same line, so we choose the scale, and the margin i... | correct | feedback line; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[9].explain.text` | The scale of $w$ is free, so we fix it by the nearest points. With them at $\pm 1$ the margin is $1/\lVert w \... | correct | worked explanation; basis B2; 1 script checks on this node |
| l15-widest-street | `screens[10].prose` | A desk's entry rule for a mean-reversion trade: it works when today's standardised spread move and volume surp... | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].question` | Why can no straight-line rule capture it, and what would the desk rather use? | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[0].text` | A line keeps a half-plane, but small in every direction is a disc; use $x_1^2 + x_2^2$, which the desk can exp... | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[1].text` | A line could do it with a large enough cost $C$, so tune $C$ on a validation split | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[1].why` | You treated $C$ as a cure for shape. $C$ only prices points inside the street; the boundary stays straight. | correct | wrong option, shown false; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[2].text` | Logistic regression can, because it outputs a probability of success | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[2].why` | You confused the output with the boundary. Its boundary is still a line, and it scored 0.5067 on the rings. | correct | wrong option, shown false; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[3].text` | Use the RBF kernel, because its 0.98 beats the feature's 0.9733 on the test rows | correct | statement; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].widget.options[3].why` | You compared one test split. The gap is 2 trades in 300, and the desk cannot read the kernel's boundary. | correct | wrong option, shown false; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].hints[0].text` | Which region of the plane is a winning trade? | correct | hint, followed step by step; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].hints[1].text` | A line keeps one side and drops the other. A disc is bounded on every side. | correct | hint, followed step by step; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].hints[2].text` | The squared distance from the centre turns the disc into one threshold. | correct | hint, followed step by step; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].feedback.correct` | Small in every direction is a disc, and one column, the squared distance, makes it a line. | correct | feedback line; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].feedback.generic` | Picture the winning region, then ask what a line can draw. | correct | feedback line; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].feedback.byKey.d` | You picked the winner on the test rows and ignored that the desk must explain the rule. Two trades in 300 is n... | correct | feedback line; basis B4; 2 script checks on this node |
| l15-widest-street | `screens[10].explain.text` | A linear rule keeps a half-plane, never a disc. The column $x_1^2 + x_2^2$ turns the disc into a threshold on ... | correct | worked explanation; basis B4; 2 script checks on this node |
| l15-widest-street | `summary.ideas[0]` | The maximal margin classifier is the line with the widest empty street; only the support vectors on its edges ... | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.ideas[1]` | When classes overlap, the cost $C$ prices each point inside the street: small $C$ gives a wide, stable street,... | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.ideas[2]` | A kernel bends the boundary without writing features; choose $C$ and $\gamma$ on a validation split, with the ... | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.formula.name` | Margin | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.formula.tex` | \text{margin} = \dfrac{1}{\lVert w \rVert} \text{ when the nearest points give } w \cdot x + b = \pm 1 | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.formula.note` | Widest street means shortest $w$. | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `summary.trap` | A large $\gamma$ scores 1.0 on the training rows by memorising them; judge it on rows it has not seen. | correct | statement; basis B6; 0 script checks on this node |
| l15-widest-street | `quiz[0].prose` | The widest line for the loans has $w = (0.5, 0.5)$ and $b = -2$. The repaid loan at $(3, 5)$ has decision valu... | correct | statement; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].question` | How far is $(3, 5)$ from the centre line? Give two decimal places. | correct | statement; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].widget.answer` | 2.83 | correct | key, recomputed; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].widget.wrong[0].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].widget.wrong[1].value` | 1.41 | correct | slip value, recomputed from the mistake its line names; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].feedback.correct` | $2 / 0.7071 \approx 2.83$: two margins from the centre. | correct | feedback line; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].feedback.generic` | Divide the decision value by $\lVert w \rVert$. | correct | feedback line; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].feedback.byKey.value` | You read the decision value as a distance. It is in units of the margin: divide by $\lVert w \rVert = 0.7071$. | correct | feedback line; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].feedback.byKey.margin` | You gave one margin. A decision value of 2 is two margins. | correct | feedback line; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[0].explain.text` | Distance is $/w \cdot x + b/ / \lVert w \rVert = 2 / 0.7071 \approx 2.83$. The decision value counts margins, ... | correct | worked explanation; basis B2; 8 script checks on this node |
| l15-widest-street | `quiz[1].prose` | A fitted `SVC` returns `decision_function` 0.8 for a new loan. | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].question` | What does 0.8 tell you? | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[0].text` | The loan falls inside the street on the repaid side, 0.8 margins from the centre line | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[1].text` | The loan will repay with probability 0.8, so expect one default in five | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[1].why` | You read a signed distance as a probability. `SVC` gives no probability unless you calibrate it. | correct | wrong option, shown false; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[2].text` | The loan is classed as a default, because 0.8 is below the edge at 1 | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[2].why` | You missed the sign. A positive value is the repaid side. | correct | wrong option, shown false; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[3].text` | The loan lies 0.8 units of the features away from the centre line | correct | statement; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].widget.options[3].why` | You skipped the scale. The value is in margins; divide by $\lVert w \rVert$ for feature units. | correct | wrong option, shown false; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].feedback.correct` | A signed distance in margins: positive side, inside the street. | correct | feedback line; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].feedback.generic` | Think of the value as distance in units of the margin, with a sign. | correct | feedback line; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[1].explain.text` | The decision value is $w \cdot x + b$, which is $\pm 1$ on the edges. A value of 0.8 is between the centre lin... | correct | worked explanation; basis B2; 1 script checks on this node |
| l15-widest-street | `quiz[2].prose` | Add a seventh loan at $(1.5, 0.5)$, among the defaults, that in fact repaid. | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].question` | What happens to the widest street? | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[0].text` | No line separates them, so the hard margin fails; a soft margin keeps the street and pays slack for that loan | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[1].text` | The street shrinks to width zero, because every loan must stay outside it | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[1].why` | You kept the hard rule. A soft margin lets the loan inside at a cost instead of collapsing the street. | correct | wrong option, shown false; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[2].text` | The fit quietly relabels the loan as a default, so the street stays clean | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[2].why` | You expected the model to change the data. It never relabels; it pays for the error. | correct | wrong option, shown false; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[3].text` | The line swings round until the loan sits on the repaid side of the street | correct | statement; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].widget.options[3].why` | You assumed every point must be classed right. One point pays a slack rather than move a street held up by man... | correct | wrong option, shown false; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].feedback.correct` | One mislabelled loan breaks the hard margin and costs the soft margin one slack. | correct | feedback line; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].feedback.generic` | Ask first whether any line now separates the two kinds. | correct | feedback line; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[2].explain.text` | $(1.5, 0.5)$ sits among the defaults, so every line has a mistake. With $C = 1$ the fitted line stays at about... | correct | worked explanation; basis B3; 4 script checks on this node |
| l15-widest-street | `quiz[3].prose` | You fit an RBF SVM on two raw columns: spread move in basis points, with sd 40, and volume surprise as a ratio... | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].question` | What goes wrong? | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[0].text` | Distances are almost all spread move, so volume is ignored; scale both columns first | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[1].text` | Nothing goes wrong, because the RBF kernel adapts to any units | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[1].why` | You trusted the kernel to rescale. It measures plain distance, so the column with the big unit decides. | correct | wrong option, shown false; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[2].text` | The fit stops with an error saying the columns have different units | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[2].why` | You expected a warning. scikit-learn fits happily and quietly ignores the small column. | correct | wrong option, shown false; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[3].text` | Volume surprise dominates the distances, because its numbers are smaller | correct | statement; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].widget.options[3].why` | You have the units backwards. Small numbers barely move a distance; the large ones swamp it. | correct | wrong option, shown false; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].feedback.correct` | Scale first: a distance-based learner listens to the largest unit. | correct | feedback line; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].feedback.generic` | Ask which column a distance between two trades is made of. | correct | feedback line; basis B7; 5 script checks on this node |
| l15-widest-street | `quiz[3].explain.text` | The spread column varies about 133 times as much as the volume column, so distances ignore volume. Multiplying... | correct | worked explanation; basis B7; 5 script checks on this node |
| l16-groups-nobody-labelled | `objectives[0]` | Cluster data with $k$-means and with hierarchical clustering, and choose the number of groups. | correct | statement; basis B1; 0 script checks on this node |
| l16-groups-nobody-labelled | `objectives[1]` | Explain why k-means needs features on one scale and several starts. | correct | statement; basis B1; 0 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].prose` | Six shares with annual volatilities 10, 12, 14, 30, 32 and 40%. Nobody has labelled them. Put two centres at 1... | correct | statement; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].question` | Fill the nearest centre for each share, then the two new centres. | correct | statement; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[0][2].answer` | 10 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[1][2].answer` | 12 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[2][2].answer` | 12 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[2][2].wrong[0].value` | 10 | correct | slip value, recomputed from the mistake its line names; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[3][2].answer` | 12 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[4][2].answer` | 12 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[5][2].answer` | 12 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[6][2].answer` | 10 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[7][2].answer` | 25.6 | correct | key, recomputed; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].widget.rows[7][2].wrong[0].value` | 23 | correct | slip value, recomputed from the mistake its line names; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].hints[0].text` | Distance on a line is the gap between the two numbers. | correct | hint, followed step by step; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].hints[1].text` | Every share above 11 is nearer 12 than 10. | correct | hint, followed step by step; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].hints[2].text` | Centre 1 keeps only 10. Centre 2 takes 12, 14, 30, 32 and 40, whose mean is $128/5 = 25.6$. | correct | hint, followed step by step; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].feedback.correct` | Centre 1 stays at 10 and centre 2 jumps to 25.6, the mean of the other five. | correct | feedback line; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].feedback.generic` | Assign first, then average only the shares each centre won. | correct | feedback line; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].feedback.byKey.s3far` | You sent 14 to centre 10, but 14 is 2 from 12 and 4 from 10. | correct | feedback line; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].feedback.byKey.allsix` | You averaged all six shares. Each centre moves to the mean of its own shares only. | correct | feedback line; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[0].explain.text` | Five shares are nearer 12 than 10, so centre 2 moves to their mean, 25.6. Centre 1 keeps share 10 and stays pu... | correct | worked explanation; basis B8; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].prose` | Now the centres sit at 10 and 25.6. Run the same two steps again. | correct | statement; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].question` | Where do the two centres move? Give both values. | correct | statement; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].widget.answers` | [12, 34] | correct | key, recomputed; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].widget.wrong[0].value` | 10, 25.6 | correct | slip value, recomputed from the mistake its line names; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].widget.wrong[1].value` | 11, 29.8 | correct | slip value, recomputed from the mistake its line names; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].hints[0].text` | Which centre is nearer 14 now? | correct | hint, followed step by step; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].hints[1].text` | 14 is 4 from 10 and 11.6 from 25.6. | correct | hint, followed step by step; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].hints[2].text` | The groups become 10, 12, 14 and 30, 32, 40, with means 12 and 34. | correct | hint, followed step by step; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].feedback.correct` | 12 and 34. A third round changes nothing, so k-means stops. | correct | feedback line; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].feedback.generic` | Assign each share to the nearer of 10 and 25.6, then average each group. | correct | feedback line; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].feedback.byKey.stay` | You kept the old centres. Assign the shares again first: 12 and 14 change sides. | correct | feedback line; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].feedback.byKey.half` | You moved each centre halfway, to 11 and 29.8. k-means moves it all the way to its group's mean. | correct | feedback line; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[1].explain.text` | 12 and 14 switch to centre 1, so the groups are 10, 12, 14 and 30, 32, 40, with means 12 and 34. Assigning aga... | correct | worked explanation; basis B8; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].prose` | What does k-means try to make small? The **inertia**: the sum, over every share, of its squared distance to it... | correct | statement; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].question` | What is the inertia of the two groups we found, with centres 12 and 34? | correct | statement; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].widget.answer` | 64 | correct | key, recomputed; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].widget.wrong[0].value` | 16 | correct | slip value, recomputed from the mistake its line names; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].widget.wrong[1].value` | 8 | correct | slip value, recomputed from the mistake its line names; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].widget.wrong[2].value` | 10.67 | correct | slip value, recomputed from the mistake its line names; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].hints[0].text` | Square each share's distance to its own centre. | correct | hint, followed step by step; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].hints[1].text` | Around 12: $4 + 0 + 4$. Around 34: $16 + 4 + 36$. | correct | hint, followed step by step; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].hints[2].text` | Add both groups: $8 + 56$. | correct | hint, followed step by step; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].feedback.correct` | $8 + 56 = 64$, against 790 for one group. | correct | feedback line; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].feedback.generic` | Square the six distances to their own centres and add them. | correct | feedback line; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].feedback.byKey.unsq` | You added plain distances, $2 + 0 + 2 + 4 + 2 + 6$. Inertia squares them. | correct | feedback line; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].feedback.byKey.onegroup` | You stopped after the first group. Add the 56 from 30, 32 and 40. | correct | feedback line; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].feedback.byKey.var` | You divided by the six shares. Inertia is a sum, not a mean. | correct | feedback line; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[2].explain.text` | The inertia is $(4 + 0 + 4) + (16 + 4 + 36) = 64$. It falls from 790 to 64 to 10 to 4 as $k$ grows: steeply on... | correct | worked explanation; basis B8; 14 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].prose` | Try three groups, starting the centres at 10, 12 and 14. Run assign and update until nothing moves. | correct | statement; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].question` | What is the inertia where it stops? | correct | statement; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].widget.answer` | 58 | correct | key, recomputed; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].widget.wrong[0].value` | 10 | correct | slip value, recomputed from the mistake its line names; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].widget.wrong[1].value` | 64 | correct | slip value, recomputed from the mistake its line names; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].hints[0].text` | Round one: 10 alone, 12 alone, and 14 takes the rest. | correct | hint, followed step by step; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].hints[1].text` | Then the groups are 10; 12, 14; and 30, 32, 40, with centres 10, 13 and 34. | correct | hint, followed step by step; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].hints[2].text` | Inertia: $0 + (1 + 1) + (16 + 4 + 36)$. | correct | hint, followed step by step; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].feedback.correct` | It stops at 58, with 10 alone and 12, 14 together. The best three groups give 10. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].feedback.generic` | Run the steps from these starts, not from the best answer. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].feedback.byKey.best` | You gave the best possible three groups. From these starts k-means stops elsewhere. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].feedback.byKey.two` | You gave the two-group inertia. With three centres it stops at a different grouping. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[3].explain.text` | The loop stops at 10; 12, 14; 30, 32, 40, inertia 58, though 10, 12, 14; 30, 32; 40 gives 10. Each step lowers... | correct | worked explanation; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].prose` | Now in NumPy, for points with any number of columns. A tie in distance goes to the lower-numbered centre, whic... | correct | statement; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].question` | Complete `kmeans_step(X, centres)` and `inertia(X, labels, centres)`. | correct | statement; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].widget.how` | Check runs 11 hidden tests: two rounds on the six shares, two inertias, a centre that wins nothing, a tie at 1... | correct | statement; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].hints[0].text` | Squared distances from every row to every centre: `((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)`. | correct | hint, followed step by step; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].hints[1].text` | `argmin(axis=1)` gives the labels, and ties go to the lower index. | correct | hint, followed step by step; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].hints[2].text` | Start `new` as a copy of the centres and overwrite only those with rows. | correct | hint, followed step by step; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].feedback.correct` | Both steps and the empty centre behave: 100 wins nothing and stays at 100. | correct | feedback line; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].feedback.generic` | Some tests failed. From centres 10 and 12 the new centres should be 10 and 25.6. An empty group's mean is `nan... | correct | feedback line; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].feedback.byKey.test-10` | Use squared distance, summed over the columns, not summed absolute gaps. | correct | feedback line; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].feedback.byKey.test-11` | Score each point against the centre its label names, `C[labels]`, not the nearest centre. | correct | feedback line; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[4].explain.text` | Centre 100 wins no share, and taking the mean of no rows gives `nan`, so we keep it. The share at 11 is 1 from... | correct | worked explanation; basis B8; 20 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].prose` | 60 shares from `make_stocks(11)`: beta and volatility, planted as three groups of 20. Group 1 has beta 0.6, gr... | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].question` | Only 75% of shares land with their own planted group. Why? | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[0].text` | Volatility's sd is 13.04 and beta's 0.336, so distance is almost all volatility; standardise both first | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[1].text` | Three is the wrong number of groups; four would find them | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[1].why` | You blamed $k$. The three groups are planted, and the cut runs across volatility, not between the groups. | correct | wrong option, shown false; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[2].text` | Ten starts are too few; raise `n_init` until the groups appear | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[2].why` | You blamed the starts. More starts lower the raw inertia only from 842.33 to 842.15, and then 73% of shares la... | correct | wrong option, shown false; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[3].text` | Beta carries no information here, so drop it and cluster on volatility | correct | statement; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].widget.options[3].why` | You dropped the one column that separates groups 1 and 2, which share a volatility of about 20%. | correct | wrong option, shown false; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].hints[0].text` | The chart rescales each axis. Distance does not. | correct | hint, followed step by step; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].hints[1].text` | A gap of 0.8 in beta counts as much as a gap of 0.8 points of volatility. | correct | hint, followed step by step; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].hints[2].text` | Compare the spreads: 0.336 against 13.04. | correct | hint, followed step by step; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].feedback.correct` | After `StandardScaler` the same call puts every share with its planted group. | correct | feedback line; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].feedback.generic` | Ask what a distance between two shares is made of, in these units. | correct | feedback line; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].feedback.byKey.c` | That is the trap: more starts minimise the same raw inertia, which is dominated by volatility, and the match w... | correct | feedback line; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].feedback.byKey.b` | That is the trap of trusting $k$: the groups are wrong because the units are, not because of $k$. | correct | feedback line; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[5].explain.text` | A beta gap of 0.8 is tiny next to volatility gaps of 5 to 25 points, so k-means splits groups 1 and 2 by volat... | correct | worked explanation; basis B9; 9 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].prose` | **Hierarchical clustering** builds groups by merging. Five shares: banks B1, B2, miners M1, M2 and a utility U... | correct | statement; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].question` | Under **single linkage** a group's distance to a share is that of its nearest member. Fill B's distances. | correct | statement; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[0][1].answer` | 0.6 | correct | key, recomputed; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[0][1].wrong[0].value` | 0.65 | correct | slip value, recomputed from the mistake its line names; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[1][1].answer` | 0.7 | correct | key, recomputed; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[1][1].wrong[0].value` | 0.75 | correct | slip value, recomputed from the mistake its line names; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[2][1].answer` | 0.8 | correct | key, recomputed; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].widget.rows[2][1].wrong[0].value` | 0.85 | correct | slip value, recomputed from the mistake its line names; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].hints[0].text` | Read the rows of B1 and B2. | correct | hint, followed step by step; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].hints[1].text` | For M1: B1 is 0.60 away, B2 is 0.65. | correct | hint, followed step by step; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].hints[2].text` | Take the smaller of each pair: 0.60, 0.70 and 0.80. | correct | hint, followed step by step; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].feedback.correct` | 0.60, 0.70 and 0.80. The miners merge next, at 0.30. | correct | feedback line; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].feedback.generic` | Take the smaller of the two bank distances in each column. | correct | feedback line; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].feedback.byKey.far1` | You took B2's 0.65, the farther bank. Single linkage keeps the nearer, 0.60; 0.65 is complete linkage. | correct | feedback line; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].feedback.byKey.far2` | You took B2's 0.75, the farther bank. Single linkage keeps 0.70. | correct | feedback line; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].feedback.byKey.far3` | You took B2's 0.85, the farther bank. Single linkage keeps 0.80. | correct | feedback line; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[6].explain.text` | Next M1 and M2 merge at 0.30. The two pairs then join at 0.60 under single linkage, 0.75 under **complete link... | correct | worked explanation; basis B10; 10 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].prose` | A **dendrogram** draws each merge at its height. Switch between the linkages with the control. The dashed line... | correct | statement; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].question` | Under complete linkage, how many groups does the cut at 0.70 give? | correct | statement; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].widget.answer` | 3 | correct | key, recomputed; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].widget.wrong[0].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].widget.wrong[1].value` | 5 | correct | slip value, recomputed from the mistake its line names; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].hints[0].text` | Count the vertical lines the dashed cut crosses. | correct | hint, followed step by step; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].hints[1].text` | Under complete linkage the banks and miners join at 0.75, above the cut. | correct | hint, followed step by step; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].hints[2].text` | Banks, miners, and the utility on its own. | correct | hint, followed step by step; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].feedback.correct` | Three groups: banks, miners, utility. Under single linkage the same cut gives two. | correct | feedback line; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].feedback.generic` | Count the branches the cut crosses in the complete-linkage tree. | correct | feedback line; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].feedback.byKey.single` | You read the single-linkage tree, where banks and miners join at 0.60, below the cut. | correct | feedback line; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].feedback.byKey.five` | You counted the shares. Merges below 0.70 have already joined some of them. | correct | feedback line; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[7].explain.text` | The cut at 0.70 crosses 3 branches under complete linkage and 2 under single linkage. The linkage and the heig... | correct | worked explanation; basis B10; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].prose` | The library versions. `X_stocks` holds the 60 shares, `X_noise` 300 rows of pure noise, and `D5` the five-shar... | correct | statement; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].question` | Complete `cluster_report(X, k)` and `merge_heights(D, method)`. | correct | statement; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].widget.how` | Check runs 8 hidden tests: the 60 shares at $k$ = 1 to 4, the noise at $k = 3$, and the three linkages on `D5`... | correct | statement; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].hints[0].text` | `StandardScaler().fit_transform(X)` first, then fit `KMeans` on the result. | correct | hint, followed step by step; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].hints[1].text` | `np.bincount(m.labels_)` counts the group sizes; sort them. | correct | hint, followed step by step; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].hints[2].text` | `linkage` wants the condensed distances: `squareform(D)`. The heights are column 2 of its output. | correct | hint, followed step by step; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].feedback.correct` | The scaled inertias reproduce 120, 62.39, 14.16 and 11.24, and the trees match the hand merges. | correct | feedback line; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].feedback.generic` | Some tests failed. `cluster_report(X_stocks, 3)` should be `(14.16, [20, 20, 20])`. `linkage` needs `squarefor... | correct | feedback line; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[8].explain.text` | Scaled, the inertia drops from 120 to 62.39 to 14.16, then only to 11.24: an elbow at 3. Noise has no such ben... | correct | worked explanation; basis B11; 8 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].prose` | Why must k-means stop? Put the argument in order for one coordinate. One line does not belong. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].question` | Put the steps in order and leave out the one that does not belong. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[0].text` | A group's sum of squares about a centre $c$ is $S(c) = \sum_i (x_i - c)^2$: its share of the inertia. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[1].text` | $S'(c) = -2 \sum_i (x_i - c)$: differentiate each square by the chain rule. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[2].text` | $S'(c) = 0$ gives $\sum_i x_i = n c$, so $c = \bar{x}$: the only turning point. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[3].text` | $S''(c) = 2n > 0$, so the mean is the minimum: the update step cannot raise the inertia. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[4].text` | The assign step cannot raise it either: each point moves only to a nearer centre. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[5].text` | The inertia never rises and there are finitely many groupings, so the loop must stop. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.lines[6].text` | $S'(c) = 0$ gives the median, so the update step moves each centre to its group's median. | correct | statement; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].widget.answer` | ["d1", "d2", "d3", "d4", "d5", "d6"] | correct | key, recomputed; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].hints[0].text` | Start from the quantity the update step changes. | correct | hint, followed step by step; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].hints[1].text` | Differentiate, set to zero, then check the second derivative. | correct | hint, followed step by step; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].hints[2].text` | Sum of squares, derivative, mean, minimum, assign step, stop. | correct | hint, followed step by step; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].feedback.correct` | Each step lowers the inertia or leaves it, and it cannot fall for ever. | correct | feedback line; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].feedback.generic` | Start with the sum of squares, and finish with why the loop stops. | correct | feedback line; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].feedback.byKey.x1` | You swapped in the median. It minimises the sum of absolute distances; squares give the mean, 34 for 30, 32, 4... | correct | feedback line; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[9].explain.text` | The mean minimises the sum of squares, so the update step never raises the inertia, and nor does the assign st... | correct | worked explanation; basis B12; 3 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].prose` | A pairs-trading desk wants candidate pairs among 60 shares. Testing every pair is slow. It clusters the shares... | correct | statement; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].question` | How many candidate pairs remain inside the three groups? | correct | statement; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].widget.answer` | 570 | correct | key, recomputed; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].widget.wrong[0].value` | 1770 | correct | slip value, recomputed from the mistake its line names; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].widget.wrong[1].value` | 1140 | correct | slip value, recomputed from the mistake its line names; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].widget.wrong[2].value` | 190 | correct | slip value, recomputed from the mistake its line names; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].hints[0].text` | Pairs among $n$ shares: $\binom{n}{2} = n(n - 1)/2$. | correct | hint, followed step by step; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].hints[1].text` | One group of 20 has $20 \times 19 / 2 = 190$ pairs. | correct | hint, followed step by step; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].hints[2].text` | Three groups: $3 \times 190$. All 60: $60 \times 59 / 2 = 1770$. | correct | hint, followed step by step; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].feedback.correct` | 570 pairs to test instead of 1,770. | correct | feedback line; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].feedback.generic` | Count the pairs inside one group of 20, then multiply by three. | correct | feedback line; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].feedback.byKey.all` | You counted every pair of the 60. The point of clustering is to search inside groups only. | correct | feedback line; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].feedback.byKey.ordered` | You counted ordered pairs, $20 \times 19$ per group. A pair of shares has no order. | correct | feedback line; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].feedback.byKey.one` | You counted one group. There are three. | correct | feedback line; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `screens[10].explain.text` | $3 \times 190 = 570$ pairs instead of 1,770, a third of the work. The clusters only say where to look: a pair ... | correct | worked explanation; basis B13; 11 script checks on this node |
| l16-groups-nobody-labelled | `summary.ideas[0]` | k-means repeats two steps, assign each point to its nearest centre and move each centre to its group's mean, u... | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.ideas[1]` | Each step lowers the inertia, but only to a local minimum, so run several starts; standardise first, or the la... | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.ideas[2]` | Hierarchical clustering merges the closest groups; the linkage and the cut height both change the groups, and ... | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.formula.name` | Inertia | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.formula.tex` | W = \sum_{j=1}^{k} \sum_{i \in C_j} \lVert x_i - \mu_j \rVert^2 | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.formula.note` | The best inertia never rises as $k$ grows; look for an elbow, not a minimum. | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `summary.trap` | Clustering raw columns lets the largest unit decide the groups, and an elbow or a cut is a choice, not a fact ... | correct | statement; basis B14; 0 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].prose` | Scaled k-means inertia on 300 rows of pure noise, for $k$ from 1 to 7. | correct | statement; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].question` | Where is the elbow? | correct | statement; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[0].text` | There is none: inertia falls smoothly, as it does for any data when $k$ grows | imprecise | Finding 4: read literally, "falls smoothly, as it does for any data" is false (the shares fall 120, 62.39, 14.16, 11.24, with an elbow); what holds for any data is that inertia falls |
| l16-groups-nobody-labelled | `quiz[0].widget.options[1].text` | At $k = 2$, where the largest single drop in the inertia happens | correct | statement; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[1].why` | You took the largest drop as a bend. The first drop is often largest; here each drop shrinks smoothly. | correct | wrong option, shown false; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[2].text` | At $k = 7$, where the inertia is lowest of all | correct | statement; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[2].why` | You chose the lowest inertia. The best inertia always falls with more groups, down to 0 at one row each. | correct | wrong option, shown false; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[3].text` | At $k = 3$, since the fit returned three groups when asked for them | correct | statement; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].widget.options[3].why` | You trusted the fit's output. Asked for three groups, k-means returns three, even from noise. | correct | wrong option, shown false; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].feedback.correct` | No elbow: the noise has no groups to find. | correct | feedback line; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].feedback.generic` | Compare each drop with the one before it. | correct | feedback line; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[0].explain.text` | The drops are 198, 125, 62, 37, 30 and 20: each a little smaller, with no sharp bend. The best inertia falls f... | correct | worked explanation; basis B11; 19 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].prose` | You run k-means twice with different `random_state`. Run A calls the high-volatility group 0. Run B calls it 2... | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].question` | Which run is right? | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[0].text` | Both: cluster numbers are names, and only the grouping matters | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[1].text` | Run A, because group 0 should be the largest variance group | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[1].why` | You read meaning into the number. k-means numbers groups in whatever order its starts fall. | correct | wrong option, shown false; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[2].text` | Neither, because the labels must match between runs | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[2].why` | You expected stable names. Compare the groupings, not the numbers. | correct | wrong option, shown false; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[3].text` | Run B, because more starts give later group numbers | correct | statement; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].widget.options[3].why` | You linked the number to the effort. The numbering is arbitrary in every run. | correct | wrong option, shown false; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].feedback.correct` | Cluster numbers permute between runs; they carry no meaning. | correct | feedback line; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].feedback.generic` | Ask what the number 0 or 2 means to k-means. | correct | feedback line; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[1].explain.text` | k-means returns groups, and numbers them in an arbitrary order. Two runs that agree on every grouping can swap... | correct | worked explanation; basis B11; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].prose` | Start three centres at 10, 12 and 100 on the six shares. After the first assignment centre 100 has no shares. | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].question` | What does our `kmeans_step` do with it? | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[0].text` | Leaves it at 100, since the mean of no shares is undefined | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[1].text` | Moves it to 0, the mean of an empty list | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[1].why` | You took an empty mean as 0. NumPy gives `nan` and a warning; there is no number to move to. | correct | wrong option, shown false; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[2].text` | Moves it to the overall mean, 23 | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[2].why` | You invented a rule. Our code keeps the centre; some libraries re-seed it instead. | correct | wrong option, shown false; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[3].text` | Deletes it, so the fit carries on with two groups | correct | statement; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].widget.options[3].why` | You dropped the centre. The code keeps all $k$ centres and returns them. | correct | wrong option, shown false; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].feedback.correct` | Kept at 100: an empty group has no mean. | correct | feedback line; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].feedback.generic` | What is the mean of no shares? | correct | feedback line; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[2].explain.text` | The mean of an empty set is undefined, so the centre stays put. It may win shares later, or stay empty. scikit... | correct | worked explanation; basis B8; 1 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].prose` | One group holds the shares with volatilities 30, 32 and 40. | correct | statement; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].question` | What is its sum of squares about its own centre? | correct | statement; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].widget.answer` | 56 | correct | key, recomputed; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].widget.wrong[0].value` | 34 | correct | slip value, recomputed from the mistake its line names; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].widget.wrong[1].value` | 18.67 | correct | slip value, recomputed from the mistake its line names; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].widget.wrong[2].value` | 12 | correct | slip value, recomputed from the mistake its line names; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].feedback.correct` | $16 + 4 + 36 = 56$ about the mean 34. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].feedback.generic` | Find the mean, then add the squared distances. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].feedback.byKey.mean` | You stopped at the centre, 34. Square the distances to it and add them. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].feedback.byKey.var` | You divided by 3. The sum of squares is not averaged. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].feedback.byKey.abs` | You added plain distances, $4 + 2 + 6$. Square them first. | correct | feedback line; basis B8; 10 script checks on this node |
| l16-groups-nobody-labelled | `quiz[3].explain.text` | The mean is 34, and the squared distances are 16, 4 and 36, so the sum is 56. This group gave 56 of the 64 in ... | correct | worked explanation; basis B8; 10 script checks on this node |
| l17-a-small-network | `objectives[0]` | Build a network with one hidden layer, follow one gradient step, and fit one with scikit-learn. | correct | statement; basis B1; 0 script checks on this node |
| l17-a-small-network | `objectives[1]` | Explain when a small network overfits, and why one seed is not enough. | correct | statement; basis B1; 0 script checks on this node |
| l17-a-small-network | `screens[0].prose` | A signal works when exactly one of two conditions holds: momentum up, or volume high, but not both. The corner... | correct | statement; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].question` | What is the largest number of corners one straight line can get right? | correct | statement; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].widget.answer` | 3 | correct | key, recomputed; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].widget.wrong[0].value` | 4 | correct | slip value, recomputed from the mistake its line names; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].widget.wrong[1].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].hints[0].text` | Try to cut off one corner on its own. | correct | hint, followed step by step; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].hints[1].text` | A line that isolates $(0, 0)$ gets that corner and both class 1 corners right. | correct | hint, followed step by step; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].hints[2].text` | The fourth corner, $(1, 1)$, then sits on the class 1 side: 3 of 4. | correct | hint, followed step by step; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].feedback.correct` | Three of four, an accuracy of 0.75, is the best any line does. | correct | feedback line; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].feedback.generic` | Try lines that cut off one corner, then two. | correct | feedback line; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].feedback.byKey.four` | No line does it: the two class 1 corners sit on a diagonal, with a class 0 corner on each side. | correct | feedback line; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].feedback.byKey.two` | Two is what a poor line gets. Cutting off one corner gets three. | correct | feedback line; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[0].explain.text` | Each class sits on a diagonal, so a line keeping both class 1 corners together keeps a class 0 corner too. The... | correct | worked explanation; basis B15; 1 script checks on this node |
| l17-a-small-network | `screens[1].prose` | A network with two hidden units. Each hidden unit adds its weighted inputs and its bias, then applies $\max(0,... | correct | statement; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].question` | Fill $h_1$, $h_2$ and $z$ for each corner. | correct | statement; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[0][1].answer` | 0 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[0][2].answer` | 0 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[0][2].wrong[0].value` | -1 | correct | slip value, recomputed from the mistake its line names; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[0][3].answer` | -2 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[0][3].wrong[0].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[1][1].answer` | 1 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[1][2].answer` | 0 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[1][3].answer` | 2 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[2][1].answer` | 1 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[2][2].answer` | 0 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[2][3].answer` | 2 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[3][1].answer` | 2 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[3][2].answer` | 1 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].widget.rows[3][3].answer` | -2 | correct | key, recomputed; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].hints[0].text` | $h_2$ is $x_1 + x_2 - 1$, floored at 0. | correct | hint, followed step by step; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].hints[1].text` | At $(0, 0)$, $x_1 + x_2 - 1 = -1$, so $h_2 = 0$. | correct | hint, followed step by step; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].hints[2].text` | At $(1, 1)$: $h_1 = 2$, $h_2 = 1$, $z = 8 - 8 - 2 = -2$. | correct | hint, followed step by step; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].feedback.correct` | $z = -2, 2, 2, -2$: positive exactly on the class 1 corners. | correct | feedback line; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].feedback.generic` | Apply $\max(0, \cdot)$ to each hidden unit before the output. | correct | feedback line; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].feedback.byKey.norelu` | You kept $h_2 = -1$ at $(0, 0)$. The unit floors negative values at 0. | correct | feedback line; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].feedback.byKey.norelu6` | You used $h_2 = -1$ at $(0, 0)$, giving $z = 6$. Floor $h_2$ at 0 first. | correct | feedback line; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[1].explain.text` | $h_2$ switches on only when both inputs are 1, and its weight $-8$ then cancels $h_1$'s $4 \times 2$. So $z$ i... | correct | worked explanation; basis B15; 7 script checks on this node |
| l17-a-small-network | `screens[2].prose` | The **hidden layer** builds new features $h_1, h_2$ from the old ones, and the **ReLU** $\max(0, \cdot)$ bends... | correct | statement; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].question` | What probability of class 1 does the network give the point $(0.5, 0.8)$? Give two decimal places. | correct | statement; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].widget.answer` | 0.69 | correct | key, recomputed; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].widget.wrong[0].value` | 0.8 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].widget.wrong[1].value` | 0.31 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].widget.wrong[2].value` | 0.96 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].hints[0].text` | Start with $h_1 = 1.3$. | correct | hint, followed step by step; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].hints[1].text` | $h_2 = \max(0, 1.3 - 1) = 0.3$, so $z = 5.2 - 2.4 - 2$. | correct | hint, followed step by step; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].hints[2].text` | $z = 0.8$ and $p = 1/(1 + e^{-0.8})$. | correct | hint, followed step by step; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].feedback.correct` | $z = 0.8$ and $p \approx 0.69$. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].feedback.generic` | Work out $h_1$, $h_2$, then $z$, then the logistic function. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].feedback.byKey.z` | You stopped at $z = 0.8$. Put it through the logistic function. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].feedback.byKey.flip` | You gave $1 - p$, the chance of class 0. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].feedback.byKey.noh2` | You left out $h_2 = 0.3$. Its weight $-8$ takes 2.4 off $z$. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[2].explain.text` | $h_1 = 1.3$, $h_2 = 0.3$, so $z = 4(1.3) - 8(0.3) - 2 = 0.8$. The logistic function gives $p \approx 0.69$. Th... | correct | worked explanation; basis B15; 10 script checks on this node |
| l17-a-small-network | `screens[3].prose` | Every arrow carries a weight and every unit after the inputs carries a bias. Our network is 2–2–1: two inputs,... | correct | statement; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].question` | How many parameters has a 2–8–1 network? | correct | statement; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].widget.answer` | 33 | correct | key, recomputed; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].widget.wrong[0].value` | 24 | correct | slip value, recomputed from the mistake its line names; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].widget.wrong[1].value` | 25 | correct | slip value, recomputed from the mistake its line names; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].widget.wrong[2].value` | 11 | correct | slip value, recomputed from the mistake its line names; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].hints[0].text` | Count weights layer by layer, then biases. | correct | hint, followed step by step; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].hints[1].text` | Inputs to hidden: $2 \times 8 = 16$ weights and 8 biases. | correct | hint, followed step by step; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].hints[2].text` | Hidden to output: 8 weights and 1 bias. $16 + 8 + 8 + 1$. | correct | hint, followed step by step; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].feedback.correct` | $16 + 8 + 8 + 1 = 33$. | correct | feedback line; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].feedback.generic` | Each layer has inputs times outputs weights, plus one bias per output. | correct | feedback line; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].feedback.byKey.weights` | You counted only the weights. The 8 hidden units and the output each have a bias too. | correct | feedback line; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].feedback.byKey.nohb` | You missed the 8 hidden biases. | correct | feedback line; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].feedback.byKey.units` | You counted units, not parameters. | correct | feedback line; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[3].explain.text` | A layer from $a$ units to $b$ units has $ab + b$ parameters. So 2–8–1 has $24 + 9 = 33$, and 10–16–16–1 has $1... | correct | worked explanation; basis B15; 12 script checks on this node |
| l17-a-small-network | `screens[4].prose` | The forward pass and the count in NumPy. `W1` has one row per hidden unit, so the hidden layer is `X @ W1.T + ... | correct | statement; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].question` | Complete `forward(X, W1, b1, W2, b2)` and `n_params(sizes)`. | correct | statement; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].widget.how` | Check runs 7 hidden tests: the four corners, the point $(0.5, 0.8)$, a network whose one hidden unit is switch... | correct | statement; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].hints[0].text` | `np.maximum(0, ...)` is the ReLU, applied element by element. | correct | hint, followed step by step; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].hints[1].text` | The output is `H @ W2 + b2`, then the logistic function. | correct | hint, followed step by step; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].hints[2].text` | For the count, pair each layer size with the next: `zip(sizes[:-1], sizes[1:])`. | correct | hint, followed step by step; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].feedback.correct` | The corners come out at 0.1192 and 0.8808, and the counts are 9, 33 and 465. | correct | feedback line; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].feedback.generic` | Some tests failed. The four corners should give `[0.1192, 0.8808, 0.8808, 0.1192]`. `X @ W1.T` needs `W1` with... | correct | feedback line; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[4].explain.text` | The switched-off case has $-1 - 2 < 0$ into its only hidden unit, so $h = 0$ and $p = \sigma(0.5) = 0.6225$. A... | correct | worked explanation; basis B15; 2 script checks on this node |
| l17-a-small-network | `screens[5].prose` | Where do weights come from? From a loss and **gradient descent**. The smallest case: input $x = 2$, target 3, ... | correct | statement; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].question` | Holding $w_2$ fixed, what is the slope $\partial L / \partial w_1$ at these weights? | correct | statement; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].widget.answer` | -4 | correct | key, recomputed; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].widget.wrong[0].value` | -1 | correct | slip value, recomputed from the mistake its line names; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].widget.wrong[1].value` | -2 | correct | slip value, recomputed from the mistake its line names; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].widget.wrong[2].value` | 4 | correct | slip value, recomputed from the mistake its line names; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].hints[0].text` | Chain rule: $\dfrac{dL}{dw_1} = \dfrac{dL}{d\hat y} \cdot \dfrac{d\hat y}{dh} \cdot \dfrac{dh}{dw_1}$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].hints[1].text` | $dL/d\hat y = \hat y - 3 = -1$ and $d\hat y/dh = w_2 = 2$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].hints[2].text` | $dh/dw_1 = x = 2$ while $w_1 x > 0$: so $-1 \times 2 \times 2$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].feedback.correct` | $-1 \times 2 \times 2 = -4$: raising $w_1$ lowers the loss fast. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].feedback.generic` | Multiply the three slopes along the chain from $L$ back to $w_1$. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].feedback.byKey.w2slope` | You gave the slope for $w_2$: $(\hat y - 3) h = -1$. For $w_1$ the chain runs through $w_2$ and $x$ as well. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].feedback.byKey.now2` | You left out $d\hat y/dh = w_2 = 2$. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].feedback.byKey.sign` | You lost the sign. The prediction is too low, so the loss falls as $w_1$ rises: the slope is negative. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[5].explain.text` | The slope for $w_2$ is $(\hat y - 3) h = -1$ and for $w_1$ it is $(\hat y - 3) w_2 x = -4$. Each is a single-v... | correct | worked explanation; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].prose` | A step of size $\eta$ moves each weight against its slope: $w_1 \to 0.5 + 4\eta$ and $w_2 \to 2 + \eta$. The c... | correct | statement; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].question` | What is the loss after one step of size 0.1? Give four decimal places. | correct | statement; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].widget.answer` | 0.3042 | correct | key, recomputed; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].widget.wrong[0].value` | 0.5 | correct | slip value, recomputed from the mistake its line names; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].widget.wrong[1].value` | 3.78 | correct | slip value, recomputed from the mistake its line names; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].hints[0].text` | New weights: $w_1 = 0.9$, $w_2 = 2.1$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].hints[1].text` | New prediction: $2.1 \times 0.9 \times 2 = 3.78$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].hints[2].text` | $L = \tfrac12 (3.78 - 3)^2$. | correct | hint, followed step by step; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].feedback.correct` | $\tfrac12(0.78)^2 = 0.3042$: better than 0.5, but the step already overshot 3. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].feedback.generic` | Move the weights, recompute the prediction, then the loss. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].feedback.byKey.before` | You gave the loss before the step. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].feedback.byKey.pred` | You gave the new prediction, 3.78. Square its error and halve it. | correct | feedback line; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[6].explain.text` | At $\eta = 0.1$ the prediction jumps from 2 to 3.78, past the target, and the loss is 0.3042. At $\eta = 0.5$ ... | correct | worked explanation; basis B16; 10 script checks on this node |
| l17-a-small-network | `screens[7].prose` | One step as a function. It returns the new weights and the loss after the step, so you can run it twice and wa... | correct | statement; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].question` | Complete `gd_step(w1, w2, x, y, lr)` for $\hat y = w_2 \max(0, w_1 x)$ and $L = \tfrac12(\hat y - y)^2$. | correct | statement; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].widget.how` | Check runs 6 hidden tests: the two steps above, a step of size 0, a dead unit with $w_1 x < 0$, a fresh case, ... | correct | statement; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].hints[0].text` | Work out both slopes before changing either weight. | correct | hint, followed step by step; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].hints[1].text` | `g1 = err * w2 * x` when `w1 * x > 0`, else 0; `g2 = err * h`. | correct | hint, followed step by step; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].hints[2].text` | Step, recompute the prediction with the new weights, and return the loss. | correct | hint, followed step by step; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].feedback.correct` | Both steps match, and the dead unit does not move at all. | correct | feedback line; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].feedback.generic` | Some tests failed. `gd_step(0.5, 2, 2, 3, 0.1)` should give `(0.9, 2.1, 0.3042)`. Use `max(0.0, w1 * x)` for t... | correct | feedback line; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].feedback.byKey.test-6` | With $x = -2$ and $w_1 = -0.5$, $w_1 x = 1 > 0$, so the unit is live. Test the sign of $w_1 x$, not of $w_1$. | correct | feedback line; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[7].explain.text` | With $w_1 = -0.5$ the unit's input is $-1$, so $h = 0$ and both slopes are 0: the weights never change. That i... | correct | worked explanation; basis B16; 9 script checks on this node |
| l17-a-small-network | `screens[8].prose` | Now scikit-learn on the rings, `make_rings(300, 7)`, tested on seed 8, with one hidden layer of $h$ units: `ML... | correct | statement; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].question` | Complete `mlp_width_report(widths, seed)`, returning test accuracies rounded to 4 places. | correct | statement; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].widget.how` | Check runs 7 hidden tests, against bands rather than exact values, because a network's score differs a little ... | correct | statement; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].hints[0].text` | Loop over `widths`, fit a fresh model each time. | correct | hint, followed step by step; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].hints[1].text` | Score on the test rows: `m.score(Xr_te, yr_te)`. | correct | hint, followed step by step; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].hints[2].text` | Pass `random_state=seed` so each run is repeatable. | correct | hint, followed step by step; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].feedback.correct` | With seed 0, one or two units score near 0.65, three 0.82 and eight 0.97. Over seeds 0 to 19, two units score ... | correct | feedback line; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].feedback.generic` | Some tests failed. Width 8 should score between 0.93 and 0.99 on the test rows. | misleading | Finding 2: a program that omits random_state fails test 2 or 3 first in 30 of 30 simulated runs (59 of 60 in a second run) and is shown this line, which names width 8 (it passes) and not the seed (script l17 note and check) |
| l17-a-small-network | `screens[8].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].feedback.byKey.test-6` | Seed 1 should reach 0.93 with three units. Pass `random_state=seed`. | correct | reached in Pyodide by the seed argument left unused (random_state=0): first fails test 6. An omitted random_state is not repeatable and fails test 2 or 3 first (see Finding 2) |
| l17-a-small-network | `screens[8].feedback.byKey.test-7` | Seed 5 should stay under 0.85 with three units. Pass `alpha=0.01`. | correct | feedback line; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[8].explain.text` | A ReLU unit draws one bend line: three can fence the centre in a triangle, and one or two cannot close a regio... | correct | worked explanation; basis B17; 37 script checks on this node |
| l17-a-small-network | `screens[9].prose` | The same 8-unit network on `make_noise(300, 4)`, tested on seed 5: labels are up with chance 0.54 whatever the... | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].question` | What has the network learned? | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[0].text` | Nothing: the best test accuracy is two rows in 300 above the 0.55 base rate; the training edge is fitted noise | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[1].text` | A small edge, since every seed beats a coin's 0.5 on the training rows | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[1].why` | You judged it on training rows and against 0.5. The base rate is 0.55, and on test rows two seeds fall below i... | correct | wrong option, shown false; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[2].text` | Seed 0 found the signal, so keep the seed 0 network and drop the other two | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[2].why` | You picked the seed by its test score. That is choosing on the test rows, and 0.5567 is still the base rate. | correct | wrong option, shown false; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[3].text` | It needs more hidden units, say 64, before it can find the pattern | correct | statement; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].widget.options[3].why` | You reached for width. There is no pattern: with 64 units training accuracy rises and test accuracy stays near... | correct | wrong option, shown false; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].hints[0].text` | Compare test accuracy with the base rate, not with 0.5. | correct | hint, followed step by step; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].hints[1].text` | Training accuracy rises with the seed's luck; test accuracy does not follow. | correct | hint, followed step by step; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].hints[2].text` | 0.5567, 0.5000, 0.4967 against 0.55. | correct | hint, followed step by step; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].feedback.correct` | No edge: the network memorised noise, and the test rows show it. | correct | feedback line; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].feedback.generic` | Look at the test column against the base rate. | correct | feedback line; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].feedback.byKey.b` | That is the trap: training accuracy above 0.5 looks like skill. Against the 0.55 base rate on test rows there ... | correct | feedback line; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].feedback.byKey.d` | That is the trap of width: more units fit more noise. With 64 units the training score rises further, not the ... | correct | feedback line; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[9].explain.text` | Training accuracy runs 0.58 to 0.65 while test accuracy is 0.50 to 0.56, around a base rate of 0.55. A wide ne... | correct | worked explanation; basis B18; 16 script checks on this node |
| l17-a-small-network | `screens[10].prose` | Put the slope for $w_1$ in order, for $\hat y = w_2 \max(0, w_1 x)$ and $L = \tfrac12(\hat y - y)^2$, holding ... | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].question` | Put the steps in order and leave out the one that does not belong. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[0].text` | $\dfrac{dL}{d\hat y} = \hat y - y = 2 - 3 = -1$: differentiate the square and halve. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[1].text` | $\dfrac{d\hat y}{dh} = w_2 = 2$: $\hat y$ is $w_2$ times $h$, with $w_2$ held fixed. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[2].text` | $\dfrac{dh}{dw_1} = x = 2$: the ReLU passes its input on, since $w_1 x = 1 > 0$. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[3].text` | $\dfrac{dL}{dw_1} = (-1)(2)(2) = -4$: the chain rule multiplies the three slopes. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[4].text` | A step of 0.1 gives $w_1 = 0.5 - 0.1 \times (-4) = 0.9$: move against the slope. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.lines[5].text` | $\dfrac{dh}{dw_1} = 1$, because the ReLU always has slope 1. | correct | statement; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].widget.answer` | ["d1", "d2", "d3", "d4", "d5"] | correct | key, recomputed; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].hints[0].text` | Three slopes along the chain, then their product, then the step. | correct | hint, followed step by step; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].hints[1].text` | The ReLU's slope is 1 only when its input is positive, and the inner slope is $x$. | correct | hint, followed step by step; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].hints[2].text` | The three factors may come in any order before the product. | correct | hint, followed step by step; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].feedback.correct` | $-4$, and a step of 0.1 lifts $w_1$ to 0.9. | correct | feedback line; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].feedback.generic` | Find each link of the chain, multiply, then step against the slope. | correct | feedback line; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].feedback.byKey.x1` | You gave the ReLU slope 1 everywhere. It is 0 for a negative input, and the inner derivative of $w_1 x$ is $x ... | correct | feedback line; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[10].explain.text` | Three local slopes, $-1$, 2 and 2, multiply to $-4$. A step of 0.1 against it moves $w_1$ to 0.9. With many we... | correct | worked explanation; basis B16; 1 script checks on this node |
| l17-a-small-network | `screens[11].prose` | A desk fits a 10–16–16–1 network to 250 days of returns with 10 features and reports 71% training accuracy. It... | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].question` | What do you ask for first? | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[0].text` | The hit rate on later days against the 0.54 base rate: 465 parameters can memorise 250 rows | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[1].text` | A deeper network, since 71% in training shows the ten features carry signal | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[1].why` | You took training accuracy as skill. With 465 parameters and 250 rows, 71% is easy to reach on noise. | correct | wrong option, shown false; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[2].text` | The training accuracy on a second seed, to check that the 71% is stable | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[2].why` | You checked the training score again. A stable training score says nothing about new days. | correct | wrong option, shown false; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[3].text` | Nothing more: 71% against a coin's 50% is already a large edge | correct | statement; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].widget.options[3].why` | You compared with 50%. The base rate is 54%, and 71% is a training score. | correct | wrong option, shown false; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].hints[0].text` | Count parameters against rows. | correct | hint, followed step by step; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].hints[1].text` | $176 + 272 + 17 = 465$ parameters for 250 days. | correct | hint, followed step by step; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].hints[2].text` | Ask for the hit rate on days after the training window, against the base rate. | correct | hint, followed step by step; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].feedback.correct` | Parameters outnumber rows, so only a later test window can show an edge. | correct | feedback line; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].feedback.generic` | Compare 465 parameters with 250 rows, then ask what has been measured. | correct | feedback line; basis B18; 3 script checks on this node |
| l17-a-small-network | `screens[11].explain.text` | 465 parameters on 250 rows can fit almost anything, so 71% in training proves nothing. Ask for the hit rate on... | correct | worked explanation; basis B18; 3 script checks on this node |
| l17-a-small-network | `summary.ideas[0]` | A hidden layer builds new features from the inputs, and the ReLU bends them; the output is a logistic regressi... | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.ideas[1]` | Weights come from gradient descent: the chain rule gives each slope with the other weights held fixed, and the... | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.ideas[2]` | A network needs scaled features, several seeds and many rows; on few noisy rows it fits the noise, and only he... | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.formula.name` | One hidden layer | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.formula.tex` | p = \sigma\big(w_2 \cdot \max(0, W_1 x + b_1) + b_2\big) | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.formula.note` | A layer from $a$ to $b$ units has $ab + b$ parameters. | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `summary.trap` | Reading training accuracy, or the best seed, as skill: a wide network on noise beats the base rate only on the... | correct | statement; basis B19; 0 script checks on this node |
| l17-a-small-network | `quiz[0].prose` | A hidden unit has weights $(-2, -1)$ and bias $-0.5$. Every row of the data has both features positive. | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].question` | What happens to this unit during training? | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[0].text` | Its input is negative on every row, so its output and slopes are 0: it never learns | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[1].text` | It learns quickly, because its weights are large in size | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[1].why` | You looked at the size, not the sign. Negative weights on positive inputs give a negative input, and the ReLU ... | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[2].text` | It outputs negative values that pull every prediction down | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[2].why` | You forgot the floor. The ReLU outputs 0 for any negative input. | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[3].text` | Its slope is 1, so it moves just like every other unit | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].widget.options[3].why` | You gave the ReLU slope 1 everywhere. It is 0 when the input is negative. | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].feedback.correct` | A dead unit: zero output, zero slope, no learning. | correct | feedback line; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].feedback.generic` | Work out the unit's input for a row with positive features. | correct | feedback line; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[0].explain.text` | $-2x_1 - x_2 - 0.5 < 0$ whenever both features are positive. The ReLU then outputs 0 and passes back slope 0, ... | correct | worked explanation; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[1].prose` | A network with no activation: $h = W_1 x$ with $W_1 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, then $z =... | correct | statement; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].question` | What is the second entry of $v$? | correct | statement; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].widget.answer` | 5 | correct | key, recomputed; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].widget.wrong[0].value` | 3 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].widget.wrong[1].value` | -1 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].widget.wrong[2].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].feedback.correct` | $v = w_2 W_1 = (3, 5)$: two layers collapse to one linear model. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].feedback.generic` | Multiply the row vector $w_2$ by $W_1$. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].feedback.byKey.first` | You gave the first entry, $3 \times 1 + (-1) \times 0 = 3$. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].feedback.byKey.order` | You multiplied in the wrong order: $W_1 w_2$ has second entry $0 \times 3 + 1 \times (-1) = -1$. $v = w_2 W_1$... | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].feedback.byKey.dropped` | You stopped at $3 \times 2$. The second hidden unit adds $(-1) \times 1$. | correct | feedback line; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[1].explain.text` | $z = w_2 (W_1 x) = (w_2 W_1) x$, and $w_2 W_1 = (3, 6 - 1) = (3, 5)$. Without a bend between them, stacked lay... | correct | worked explanation; basis B15; 10 script checks on this node |
| l17-a-small-network | `quiz[2].prose` | Three runs of the same 8-unit network on the rings use `random_state` 0, 1 and 2. They give test accuracies 0.... | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].question` | What should you report? | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[0].text` | The range, 0.96 to 0.97: each seed starts the weights elsewhere | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[1].text` | 0.97, the best run, since that network exists | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[1].why` | You reported the best seed. That choice was made on the test rows and flatters the method. | correct | wrong option, shown false; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[2].text` | 0.9667, the middle run, as the true accuracy | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[2].why` | You picked one run as the truth. Report the spread; the middle run is one draw. | correct | wrong option, shown false; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[3].text` | Nothing yet: fix the seed at 0 and the result is exact | correct | statement; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].widget.options[3].why` | You fixed the seed and called it exact. It is repeatable, not representative. | correct | wrong option, shown false; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].feedback.correct` | Report the spread across seeds. | correct | feedback line; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].feedback.generic` | Each seed starts the weights elsewhere and ends at a different network. | correct | feedback line; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[2].explain.text` | Each seed gives different starting weights and so a different fitted network. Reporting only the best of three... | correct | worked explanation; basis B17; 1 script checks on this node |
| l17-a-small-network | `quiz[3].prose` | You train a network by gradient descent on two raw features: daily volume in shares, around 2,000,000, and a r... | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].question` | What goes wrong? | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[0].text` | Volume's weight gets far larger slopes, so no one step size suits both; scale first | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[1].text` | Nothing goes wrong, because the weights adjust to any units | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[1].why` | You trusted the weights to absorb the units. They can, but one learning rate cannot move both at sensible spee... | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[2].text` | The return column dominates, since its values are small | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[2].why` | You have it backwards. The slope for a weight is proportional to its input, so the large column dominates. | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[3].text` | The ReLU units stop working on inputs larger than 1 | correct | statement; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].widget.options[3].why` | You blamed the activation. ReLU works at any size; the trouble is the step size. | correct | wrong option, shown false; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].feedback.correct` | Standardise before gradient descent, as before a penalty. | correct | feedback line; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].feedback.generic` | The slope for a weight carries its input as a factor. | correct | feedback line; basis B16; 2 script checks on this node |
| l17-a-small-network | `quiz[3].explain.text` | A weight's slope is proportional to its input, so volume's slopes are about $2 \times 10^8$ times return's. A ... | correct | worked explanation; basis B16; 2 script checks on this node |
| l18-bending-the-line | `objectives[0]` | Fit splines and an additive model, and choose the number of knots on held-out data. | correct | statement; basis B1; 0 script checks on this node |
| l18-bending-the-line | `objectives[1]` | Explain why an additive model cannot see an interaction. | correct | statement; basis B1; 0 script checks on this node |
| l18-bending-the-line | `screens[0].prose` | Price impact against order size, `make_impact(200, 21)`: the truth is a square-root law, dashed. The straight ... | correct | statement; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].question` | What impact does the line predict for an order of 1% of daily volume? Give two decimal places. | correct | statement; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].widget.answer` | 18.59 | correct | key, recomputed; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].widget.wrong[0].value` | 10 | correct | slip value, recomputed from the mistake its line names; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].widget.wrong[1].value` | 17.42 | correct | slip value, recomputed from the mistake its line names; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].hints[0].text` | The line is $17.417 + 1.170x$. | correct | hint, followed step by step; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].hints[1].text` | Put $x = 1$. | correct | hint, followed step by step; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].hints[2].text` | $17.417 + 1.170 = 18.587$. | correct | hint, followed step by step; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].feedback.correct` | 18.59 bp, where the truth is $10\sqrt{1} = 10$: the line overcharges small orders. | correct | feedback line; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].feedback.generic` | Put $x = 1$ into the line. | correct | feedback line; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].feedback.byKey.truth` | You gave the truth, $10\sqrt{1}$. The line predicts more. | correct | feedback line; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].feedback.byKey.intercept` | You gave the intercept, the prediction at size 0. | correct | feedback line; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[0].explain.text` | The line predicts 18.59 bp at 1% against a true 10, because it cannot bend. The polynomial bends, but just out... | correct | worked explanation; basis B20; 12 script checks on this node |
| l18-bending-the-line | `screens[1].prose` | Bend a line at one point with a **hinge**, $(x - c)^+ = \max(0, x - c)$: the payoff of a call struck at $c$. H... | correct | statement; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].question` | With $c = 4$ and $d = 2$, what is $f(6)$? | correct | statement; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].widget.answer` | 16 | correct | key, recomputed; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].widget.wrong[0].value` | 20 | correct | slip value, recomputed from the mistake its line names; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].widget.wrong[1].value` | 8 | correct | slip value, recomputed from the mistake its line names; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].hints[0].text` | Up to the knot the slope is 3; after it, $3 - d$. | correct | hint, followed step by step; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].hints[1].text` | $f(4) = 14$. | correct | hint, followed step by step; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].hints[2].text` | $f(6) = 2 + 18 - 2 \times 2$. | correct | hint, followed step by step; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].feedback.correct` | $f(6) = 16$: slope 3 up to the knot at 4, slope 1 after it. | correct | feedback line; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].feedback.generic` | Add the hinge term: $(6 - 4)^+ = 2$. | correct | feedback line; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].feedback.byKey.nohinge` | You left out the hinge. Past the knot it takes $d(x - c) = 4$ off. | correct | feedback line; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].feedback.byKey.twice` | You gave $f(2) = 8$, before the knot. | correct | feedback line; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[1].explain.text` | $f(2) = 8$, $f(6) = 20 - 4 = 16$ and $f(10) = 32 - 12 = 20$. The slope is 3 left of the knot and $3 - 2 = 1$ r... | correct | worked explanation; basis B20; 8 script checks on this node |
| l18-bending-the-line | `screens[2].prose` | A **linear spline** is a line plus one hinge per knot. It is linear in its coefficients, so least squares fits... | correct | statement; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].question` | The fit with knots at 5 and 20 has slope 3.822 on $x$, and coefficients $-2.459$ and $-0.488$ on the hinges at... | correct | statement; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].widget.answer` | 0.875 | correct | key, recomputed; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].widget.wrong[0].value` | 3.822 | correct | slip value, recomputed from the mistake its line names; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].widget.wrong[1].value` | 1.363 | correct | slip value, recomputed from the mistake its line names; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].widget.wrong[2].value` | -0.488 | correct | slip value, recomputed from the mistake its line names; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].hints[0].text` | Beyond 20 both hinges are switched on. | correct | hint, followed step by step; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].hints[1].text` | Each hinge adds its coefficient to the slope. | correct | hint, followed step by step; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].hints[2].text` | $3.822 - 2.459 - 0.488$. | correct | hint, followed step by step; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].feedback.correct` | $3.822 - 2.459 - 0.488 = 0.875$ bp per point of volume. | correct | feedback line; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].feedback.generic` | Add the line's slope and every hinge coefficient switched on past 20. | correct | feedback line; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].feedback.byKey.first` | You gave the slope before the first knot. | correct | feedback line; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].feedback.byKey.middle` | You gave the slope between 5 and 20. Past 20 the second hinge adds $-0.488$. | correct | feedback line; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].feedback.byKey.last` | You gave the last coefficient alone. The slope is the running sum. | correct | feedback line; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[2].explain.text` | The slope runs 3.822, then 1.363, then 0.875: steep for small orders, flat for large, like a square root. Two ... | correct | worked explanation; basis B20; 20 script checks on this node |
| l18-bending-the-line | `screens[3].prose` | A **cubic spline** joins cubic pieces so that the curve, its slope and its curvature are all continuous at eac... | correct | statement; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].question` | `SplineTransformer(n_knots=5, degree=3)` counts the two boundary knots among its 5. How many basis functions d... | correct | statement; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].widget.answer` | 7 | correct | key, recomputed; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].widget.wrong[0].value` | 9 | correct | slip value, recomputed from the mistake its line names; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].widget.wrong[1].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].widget.wrong[2].value` | 5 | correct | slip value, recomputed from the mistake its line names; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].widget.wrong[3].value` | 3 | correct | slip value, recomputed from the mistake its line names; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].hints[0].text` | Take the two boundary knots off the 5. | correct | hint, followed step by step; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].hints[1].text` | $K = 3$ interior knots. | correct | hint, followed step by step; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].hints[2].text` | $K + 4 = 7$, which is also $5 + 3 - 1$ columns. | correct | hint, followed step by step; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.correct` | $K = 3$, so $3 + 4 = 7$ basis functions: the 7 columns scikit-learn returns. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.generic` | Interior knots first, then add 4. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.byKey.nine` | You used all 5 knots as interior: $5 + 4$. Two of them are the ends of the data. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.byKey.noconst` | You left out the constant. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.byKey.knots` | You gave the number of knots, not of basis functions. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].feedback.byKey.interior` | You gave the interior knots, $K = 3$. Add 4 for the basis functions. | correct | feedback line; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[3].explain.text` | A cubic on the first piece takes 4 coefficients, and each interior knot adds one, $(x - c)^3_+$: $4 + K$. With... | correct | worked explanation; basis B21; 16 script checks on this node |
| l18-bending-the-line | `screens[4].prose` | Build the hinge columns, then fit by least squares. The coefficients come out as intercept, slope, then one pe... | correct | statement; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].question` | Complete `hinge_features(x, knots)` and `fit_linear_spline(x, y, knots)`. | correct | statement; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].widget.how` | Check runs 6 hidden tests. Three build hinges: two knots, none, and a knot beyond the data. Three fit: a plant... | correct | statement; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].hints[0].text` | `np.maximum(0, x - c)` is one hinge column. | correct | hint, followed step by step; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].hints[1].text` | `np.column_stack([x] + [...])` puts them side by side. | correct | hint, followed step by step; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].hints[2].text` | Add a column of ones, then `np.linalg.lstsq(A, y, rcond=None)[0]`. | correct | hint, followed step by step; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].feedback.correct` | The planted target comes back exactly: 1, 2, $-3$ and 1.5. | correct | feedback line; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].feedback.generic` | Some tests failed. The planted fit should return `[1.0, 2.0, -3.0, 1.5]`. `lstsq` returns four things; take th... | correct | feedback line; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[4].explain.text` | Least squares recovers the planted slopes because the target is exactly a line plus two hinges. A knot at 10 o... | correct | worked explanation; basis B20; 2 script checks on this node |
| l18-bending-the-line | `screens[5].prose` | Cubic splines on the impact data: `SplineTransformer(n_knots=k, degree=3)` then `LinearRegression`, for five v... | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].question` | How should you choose the number of knots? | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[0].text` | On a validation split carved from the training rows, since training $R^2$ rises at each bar | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[1].text` | As many as possible, since training $R^2$ keeps climbing to 0.9652 | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[1].why` | You followed training fit. More knots fit the training rows better across these bars, while test fit falls aft... | correct | wrong option, shown false; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[2].text` | By the best test bar, $k = 3$, and report its 0.9439 | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[2].why` | You chose on the test rows and then reported them. The test score is then no longer honest. | correct | wrong option, shown false; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[3].text` | Always 5, the default, since the bars barely differ | correct | statement; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].widget.options[3].why` | You picked a default. At 40 knots test fit is clearly worse; the choice matters. | correct | wrong option, shown false; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].hints[0].text` | Which bars keep rising? | correct | hint, followed step by step; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].hints[1].text` | Training $R^2$ rises from 0.9575 to 0.9652; test peaks at 3 knots and falls. | correct | hint, followed step by step; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].hints[2].text` | Choose on held-out rows that are not the test rows. | correct | hint, followed step by step; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].feedback.correct` | Choose on a validation split, then report the test rows once. | correct | feedback line; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].feedback.generic` | A setting chosen by the test rows makes them a second training set. | correct | feedback line; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[5].explain.text` | Fitting on the first 150 training rows and validating on the last 50 picks 5 knots, 0.9495, just ahead of 3 at... | correct | worked explanation; basis B22; 14 script checks on this node |
| l18-bending-the-line | `screens[6].prose` | Two features, `make_additive(300, 31)`. An **additive model** fits $y = f_1(x_1) + f_2(x_2)$, each $f_j$ a spl... | correct | statement; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].question` | `SplineTransformer(n_knots=5, degree=3)` on both columns gives how many columns in all? | correct | statement; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].widget.answer` | 14 | correct | key, recomputed; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].widget.wrong[0].value` | 7 | correct | slip value, recomputed from the mistake its line names; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].widget.wrong[1].value` | 49 | correct | slip value, recomputed from the mistake its line names; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].hints[0].text` | Each feature gets its own basis. | correct | hint, followed step by step; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].hints[1].text` | 7 columns per feature. | correct | hint, followed step by step; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].hints[2].text` | $7 + 7$. | correct | hint, followed step by step; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].feedback.correct` | 14 columns: 7 for each feature, and one linear model on all of them. | correct | feedback line; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].feedback.generic` | Count the basis of one feature, then for both. | correct | feedback line; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].feedback.byKey.one` | You counted one feature's basis. Both columns are expanded. | correct | feedback line; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].feedback.byKey.prod` | You multiplied the bases. An additive model adds them, so it has no cross terms. | correct | feedback line; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[6].explain.text` | Each feature gets 7 columns, 14 in all, and one least-squares fit finds every coefficient. The fitted $f_1$ fo... | correct | worked explanation; basis B23; 10 script checks on this node |
| l18-bending-the-line | `screens[7].prose` | Both fits as functions. `x_tr, y_tr` and `x_te, y_te` hold the impact data; `make_additive` is defined. | correct | statement; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].question` | Complete `spline_r2(n_knots)` and `additive_r2(interaction)`. | correct | statement; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].widget.how` | Check runs 5 hidden tests: three knot counts on the impact data, then the additive data without and with an in... | correct | statement; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].hints[0].text` | `x_tr` is one column: pass `x_tr[:, None]`. | correct | hint, followed step by step; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].hints[1].text` | `make_pipeline(SplineTransformer(n_knots=k, degree=3), LinearRegression())`. | correct | hint, followed step by step; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].hints[2].text` | `m.score` returns $R^2$ for a regression. | correct | hint, followed step by step; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].feedback.correct` | Five knots: 0.9598 in training, 0.9417 in test; the additive model reaches 0.9101. | correct | feedback line; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].feedback.generic` | Some tests failed. `spline_r2(5)` should be `(0.9598, 0.9417)`. A single feature must be a column: `x_tr[:, No... | correct | feedback line; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[7].explain.text` | At 40 knots training $R^2$ is 0.9652 and test 0.9347: more knots, worse prediction. With an interaction of 1.0... | correct | worked explanation; basis B22; 2 script checks on this node |
| l18-bending-the-line | `screens[8].prose` | Add an interaction to the truth: `make_additive(300, 31, interaction=1.0)` puts a term $x_1 x_2$ in $y$. Test ... | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].question` | What repairs the additive model? | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[0].text` | Nothing inside it: no $f_1(x_1) + f_2(x_2)$ makes $x_1 x_2$, so add that column | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[1].text` | More knots, so that each curve $f_j$ can follow the data more closely | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[1].why` | You reached for flexibility. Each $f_j$ still sees one feature; at 20 knots test $R^2$ falls to 0.172. | correct | wrong option, shown false; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[2].text` | A ridge penalty on the spline coefficients to stop the overfit | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[2].why` | You treated it as variance. The model is biased: no setting of its coefficients makes $x_1 x_2$. | correct | wrong option, shown false; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[3].text` | Standardise both features before the spline columns are built | correct | statement; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].widget.options[3].why` | You blamed scaling. Both features already run from $-2$ to 2; the shape is what is missing. | correct | wrong option, shown false; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].hints[0].text` | What does $x_1 x_2$ depend on? | correct | hint, followed step by step; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].hints[1].text` | An additive model adds a function of $x_1$ to a function of $x_2$. | correct | hint, followed step by step; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].hints[2].text` | Its effect of $x_1$ cannot change with $x_2$, which is what $x_1 x_2$ needs. | correct | hint, followed step by step; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].feedback.correct` | By construction an additive model misses interactions; add the term yourself. | correct | feedback line; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].feedback.generic` | Ask whether any $f_1(x_1) + f_2(x_2)$ can equal $x_1 x_2$. | correct | feedback line; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].feedback.byKey.b` | That is the trap: knots add flexibility along each feature, not across them. Test $R^2$ falls from 0.3292 to 0... | correct | feedback line; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[8].explain.text` | In an additive model the effect of $x_1$ is the same at every $x_2$, but with $x_1 x_2$ it changes sign with $... | correct | worked explanation; basis B23; 4 script checks on this node |
| l18-bending-the-line | `screens[9].prose` | Why is a linear spline $f(x) = \beta_0 + \beta_1 x + d_1 (x - c_1)^+ + d_2 (x - c_2)^+$, with $c_1 < c_2$, con... | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].question` | Put the steps in order and leave out the one that does not belong. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[0].text` | $(x - c_j)^+$ is 0 up to $c_j$ and $x - c_j$ after it: a call payoff struck at $c_j$. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[1].text` | Both pieces give 0 at $x = c_j$, so each hinge is continuous at its knot. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[2].text` | A sum of continuous functions is continuous, so $f$ has no jump at either knot. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[3].text` | Left of $c_1$ both hinges are 0, so the slope is $\beta_1$. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[4].text` | Between $c_1$ and $c_2$ the first hinge adds slope $d_1$: the slope is $\beta_1 + d_1$. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[5].text` | Past $c_2$ the slope is $\beta_1 + d_1 + d_2$: the running sum of the coefficients. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.lines[6].text` | At each knot $c_j$ the curve jumps by $d_j$. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].widget.answer` | ["d1", "d2", "d3", "d4", "d5", "d6"] | correct | key, recomputed; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].hints[0].text` | Start from what one hinge looks like. | correct | hint, followed step by step; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].hints[1].text` | Continuity first, from the hinge's value at its knot; then the slopes, piece by piece. | correct | hint, followed step by step; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].hints[2].text` | Hinge, continuous hinge, continuous sum, then slopes left to right. | correct | hint, followed step by step; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].feedback.correct` | Continuous at every knot, with slopes that are running sums. | correct | feedback line; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].feedback.generic` | Describe one hinge first, then continuity, then the slopes. | correct | feedback line; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].feedback.byKey.x1` | You put a jump at the knot. A hinge is 0 at its knot from both sides; $d_j$ changes the slope, not the level. | correct | feedback line; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[9].explain.text` | Each hinge is 0 at its own knot from both sides, so the sum cannot jump. Each one switched on adds its coeffic... | correct | worked explanation; basis B20; 1 script checks on this node |
| l18-bending-the-line | `screens[10].prose` | The square-root law says cost grows more slowly than size, so splitting an order can save. Splitting size $s$ ... | correct | statement; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].question` | Above what order size does splitting in two save more than 5 bp? Give one decimal place. | correct | statement; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].widget.answer` | 3.0 | correct | key, recomputed; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].widget.wrong[0].value` | 2.9 | correct | slip value, recomputed from the mistake its line names; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].widget.wrong[1].value` | 1 | correct | slip value, recomputed from the mistake its line names; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].hints[0].text` | Drag the point to where the curve crosses 5 bp. | correct | hint, followed step by step; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].hints[1].text` | At $s = 2$ the saving is 3.54 bp; at $s = 5$ it is 7.26. | correct | hint, followed step by step; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].hints[2].text` | The crossing is just above 3. | correct | hint, followed step by step; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].feedback.correct` | About 3.0% of daily volume: above it, two halves save more than 5 bp. | correct | feedback line; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].feedback.generic` | Read where the saving curve crosses the 5 bp line. | correct | feedback line; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].feedback.byKey.law` | You used the square-root law itself: $10\sqrt{s}(1 - 1/\sqrt{2}) = 5$ gives 2.91. The question asks the fitted... | correct | feedback line; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].feedback.byKey.small` | You read a size where the saving is under 2 bp. | correct | feedback line; basis B24; 10 script checks on this node |
| l18-bending-the-line | `screens[10].explain.text` | The fitted saving crosses 5 bp at $s \approx 3.0$, close to the 2.91 of the true law. A line says the saving i... | correct | worked explanation; basis B24; 10 script checks on this node |
| l18-bending-the-line | `summary.ideas[0]` | A spline is a set of features for a linear model: a line plus a hinge $(x - c)^+$ per knot, or cubic pieces wi... | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.ideas[1]` | Adding knots to those already there never lowers training $R^2$, so training fit cannot choose them. Choose th... | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.ideas[2]` | An additive model $f_1(x_1) + f_2(x_2)$ is fitted in one least-squares step and each piece can be read, but it... | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.formula.name` | Linear spline | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.formula.tex` | f(x) = \beta_0 + \beta_1 x + \sum_{j=1}^{K} d_j (x - c_j)^+ | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.formula.note` | Slope after knot $c_j$: $\beta_1 + d_1 + \dots + d_j$. | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `summary.trap` | Adding knots to an additive model to catch an interaction: it only adds variance, because no sum of one-featur... | correct | statement; basis B25; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].prose` | You put a knot at 60% of daily volume, but no order in the data is larger than 50%. | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].question` | What happens to that hinge column? | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[0].text` | It is all zeros, so least squares cannot pin its coefficient down | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[1].text` | It fits the largest orders more closely than before | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[1].why` | You assumed every column helps. Below its knot a hinge is 0, and every order is below 60. | correct | wrong option, shown false; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[2].text` | It makes the fit continuous at 50, where the data end | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[2].why` | You confused it with a boundary knot. It never switches on inside the data. | correct | wrong option, shown false; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[3].text` | It raises the training $R^2$ by one degree of freedom | correct | statement; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].widget.options[3].why` | You counted a column as a free gain. A column of zeros explains nothing. | correct | wrong option, shown false; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].feedback.correct` | A knot with no data beyond it gives a zero column. | correct | feedback line; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].feedback.generic` | Work out $(x - 60)^+$ for an order of 50. | correct | feedback line; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[0].explain.text` | $(x - 60)^+ = 0$ for every order up to 50, so the column is all zeros. Its coefficient has no effect inside th... | correct | worked explanation; basis B20; 1 script checks on this node |
| l18-bending-the-line | `quiz[1].prose` | At size 55, just past the data, the 5-knot spline with `extrapolation="linear"` predicts 85.13 bp, the degree-... | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].question` | What should you conclude? | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[0].text` | Beyond the data every learner guesses; the linear tail guesses less wildly, but neither is evidence | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[1].text` | The spline is right beyond the data, since it scored well inside it | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[1].why` | You carried the test score outside the data. $R^2$ was measured on sizes 0 to 50 only. | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[2].text` | The polynomial is better, since its test $R^2$ of 0.9381 was close | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[2].why` | You trusted a score from inside the data. Outside it the polynomial is off by 142 bp. | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[3].text` | Splines never extrapolate, so the value 85.13 must be a bug | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].widget.options[3].why` | You thought splines stop at the data. scikit-learn extends them as you ask: constant, linear or periodic. | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].feedback.correct` | Beyond the boundary knots there is no data; any prediction there is a choice of tail. | correct | feedback line; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].feedback.generic` | Ask what the training rows say about size 55. | correct | feedback line; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[1].explain.text` | Inside the data both learners score above 0.93; at 55 they disagree by 131 bp. The spline's linear tail is clo... | correct | worked explanation; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].prose` | Instead of choosing a few knots, you keep 40 knots and add a ridge penalty on the spline coefficients. | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].question` | What does the penalty do? | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[0].text` | It shrinks the coefficients: less wiggle, but a flatter curve too; tune it on validation | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[1].text` | It removes the knots that are not needed, as the lasso would | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[1].why` | You described the lasso. A ridge penalty shrinks every coefficient and removes none. | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[2].text` | It makes the fitted curve linear in $x$ again, whatever its size | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[2].why` | You took a limit for the rule, and the wrong one. A huge ridge penalty gives a flat line at the mean, and a sm... | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[3].text` | Nothing, because spline columns are already on one scale | correct | statement; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].widget.options[3].why` | You confused the penalty with scaling. One scale makes the penalty fair; it does not do its job. | correct | wrong option, shown false; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].feedback.correct` | A penalty is the smooth alternative to few knots. | correct | feedback line; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].feedback.generic` | Recall what a ridge penalty does to coefficients. | correct | feedback line; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[2].explain.text` | A ridge penalty pulls every spline coefficient towards zero: the curve wiggles less, but it is also flattened ... | correct | worked explanation; basis B22; 3 script checks on this node |
| l18-bending-the-line | `quiz[3].prose` | A linear spline has knots at 5, 15 and 30. | correct | statement; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].question` | How many coefficients does it have, counting the intercept? | correct | statement; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].widget.answer` | 5 | correct | key, recomputed; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].widget.wrong[0].value` | 4 | correct | slip value, recomputed from the mistake its line names; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].widget.wrong[1].value` | 7 | correct | slip value, recomputed from the mistake its line names; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].feedback.correct` | Intercept, slope and three hinges: 5. | correct | feedback line; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].feedback.generic` | Count the line's two coefficients, then one per knot. | correct | feedback line; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].feedback.byKey.noint` | You left out the intercept. | correct | feedback line; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].feedback.byKey.cubic` | You used the cubic count, $K + 4$. A linear spline has $K + 2$. | correct | feedback line; basis B20; 7 script checks on this node |
| l18-bending-the-line | `quiz[3].explain.text` | A line has 2 coefficients and each knot adds a hinge: $2 + 3 = 5$. A cubic spline with the same knots has $3 +... | correct | worked explanation; basis B20; 7 script checks on this node |
| l19-which-learner | `objectives[0]` | Compare learners on one table of test scores, and choose one from the shape, size and noise of the data. | correct | statement; basis B1; 0 script checks on this node |
| l19-which-learner | `objectives[1]` | Explain why a learner chosen on the test rows cannot be reported on them. | correct | statement; basis B1; 0 script checks on this node |
| l19-which-learner | `screens[0].prose` | Five learners, each after `StandardScaler`: logistic regression, 15-nearest neighbours, an RBF support vector ... | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].question` | Before the scores appear: how will the five compare? | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[0].text` | All within a point of each other: when the truth is a line, nothing beats a line | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[1].text` | The network well ahead, since it is the most flexible learner | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[1].why` | You equated flexibility with skill. With a straight truth, flexibility has nothing to add. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[2].text` | Logistic regression well behind, since it can only draw a line | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[2].why` | You forgot the truth here is a line. Logistic regression draws exactly the right shape. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[3].text` | Nearest neighbours well behind, since it has no model at all | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].widget.options[3].why` | You expected the model-free learner to lose. With 300 rows in 2 features it does fine. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].hints[0].text` | What shape is the best boundary for two overlapping round clouds? | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].hints[1].text` | A straight line between them. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].hints[2].text` | Every learner can draw a line, so none can do better than one. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].feedback.correct` | 0.9633, 0.9633, 0.9633, 0.9567, 0.96: a tie, so the simplest wins. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].feedback.generic` | Picture the best boundary, then ask who can draw it. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].feedback.byKey.b` | You expected the network to win by flexibility. It scored 0.9567, the lowest by a whisker. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[0].explain.text` | When the truth is a line, the linear model is already right and every flexible learner merely ties: 0.9633, 0.... | correct | worked explanation; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].prose` | Second problem: `make_rings`, class 1 in the centre and class 0 in a ring round it. | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].question` | Which learner fails? | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[0].text` | Logistic regression | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[1].text` | The additive model | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[1].why` | You expected the additive model to fail. $f_1(x_1) + f_2(x_2)$ can make $x_1^2 + x_2^2$, a sum of one-feature ... | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[2].text` | Nearest neighbours | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[2].why` | You expected the local learner to fail. A centre and a ring are exactly what neighbours see. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[3].text` | None of them | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].widget.options[3].why` | You missed that one learner can draw only straight lines. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].hints[0].text` | Which learner draws only straight boundaries? | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].hints[1].text` | The rings need a closed curve. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].hints[2].text` | $x_1^2 + x_2^2$ is additive, so splines manage it; a line cannot. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].feedback.correct` | Logistic regression scores 0.5067; every flexible learner reaches about 0.98. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].feedback.generic` | Ask which learner cannot close a region. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[1].explain.text` | A curved boundary breaks the linear model, 0.5067, and any flexible learner mends it: 0.9767, 0.9767, 0.9733 a... | imprecise | Finding 3: the two pairs are seeds (9, 10) and (11, 12), not named; over 30 fresh pairs (seeds 500 to 529) the flexible learners run 0.94 to 0.99 (script l19) |
| l19-which-learner | `screens[2].prose` | Third problem: `make_quadrants`. Class 1 when the two features share a sign, with 10% of labels flipped at ran... | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].question` | Which learners fail? Select all that apply. | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[0].text` | Logistic regression | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[1].text` | The additive model | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[2].text` | Nearest neighbours | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[2].why` | You expected the local learner to fail. Each quadrant is a solid block, which neighbours handle. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[3].text` | The support vector machine | correct | statement; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].widget.options[3].why` | You expected the kernel to fail. The RBF kernel can draw the four blocks. | correct | wrong option, shown false; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].hints[0].text` | Is the rule a sum of a curve in $x_1$ and a curve in $x_2$? | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].hints[1].text` | Sharing a sign is about the product $x_1 x_2$. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].hints[2].text` | Both the linear and the additive model cannot express a product. | correct | hint, followed step by step; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].feedback.correct` | Logistic 0.4767 and additive 0.4567: both below a coin. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].feedback.generic` | Ask which learners can express a product of the features. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].feedback.byKey.a` | Right that logistic fails, but the additive model fails too: no sum of one-feature curves makes $x_1 x_2$. | correct | feedback line; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[2].explain.text` | An interaction breaks both the linear and the additive model by construction: 0.4767 and 0.4567. The others re... | correct | worked explanation; basis B26; 4 script checks on this node |
| l19-which-learner | `screens[3].prose` | Fourth problem: `make_wide(60, 4)`, tested on `make_wide(300, 5)`. The signal sits in 2 columns, as in the str... | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].question` | Which learner suffers most? | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[0].text` | Nearest neighbours: 18 noise columns swamp its distances | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[1].text` | Logistic regression: 20 coefficients are too many for 60 rows | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[1].why` | You expected the simplest to overfit first. Its 21 parameters do best here, 0.9233. | correct | wrong option, shown false; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[2].text` | The network: it has the most parameters | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[2].why` | You expected parameter count to decide. The network scored 0.9067, behind logistic regression and the SVM. | correct | wrong option, shown false; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[3].text` | None: with the signal in 2 columns all tie | correct | statement; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].widget.options[3].why` | You expected the noise columns to be ignored. Distances cannot ignore them. | correct | wrong option, shown false; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].hints[0].text` | Which learner treats every column alike? | correct | hint, followed step by step; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].hints[1].text` | A distance adds 18 noisy squared gaps to 2 informative ones. | correct | hint, followed step by step; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].hints[2].text` | That is the curse of dimension for nearest neighbours. | correct | hint, followed step by step; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].feedback.correct` | Nearest neighbours drops to 0.89; logistic regression leads at 0.9233. | correct | feedback line; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].feedback.generic` | Think about what a distance between two rows is made of here. | correct | feedback line; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[3].explain.text` | Few rows and many noisy features hurt the distance-based learner most, 0.89: neighbours in 20 dimensions are m... | correct | worked explanation; basis B26; 5 script checks on this node |
| l19-which-learner | `screens[4].prose` | Fifth problem: `make_noise`, labels up with chance 0.54 whatever the features say. On the 300 test rows the ba... | correct | statement; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].question` | What is the $t$ statistic of a hit rate of 0.5567 against the base rate 0.55 on 300 rows? Give two decimal pla... | correct | statement; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].widget.answer` | 0.23 | correct | key, recomputed; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].widget.wrong[0].value` | 1.96 | correct | slip value, recomputed from the mistake its line names; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].widget.wrong[1].value` | 0.01 | correct | slip value, recomputed from the mistake its line names; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].hints[0].text` | $t = (\hat h - b) / \sqrt{b(1 - b)/n}$. | correct | hint, followed step by step; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].hints[1].text` | $\sqrt{0.55 \times 0.45 / 300} = 0.0287$. | correct | hint, followed step by step; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].hints[2].text` | $(0.5567 - 0.55) / 0.0287$. | correct | hint, followed step by step; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].feedback.correct` | $t \approx 0.23$, far below 2: no edge at all. | correct | feedback line; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].feedback.generic` | Use the base rate 0.55, not 0.5, in both places. | correct | feedback line; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].feedback.byKey.coin` | That is the trap: you tested against a coin, 0.5. Against the base rate 0.55 the edge is 0.0067, $t \approx 0.... | correct | feedback line; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].feedback.byKey.nosqrt` | You stopped at the gap, 0.0067. Divide it by the standard error $\sqrt{b(1 - b)/n} = 0.0287$. | correct | feedback line; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[4].explain.text` | $0.0067 / 0.0287 \approx 0.23$: an edge of 2 rows in 300. On noise every learner sits at the base rate, and ne... | correct | worked explanation; basis B27; 10 script checks on this node |
| l19-which-learner | `screens[5].prose` | The whole table. Level 1 split a squared error as $E[\text{error}] = \text{bias}^2 + \text{variance} + \text{n... | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].question` | What decides which learner to use? | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[0].text` | The shape of the truth, the rows per feature, the noise, and what must be explained | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[1].text` | The learner with the highest average score across the five rows | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[1].why` | You averaged across problems. Your problem is one row, and the average hides that each learner fails somewhere... | correct | wrong option, shown false; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[2].text` | The most flexible learner, since flexibility never hurts | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[2].why` | You assumed flexibility is free. On the wide and noise rows it costs accuracy. | correct | wrong option, shown false; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[3].text` | The newest learner, since it improves on the older ones | correct | statement; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].widget.options[3].why` | You ranked by age. The table has no winner across its rows. | correct | wrong option, shown false; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].hints[0].text` | Look for a column that wins every row. | correct | hint, followed step by step; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].hints[1].text` | There is none: each learner loses somewhere. | correct | hint, followed step by step; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].hints[2].text` | Each row's winner follows from how its data were made. | correct | hint, followed step by step; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].feedback.correct` | The data decide: shape, rows per feature, noise, and the need to explain. | correct | feedback line; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].feedback.generic` | Find what made each row's winner win. | correct | feedback line; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[5].explain.text` | Simple learners hold up where the truth is simple or the rows are few; flexibility wins where the truth is cur... | correct | worked explanation; basis B26; 32 script checks on this node |
| l19-which-learner | `screens[6].prose` | What each learner needs before fitting. Logistic regression here carries scikit-learn's default ridge penalty.... | correct | statement; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].canvas.params.rows[3][1]` | width, penalty, seed | misleading | Finding 1: a seed is not a setting to tune; l17 quiz[2] says to report the spread across seeds, and picking the best seed selects on noise (ISLP 5.1; script l19 check on this path) |
| l19-which-learner | `screens[6].question` | Without a scaler in front, does each learner's fit change if one feature is measured in different units? Type ... | correct | statement; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[0][1].answer` | yes | correct | key, recomputed; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[1][1].answer` | yes | correct | key, recomputed; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[2][1].answer` | yes | correct | key, recomputed; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[3][1].answer` | yes | correct | key, recomputed; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[4][1].answer` | no | correct | key, recomputed; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].widget.rows[4][1].wrong[0].text` | yes | correct | statement; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].hints[0].text` | Distances, gradient steps and penalties all read the units. | correct | hint, followed step by step; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].hints[1].text` | A penalty charges coefficients, and a coefficient's size depends on its feature's units. | correct | hint, followed step by step; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].hints[2].text` | Only the spline columns, each built from its own feature's range, are unaffected. | correct | hint, followed step by step; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].feedback.correct` | Four yes, one no: scale before every learner that uses distances, gradients or a penalty. | correct | feedback line; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].feedback.generic` | Ask whether each learner uses a distance, a gradient step or a penalty. | correct | feedback line; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].feedback.byKey.addyes` | You expected the splines to need scaling. Each feature's basis is built from its own range, so its units drop ... | correct | feedback line; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[6].explain.text` | Nearest neighbours and the SVM measure distances, the network takes gradient steps, and the penalised logistic... | correct | worked explanation; basis B28; 6 script checks on this node |
| l19-which-learner | `screens[7].prose` | Fill the table in code. `PROBLEMS` maps a name to `(X_train, y_train, X_test, y_test)` and `LEARNERS` maps a n... | correct | statement; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].question` | Complete `fit_table(problems, learners)`, returning test accuracies rounded to 4 places. | correct | statement; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].widget.how` | Check runs 6 hidden tests: single cells, two four-learner rows, a two-by-two block, the network's rings cell, ... | correct | statement; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].hints[0].text` | Two loops: problems outside, learners inside. | correct | hint, followed step by step; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].hints[1].text` | Build a fresh model with `make()` for every cell. | correct | hint, followed step by step; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].hints[2].text` | `round(m.score(X_test, y_test), 4)` fills the cell. | correct | hint, followed step by step; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].feedback.correct` | The table reproduces: 0.5067 for logistic on the rings, 0.4567 for the additive model on the quadrants. | correct | feedback line; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].feedback.generic` | Some tests failed. The rings row for logistic should be 0.5067. Each problem unpacks into four arrays. | correct | feedback line; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].feedback.byKey.test-6` | Your table is right, but you did not build exactly one model per cell. Call `learners[name]()` once for each c... | correct | feedback line; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[7].explain.text` | Each cell builds its own model, so a fitted model you keep is never overwritten by the next fit. scikit-learn'... | correct | worked explanation; basis B29; 9 script checks on this node |
| l19-which-learner | `screens[8].prose` | Choosing a learner by its test score and then reporting that score is choosing on the test rows. Choose on a v... | correct | statement; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].question` | Complete `choose_on_validation`, sending a tie to the learner listed first. | correct | statement; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].widget.how` | Check runs 6 hidden tests: one per problem, with the last 100 training rows as validation (20 for the 60-row w... | correct | statement; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].hints[0].text` | Loop over `learners.items()` in order. | correct | hint, followed step by step; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].hints[1].text` | Keep the first winner: replace only when `acc > best_acc`. | correct | hint, followed step by step; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].hints[2].text` | Refit the winner with `learners[best]().fit(X, y)` before scoring the test rows. | correct | hint, followed step by step; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].feedback.correct` | Ties go to the simpler learner: logistic on the street, additive on the rings. | correct | feedback line; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].feedback.generic` | Some tests failed. On the quadrants the SVM should win, with test accuracy 0.8567. Check the slices `X[:-n_val... | correct | feedback line; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].feedback.byKey.test-6` | A learner that memorises its rows won your validation. Fit on `X[:-n_val]` only, then score on the last `n_val... | correct | feedback line; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[8].explain.text` | On the street, logistic regression and nearest neighbours tie at 0.97, and the simpler one wins. On the noise,... | correct | worked explanation; basis B29; 13 script checks on this node |
| l19-which-learner | `screens[9].prose` | A researcher must predict next-day direction from 20 features on 750 days, split in time order. Up days run at... | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].question` | Which plan matches the table? | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[0].text` | Logistic regression, then a network to compare; report the test hit rate beside the base rate | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[1].text` | The RBF SVM first, since it never scored worst on any row of the table | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[1].why` | You picked the safest column. The problem looks like the noise row, where the SVM's 0.5567 was the base rate. | correct | wrong option, shown false; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[2].text` | Fit all five, keep the best on the test days, and report that score | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[2].why` | That picks the winner on the test rows, so the reported score is biased upwards. | correct | wrong option, shown false; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[3].text` | Nearest neighbours, since daily returns form local clusters | correct | statement; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].widget.options[3].why` | You trusted locality. With 20 noisy features, distances are mostly noise, as the wide row showed. | correct | wrong option, shown false; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].hints[0].text` | Which rows look like this problem? | correct | hint, followed step by step; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].hints[1].text` | About 37 rows per feature and a weak signal: the wide row and the noise row. | correct | hint, followed step by step; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].hints[2].text` | Start simple, compare with one flexible learner, choose on validation, and report against the base rate. | correct | hint, followed step by step; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].feedback.correct` | Start simple, compare once, choose on validation, report the hit rate with the base rate. | correct | feedback line; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].feedback.generic` | Match the problem to a row first. | correct | feedback line; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].feedback.byKey.c` | You chose on the test days. The best of five on the same rows overstates the edge. | correct | feedback line; basis B29; 2 script checks on this node |
| l19-which-learner | `screens[9].explain.text` | 750 days and 20 features is about 37 rows per feature with heavy noise: the wide and noise rows. Logistic regr... | correct | worked explanation; basis B29; 2 script checks on this node |
| l19-which-learner | `summary.ideas[0]` | No learner is best on every problem: a line wins ties when the truth is a line, curves need flexible learners,... | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.ideas[1]` | Few rows per feature and many noise columns hurt nearest neighbours most, on average over samples; on pure noi... | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.ideas[2]` | Choose on a validation split, break ties towards the simpler model, and report the test score once, beside the... | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.formula.name` | Edge over the base rate | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.formula.tex` | t = \dfrac{\hat h - b}{\sqrt{b(1 - b)/n}} | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.formula.note` | 0.5567 against 0.55 on 300 rows gives $t \approx 0.23$. | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `summary.trap` | Picking the learner with the best test score and reporting that same score: the choice used the test rows. | correct | statement; basis B30; 1 script checks on this node |
| l19-which-learner | `quiz[0].prose` | You re-run the rings row on two more pairs of seeds. The flexible learners score 0.98, 0.98, 0.9733 and 0.9833... | imprecise | Finding 3, same site family: the two pairs are (9, 10) and (11, 12); figures confirmed in Pyodide |
| l19-which-learner | `quiz[0].question` | What do the extra runs show? | correct | statement; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[0].text` | The flexible learners' order changes with the sample; all sit in 0.96 to 0.98 | correct | statement; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[1].text` | The additive model is the best learner for rings, since it won the first pair | correct | statement; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[1].why` | You trusted one seed pair. On the third pair it tied for last at 0.9567. | correct | wrong option, shown false; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[2].text` | The network is unreliable, since it scored 0.9567 | correct | statement; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[2].why` | You singled out one cell. Every flexible learner moved by about 0.02. | correct | wrong option, shown false; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[3].text` | Nothing: the first table already settled the order | correct | statement; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].widget.options[3].why` | You treated one split as the truth. Differences of a row or two flip between samples. | correct | wrong option, shown false; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].feedback.correct` | Within about 0.02, the order is noise. | correct | feedback line; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].feedback.generic` | Compare the spread across seeds with the gaps between learners. | correct | feedback line; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[0].explain.text` | Across three seed pairs each flexible learner moves by about 0.02, more than the gaps between them. Concluding... | correct | worked explanation; basis B26; 8 script checks on this node |
| l19-which-learner | `quiz[1].prose` | Two learners tie on validation at 0.84: logistic regression with one interaction feature, and an RBF SVM. | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].question` | Which do you choose, and why? | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[0].text` | Logistic regression: on a tie the simpler, explainable model wins | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[1].text` | The SVM, because a kernel captures more shapes in general | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[1].why` | You chose capacity you do not need. On a tie, extra flexibility only adds variance. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[2].text` | Whichever has the higher test score | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[2].why` | You broke the tie on the test rows, which makes them a second validation set. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[3].text` | Average their predictions, since two models beat one | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].widget.options[3].why` | You invented an ensemble. That may help, but it is a third model to validate, not a tie-break. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].feedback.correct` | A tie goes to the simpler model. | correct | feedback line; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].feedback.generic` | Ask what the extra flexibility buys at equal validation accuracy. | correct | feedback line; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[1].explain.text` | Equal validation accuracy means the extra flexibility bought nothing on these rows. The simpler model varies l... | correct | worked explanation; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].prose` | A desk clusters 500 shares into groups with k-means and asks you to add it as a sixth column of the table. | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].question` | What goes in its cells? | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[0].text` | Nothing: clustering has no labels, so there is no test accuracy to report | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[1].text` | Its inertia, since lower is better like an error | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[1].why` | You treated inertia as a test error. It always falls with more groups and has no labels behind it. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[2].text` | The share of all shares that sit in the largest group | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[2].why` | You invented a score. Group sizes say nothing about correctness. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[3].text` | Its purity, measured against the shares' true group labels | correct | statement; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].widget.options[3].why` | You assumed true labels exist. In unsupervised learning they do not. | correct | wrong option, shown false; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].feedback.correct` | Unsupervised learning has no test accuracy. | correct | feedback line; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].feedback.generic` | What would a test accuracy compare against? | correct | feedback line; basis B26; 1 script checks on this node |
| l19-which-learner | `quiz[2].explain.text` | A test accuracy compares predictions with labels, and clustering has none. Purity worked earlier only because ... | correct | worked explanation; basis B26; 1 script checks on this node |
| review-4 | `items[0].prose` | A maximal margin classifier has $w = (3, 4)$ and $b = -10$, scaled so that its support vectors give $w \cdot x... | correct | statement; basis B31; 10 script checks on this node |
| review-4 | `items[0].question` | How wide is the empty street, edge to edge? Give one decimal place. | correct | statement; basis B31; 10 script checks on this node |
| review-4 | `items[0].widget.answer` | 0.4 | correct | key, recomputed; basis B31; 10 script checks on this node |
| review-4 | `items[0].widget.wrong[0].value` | 0.2 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[0].widget.wrong[1].value` | 5 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[0].widget.wrong[2].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[0].feedback.correct` | $2 / \lVert w \rVert = 2/5 = 0.4$. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[0].feedback.generic` | The street is two margins, and each margin is $1/\lVert w \rVert$. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[0].feedback.byKey.margin` | You gave one margin, $1/5$. The street spans both sides. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[0].feedback.byKey.norm` | You gave $\lVert w \rVert = 5$ itself. The width is its reciprocal, twice. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[0].feedback.byKey.b` | You used $/b//\lVert w \rVert$, the distance from the origin to the line. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[0].explain.text` | $\lVert w \rVert = \sqrt{9 + 16} = 5$, so each margin is 0.2 and the street is 0.4 wide. The intercept only sa... | correct | worked explanation; basis B31; 10 script checks on this node |
| review-4 | `items[1].prose` | Five points: $(0, 0)$, $(2, 0)$, $(0, 4)$, $(10, 10)$ and $(12, 10)$. Two centres start at $(0, 0)$ and $(10, ... | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[1].question` | What is the inertia of the new groups about the new centres? Give two decimal places. | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[1].widget.answer` | 15.33 | correct | key, recomputed; basis B31; 7 script checks on this node |
| review-4 | `items[1].widget.wrong[0].value` | 24 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[1].widget.wrong[1].value` | 13.33 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[1].feedback.correct` | Centres $(2/3, 4/3)$ and $(11, 10)$; inertia $120/9 + 2 = 15.33$. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[1].feedback.generic` | Assign, move each centre to its group's mean, then add squared distances. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[1].feedback.byKey.before` | You measured about the old centres, $0 + 4 + 16 + 0 + 4$. The update moves them first. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[1].feedback.byKey.onegroup` | You stopped after the first group. The second adds $1 + 1$. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[1].explain.text` | The first three points go to $(0, 0)$ and the last two to $(10, 10)$. The new centres are $(2/3, 4/3)$ and $(1... | correct | worked explanation; basis B31; 7 script checks on this node |
| review-4 | `items[2].prose` | A network has $h_1 = \max(0, 2x_1 - x_2)$, $h_2 = \max(0, x_2 - 1)$ and $z = 3h_1 + 2h_2 - 4$, with $p = 1/(1 ... | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[2].question` | What is $p$ at $(1, 3)$? Give two decimal places. | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[2].widget.answer` | 0.5 | correct | key, recomputed; basis B31; 7 script checks on this node |
| review-4 | `items[2].widget.wrong[0].value` | 0.05 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[2].widget.wrong[1].value` | 0 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[2].feedback.correct` | $h_1 = 0$, $h_2 = 2$, $z = 0$, so $p = 0.5$. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[2].feedback.generic` | Work the hidden units, then $z$, then the logistic function. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[2].feedback.byKey.norelu` | You kept $h_1 = -1$. The ReLU floors it at 0, so $z = 0$, not $-3$. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[2].feedback.byKey.z` | You stopped at $z = 0$. The logistic function of 0 is 0.5. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[2].explain.text` | $2 - 3 = -1$, so $h_1 = 0$; $h_2 = 2$; $z = 0 + 4 - 4 = 0$ and $p = 0.5$. Without the ReLU, $z = -3$ and $p = ... | correct | worked explanation; basis B31; 7 script checks on this node |
| review-4 | `items[3].prose` | A network takes 4 inputs, has one hidden layer of 6 units and an output layer of 3 units. | correct | statement; basis B31; 10 script checks on this node |
| review-4 | `items[3].question` | How many parameters does it have? | correct | statement; basis B31; 10 script checks on this node |
| review-4 | `items[3].widget.answer` | 51 | correct | key, recomputed; basis B31; 10 script checks on this node |
| review-4 | `items[3].widget.wrong[0].value` | 42 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[3].widget.wrong[1].value` | 48 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[3].widget.wrong[2].value` | 13 | correct | slip value, recomputed from the mistake its line names; basis B31; 10 script checks on this node |
| review-4 | `items[3].feedback.correct` | $24 + 6 + 18 + 3 = 51$. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[3].feedback.generic` | Each layer: inputs times outputs weights, plus one bias per output unit. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[3].feedback.byKey.weights` | You counted only weights, $24 + 18$. Add 6 and 3 biases. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[3].feedback.byKey.nooutb` | You missed the 3 output biases. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[3].feedback.byKey.units` | You counted units, not parameters. | correct | feedback line; basis B31; 10 script checks on this node |
| review-4 | `items[3].explain.text` | The hidden layer has $4 \times 6 + 6 = 30$ parameters and the output layer $6 \times 3 + 3 = 21$. That makes 5... | correct | worked explanation; basis B31; 10 script checks on this node |
| review-4 | `items[4].prose` | A linear spline is $f(x) = 1 + 2x + 3(x - 2)^+ - 4(x - 5)^+$. | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[4].question` | What is $f(6)$? | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[4].widget.answer` | 21 | correct | key, recomputed; basis B31; 7 script checks on this node |
| review-4 | `items[4].widget.wrong[0].value` | 25 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[4].widget.wrong[1].value` | 13 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[4].feedback.correct` | $1 + 12 + 12 - 4 = 21$. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[4].feedback.generic` | Switch on every hinge whose knot is below 6. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[4].feedback.byKey.nolast` | You left out the hinge at 5: $(6 - 5)^+ = 1$ takes 4 off. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[4].feedback.byKey.nohinge` | You used the line alone. Both hinges are on at 6. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[4].explain.text` | At $x = 6$ both hinges are on: $(6 - 2)^+ = 4$ and $(6 - 5)^+ = 1$. So $f(6) = 1 + 12 + 12 - 4 = 21$. The slop... | correct | worked explanation; basis B31; 7 script checks on this node |
| review-4 | `items[5].prose` | On a validation split, an RBF machine scores 0.97 at $\gamma = 0.1$ and 0.97 at $\gamma = 1$, and 0.92 at $\ga... | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].question` | Which $\gamma$ do you take, and why? | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[0].text` | 0.1: on a tie the longer reach gives a smoother boundary that varies less | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[1].text` | 1: the middle value is the safest choice between the extremes | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[1].why` | You picked the middle by habit. On a tie the smoother boundary has no cost and less variance. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[2].text` | 10: the largest value fits the training rows most closely | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[2].why` | You chose by training fit. $\gamma = 10$ validated worst, 0.92. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[3].text` | Whichever scores higher on the test rows | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[5].widget.options[3].why` | You broke the tie on the test rows. Then the test score is no longer an honest report. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[5].feedback.correct` | Ties go to the smaller $\gamma$: a smoother boundary. | correct | feedback line; basis B31; 1 script checks on this node |
| review-4 | `items[5].feedback.generic` | Ask which boundary is simpler at equal validation accuracy. | correct | feedback line; basis B31; 1 script checks on this node |
| review-4 | `items[5].explain.text` | Small $\gamma$ means each point reaches far, so the boundary is smooth. At equal validation accuracy the smoot... | correct | worked explanation; basis B31; 1 script checks on this node |
| review-4 | `items[6].prose` | A learner hits 57% on 400 test days. The base rate of up days in the test period is 53%. | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[6].question` | What is the $t$ statistic of its edge over the base rate? Give two decimal places. | correct | statement; basis B31; 7 script checks on this node |
| review-4 | `items[6].widget.answer` | 1.6 | correct | key, recomputed; basis B31; 7 script checks on this node |
| review-4 | `items[6].widget.wrong[0].value` | 2.8 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[6].widget.wrong[1].value` | 64.23 | correct | slip value, recomputed from the mistake its line names; basis B31; 7 script checks on this node |
| review-4 | `items[6].feedback.correct` | $0.04 / 0.02495 \approx 1.60$: below 2. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[6].feedback.generic` | Use $\sqrt{0.53 \times 0.47 / 400}$ as the standard error. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[6].feedback.byKey.coin` | You tested against a coin: $(0.57 - 0.5)/0.025 = 2.8$. The base rate is 0.53. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[6].feedback.byKey.nosqrt` | You divided by the variance, not its square root. | correct | feedback line; basis B31; 7 script checks on this node |
| review-4 | `items[6].explain.text` | The standard error is $\sqrt{0.53 \times 0.47 / 400} = 0.0250$, so $t = 0.04 / 0.0250 \approx 1.60$. Against a... | correct | worked explanation; basis B31; 7 script checks on this node |
| review-4 | `items[7].prose` | Four assets with distances $d(A, B) = 0.1$, $d(C, D) = 0.4$, $d(A, C) = 0.5$, $d(A, D) = 0.9$, $d(B, C) = 0.6$... | correct | statement; basis B31; 11 script checks on this node |
| review-4 | `items[7].question` | Under average linkage, at what height do the two pairs merge? | correct | statement; basis B31; 11 script checks on this node |
| review-4 | `items[7].widget.answer` | 0.675 | correct | key, recomputed; basis B31; 11 script checks on this node |
| review-4 | `items[7].widget.wrong[0].value` | 0.5 | correct | slip value, recomputed from the mistake its line names; basis B31; 11 script checks on this node |
| review-4 | `items[7].widget.wrong[1].value` | 0.9 | correct | slip value, recomputed from the mistake its line names; basis B31; 11 script checks on this node |
| review-4 | `items[7].widget.wrong[2].value` | 0.7 | correct | slip value, recomputed from the mistake its line names; basis B31; 11 script checks on this node |
| review-4 | `items[7].feedback.correct` | $(0.5 + 0.9 + 0.6 + 0.7)/4 = 0.675$. | correct | feedback line; basis B31; 11 script checks on this node |
| review-4 | `items[7].feedback.generic` | Average all four cross distances between the pairs. | correct | feedback line; basis B31; 11 script checks on this node |
| review-4 | `items[7].feedback.byKey.single` | You took the nearest cross distance, single linkage. | correct | feedback line; basis B31; 11 script checks on this node |
| review-4 | `items[7].feedback.byKey.complete` | You took the farthest cross distance, complete linkage. | correct | feedback line; basis B31; 11 script checks on this node |
| review-4 | `items[7].feedback.byKey.mid` | You averaged the nearest and farthest only. Average linkage uses all four cross pairs. | correct | feedback line; basis B31; 11 script checks on this node |
| review-4 | `items[7].explain.text` | The cross distances are 0.5, 0.9, 0.6 and 0.7. Their mean, 0.675, is the average-linkage height; single linkag... | correct | worked explanation; basis B31; 11 script checks on this node |
| review-4 | `items[8].prose` | You have 80 rows and 25 features, most of them probably noise, and a binary label. | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].question` | Which learner do you fit first? | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[0].text` | A scaled, penalised logistic regression: with few rows per feature, start simple | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[1].text` | 15-nearest neighbours, since it makes no assumption about shape | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[1].why` | You valued no assumptions. In 25 mostly noisy dimensions, distances are mostly noise. | correct | wrong option, shown false; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[2].text` | A 64-unit network, since it can find any pattern | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[2].why` | You valued capacity. A 64-unit network has about 1,700 parameters for 80 rows. | correct | wrong option, shown false; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[3].text` | An additive model with 10 knots per feature | correct | statement; basis B31; 3 script checks on this node |
| review-4 | `items[8].widget.options[3].why` | You added 300 spline columns to 80 rows. That is far more columns than rows. | correct | wrong option, shown false; basis B31; 3 script checks on this node |
| review-4 | `items[8].feedback.correct` | Few rows per feature: start with the simplest learner. | correct | feedback line; basis B31; 3 script checks on this node |
| review-4 | `items[8].feedback.generic` | Count rows per feature first. | correct | feedback line; basis B31; 3 script checks on this node |
| review-4 | `items[8].explain.text` | 80 rows for 25 features is about 3 rows per feature, the wide row of the table. The simplest learner varies le... | correct | worked explanation; basis B31; 3 script checks on this node |
| review-4 | `items[9].prose` | A credit model's truth includes a term in leverage times volatility: high leverage is dangerous only when vola... | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].question` | Which model cannot capture that, however many knots you give it? | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[0].text` | An additive model $f_1(\text{leverage}) + f_2(\text{volatility})$ | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[1].text` | An RBF support vector machine on both features | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[1].why` | You doubted the kernel. It compares whole points, so it can bend with both features at once. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[2].text` | A small network with a hidden layer on both features | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[2].why` | You doubted the network. Its hidden units mix both inputs, so it can express a product. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[3].text` | Logistic regression with a product column added | correct | statement; basis B31; 1 script checks on this node |
| review-4 | `items[9].widget.options[3].why` | You missed the added column. With leverage times volatility as a feature, the product is in the model. | correct | wrong option, shown false; basis B31; 1 script checks on this node |
| review-4 | `items[9].feedback.correct` | A sum of one-feature curves cannot express a product. | correct | feedback line; basis B31; 1 script checks on this node |
| review-4 | `items[9].feedback.generic` | Ask which model adds separate effects. | correct | feedback line; basis B31; 1 script checks on this node |
| review-4 | `items[9].explain.text` | In an additive model the effect of leverage is the same at every volatility. A product term needs that effect ... | correct | worked explanation; basis B31; 1 script checks on this node |
| homework-4 | `items[0].title` | A street through six points | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].prose` | Six points: class 0 at $(1, 2)$, $(2, 1)$ and $(0, 0)$; class 1 at $(4, 5)$, $(5, 4)$ and $(6, 6)$.  / point /... | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].question` | The maximal margin classifier is $x_1 + x_2 = 6$. What is its margin? Give two decimal places. | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].widget.answer` | 2.12 | correct | key, recomputed; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].widget.wrong[0].value` | 4.24 | correct | slip value, recomputed from the mistake its line names; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].widget.wrong[1].value` | 3 | correct | slip value, recomputed from the mistake its line names; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].feedback.correct` | $3 / \sqrt{2} \approx 2.12$. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].feedback.generic` | Distance from $(2, 1)$ to $x_1 + x_2 = 6$ is $/2 + 1 - 6/ / \sqrt{2}$. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].feedback.byKey.street` | You gave the whole street. The margin is half of it. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].feedback.byKey.sum` | You left out $\sqrt{2}$, the length of $(1, 1)$. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[0].explain.text` | P1 and P2 have $x_1 + x_2 = 3$ and P4 and P5 have 9, so the centre line is $x_1 + x_2 = 6$. The margin is $3/\... | correct | worked explanation; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].question` | Which points could move a small distance in any direction without changing the classifier? Select all that app... | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[0].text` | P3, at $(0, 0)$ | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[1].text` | P6, at $(6, 6)$ | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[2].text` | P2, at $(2, 1)$ | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[2].why` | P2 sits on an edge. Moving it towards the street narrows the street. | correct | wrong option, shown false; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[3].text` | P4, at $(4, 5)$ | correct | statement; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].widget.options[3].why` | P4 sits on an edge. Moving it towards the street narrows the street. | correct | wrong option, shown false; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].feedback.correct` | Only P3 and P6, the points off the edges. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].feedback.generic` | A point fixes the street only if it touches an edge. | correct | feedback line; basis B32; 8 script checks on this node |
| homework-4 | `items[0].parts[1].explain.text` | P1, P2, P4 and P5 sit on the edges, so moving any of them inwards changes the street. P3 and P6 are well clear... | correct | worked explanation; basis B32; 8 script checks on this node |
| homework-4 | `items[1].title` | One tree, two cuts | correct | statement; basis B32; 4 script checks on this node |
| homework-4 | `items[1].prose` | A dendrogram of six shares, A to F, with merge heights on the vertical axis. | correct | statement; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].question` | How many groups does a cut at height 0.35 give? | correct | statement; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].widget.answer` | 3 | correct | key, recomputed; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].widget.wrong[0].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].widget.wrong[1].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].feedback.correct` | Three: AB, CD and EF. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].feedback.generic` | Count the branches a horizontal line at 0.35 crosses. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].feedback.byKey.two` | You cut above 0.5, where AB and CD have joined. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].feedback.byKey.six` | You counted the shares. Three merges sit below 0.35. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[0].explain.text` | Below 0.35 the merges at 0.1, 0.2 and 0.3 have happened. The cut crosses 3 branches: AB, CD and EF. | correct | worked explanation; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].question` | How many groups does a cut at height 0.65 give? | correct | statement; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].widget.answer` | 2 | correct | key, recomputed; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].widget.wrong[0].value` | 3 | correct | slip value, recomputed from the mistake its line names; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].widget.wrong[1].value` | 1 | correct | slip value, recomputed from the mistake its line names; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].feedback.correct` | Two: ABCD and EF. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].feedback.generic` | AB and CD join at 0.5, below the cut. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].feedback.byKey.three` | You missed the merge of AB and CD at 0.5. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].feedback.byKey.one` | You cut above 0.8, where everything has joined. | correct | feedback line; basis B32; 4 script checks on this node |
| homework-4 | `items[1].parts[1].explain.text` | At 0.65 AB and CD have joined, at 0.5, and EF waits until 0.8. So the cut gives 2 groups. Where to cut is a ch... | correct | worked explanation; basis B32; 4 script checks on this node |
| homework-4 | `items[2].title` | Count, then run, a 2-3-1 network | correct | statement; basis B32; 15 script checks on this node |
| homework-4 | `items[2].prose` | A network has inputs $x_1, x_2$, three ReLU hidden units and one output. Hidden weights by row: $(1, -1)$, $(0... | correct | statement; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].question` | How many parameters does it have? | correct | statement; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].widget.answer` | 13 | correct | key, recomputed; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].widget.wrong[0].value` | 9 | correct | slip value, recomputed from the mistake its line names; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].widget.wrong[1].value` | 12 | correct | slip value, recomputed from the mistake its line names; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].feedback.correct` | $6 + 3 + 3 + 1 = 13$. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].feedback.generic` | Weights and biases of both layers. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].feedback.byKey.weights` | You counted weights only, $6 + 3$. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].feedback.byKey.nob` | You missed the output bias. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[0].explain.text` | The hidden layer has $2 \times 3 + 3 = 9$ parameters and the output $3 + 1 = 4$. That is 13. | correct | worked explanation; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].question` | What is the output $z$, before the logistic function, at $x = (2, 1)$? | correct | statement; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].widget.answer` | 3.5 | correct | key, recomputed; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].widget.wrong[0].value` | 5 | correct | slip value, recomputed from the mistake its line names; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].widget.wrong[1].value` | 3 | correct | slip value, recomputed from the mistake its line names; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].feedback.correct` | $h = (1, 1, 0)$, so $z = 2 + 1 - 0 + 0.5 = 3.5$. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].feedback.generic` | Work out each hidden unit, floored at 0. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].feedback.byKey.norelu` | You kept the third unit at $-0.5$. The ReLU floors it at 0. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].feedback.byKey.nob2` | You dropped the output bias, 0.5. | correct | feedback line; basis B32; 15 script checks on this node |
| homework-4 | `items[2].parts[1].explain.text` | The hidden inputs are $1$, $1$ and $-0.5$, so $h = (1, 1, 0)$. Then $z = 2 + 1 + 0.5 = 3.5$ and $p = \sigma(3.... | correct | worked explanation; basis B32; 15 script checks on this node |
| homework-4 | `items[3].prose` | A cubic regression spline has four interior knots. It is continuous, with continuous first and second derivati... | correct | statement; basis B32; 10 script checks on this node |
| homework-4 | `items[3].question` | How many degrees of freedom, counting the intercept, does it have? | correct | statement; basis B32; 10 script checks on this node |
| homework-4 | `items[3].widget.answer` | 8 | correct | key, recomputed; basis B32; 10 script checks on this node |
| homework-4 | `items[3].widget.wrong[0].value` | 20 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[3].widget.wrong[1].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[3].widget.wrong[2].value` | 7 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[3].feedback.correct` | $K + 4 = 8$. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[3].feedback.generic` | Count four coefficients for the first cubic and one more per knot. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[3].feedback.byKey.pieces` | You counted five free cubics, $5 \times 4$. Three continuity rules at each of four knots remove 12. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[3].feedback.byKey.linear` | You used the linear count, $K + 2$. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[3].feedback.byKey.noint` | You left out the intercept. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[3].explain.text` | Five cubic pieces have 20 coefficients, and three continuity rules at each of the four knots remove 12. That l... | correct | worked explanation; basis B32; 10 script checks on this node |
| homework-4 | `items[4].prose` | An additive model on three features puts each through `SplineTransformer(n_knots=4, degree=3)`, then fits one ... | correct | statement; basis B32; 10 script checks on this node |
| homework-4 | `items[4].question` | How many columns does the regression see? | correct | statement; basis B32; 10 script checks on this node |
| homework-4 | `items[4].widget.answer` | 18 | correct | key, recomputed; basis B32; 10 script checks on this node |
| homework-4 | `items[4].widget.wrong[0].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[4].widget.wrong[1].value` | 216 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[4].widget.wrong[2].value` | 21 | correct | slip value, recomputed from the mistake its line names; basis B32; 10 script checks on this node |
| homework-4 | `items[4].feedback.correct` | $(4 + 3 - 1) \times 3 = 18$. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[4].feedback.generic` | Columns per feature are `n_knots + degree - 1`; then add across features. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[4].feedback.byKey.one` | You counted one feature. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[4].feedback.byKey.prod` | You multiplied the bases, $6^3$. An additive model adds them. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[4].feedback.byKey.knots` | You used `n_knots + degree` per feature. scikit-learn returns one fewer. | correct | feedback line; basis B32; 10 script checks on this node |
| homework-4 | `items[4].explain.text` | Each feature gets $4 + 3 - 1 = 6$ columns, so three features give 18. The fit is one least-squares step on all... | correct | worked explanation; basis B32; 10 script checks on this node |
| homework-4 | `items[5].prose` | A network with one hidden layer and no activation: $h = W_1 x + b_1$, then $z = w_2 \cdot h + b_2$. Show it is... | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].question` | Put the steps in order and leave out the one that does not belong. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[0].text` | Substitute the hidden layer: $z = w_2 \cdot (W_1 x + b_1) + b_2$. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[1].text` | Multiply out: $z = (w_2^\top W_1)\, x + (w_2 \cdot b_1 + b_2)$, since a matrix product distributes over a sum. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[2].text` | Name $v = W_1^\top w_2$ and $c = w_2 \cdot b_1 + b_2$: one vector and one number, whatever the width. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[3].text` | So $z = v \cdot x + c$, a linear model in $x$, and its boundary $z = 0$ is a line. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[4].text` | So it can do no better than one line: 3 of the 4 corners of the either-but-not-both signal. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.lines[5].text` | A second hidden layer without activation would bend the boundary. | correct | statement; basis B32; 2 script checks on this node |
| homework-4 | `items[5].widget.answer` | ["d1", "d2", "d3", "d4", "d5"] | correct | key, recomputed; basis B32; 2 script checks on this node |
| homework-4 | `items[5].feedback.correct` | Without a bend, stacked layers multiply into one linear map. | correct | feedback line; basis B32; 2 script checks on this node |
| homework-4 | `items[5].feedback.generic` | Substitute, expand, name the pieces, conclude. | correct | feedback line; basis B32; 2 script checks on this node |
| homework-4 | `items[5].feedback.byKey.x1` | You expected depth alone to bend the boundary. Each extra linear layer multiplies into the same single $v$ and... | correct | feedback line; basis B32; 2 script checks on this node |
| homework-4 | `items[5].explain.text` | Substituting and expanding gives $z = v \cdot x + c$ with $v = W_1^\top w_2$. Any number of linear layers coll... | correct | worked explanation; basis B32; 2 script checks on this node |
| homework-4 | `items[6].title` | k-means from a blank page | correct | statement; basis B32; 3 script checks on this node |
| homework-4 | `items[6].prose` | Write k-means from scratch in NumPy. `kmeans(X, k, init, max_iter)` starts from the `k` centres in `init`, one... | correct | statement; basis B32; 3 script checks on this node |
| homework-4 | `items[6].question` | Write `kmeans(X, k, init, max_iter)`. | correct | statement; basis B32; 3 script checks on this node |
| homework-4 | `items[6].widget.how` | Check runs 10 hidden tests: the six shares from two starts, a run stopped after one round, a centre that wins ... | correct | statement; basis B32; 3 script checks on this node |
| homework-4 | `items[6].feedback.correct` | Your loop matches scikit-learn from the same starts, keeps an empty centre, and stops on a repeated assignment... | correct | feedback line; basis B32; 3 script checks on this node |
| homework-4 | `items[6].feedback.generic` | Some tests failed. From centres 10 and 12 on the six shares, the loop should end at 12 and 34, inertia 64. Ret... | correct | feedback line; basis B32; 3 script checks on this node |
| homework-4 | `items[6].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B32; 3 script checks on this node |
| homework-4 | `items[6].explain.text` | The loop alternates assign and update until an assignment repeats, so the inertia never rises and the loop end... | correct | worked explanation; basis B32; 3 script checks on this node |
| homework-4 | `items[7].title` | An RBF machine by hand | correct | statement; basis B32; 6 script checks on this node |
| homework-4 | `items[7].prose` | A fitted RBF support vector machine stores its support vectors $s_i$, their dual coefficients $\alpha_i y_i$ a... | correct | statement; basis B32; 6 script checks on this node |
| homework-4 | `items[7].question` | Write `rbf_kernel_predict(X_sv, coef, b, gamma, x)` without calling `decision_function`. | correct | statement; basis B32; 6 script checks on this node |
| homework-4 | `items[7].widget.how` | Check runs 7 hidden tests: two hand cases, then the two fitted machines at three points, compared with `SVC.de... | correct | statement; basis B32; 6 script checks on this node |
| homework-4 | `items[7].feedback.correct` | Your sum reproduces `decision_function`: 2.1275 at the centre of the rings. | correct | feedback line; basis B32; 6 script checks on this node |
| homework-4 | `items[7].feedback.generic` | Some tests failed. One support vector at the origin with coefficient 2, $b = -1$ and $\gamma = 0.5$ gives $-0.... | correct | feedback line; basis B32; 6 script checks on this node |
| homework-4 | `items[7].feedback.byKey.error` | Your code did not load, so no test ran. Look for a missing bracket, quote, colon or indent, or a line outside ... | correct | feedback line; basis B32; 6 script checks on this node |
| homework-4 | `items[7].explain.text` | Each support vector adds a bump of height $\alpha_i y_i$ that fades with squared distance at rate $\gamma$. At... | correct | worked explanation; basis B32; 6 script checks on this node |
| homework-4 | `items[8].title` | Five natural groups, 99% accurate | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].prompt` | A colleague clusters 200 shares on two raw columns: share price in pence and market value in £ millions. The i... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].model` | **(a) The steps.** Market value in £ millions runs into the thousands, while price in pence is a few hundred, ... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[0].points` | 3 | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[0].text` | Explains that raw units let market value dominate the distances and that the features need scaling and economi... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[1].points` | 2 | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[1].text` | States that inertia always falls with $k$, so an elbow is a judgement that can appear or move without real gro... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[2].points` | 3 | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[2].text` | Explains that the 99% is circular because the labels are a function of the same inputs, and notes parameters a... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[3].points` | 2 | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[8].rubric[3].text` | Proposes a redo with scaled meaningful features, several starts, a stability check and an out-of-sample test o... | correct | statement; basis B32; 1 script checks on this node |
| homework-4 | `items[9].prose` | Five learners, listed simplest first, are each fitted to 400 of 600 training rows. Their accuracies on the oth... | correct | statement; basis B32; 13 script checks on this node |
| homework-4 | `items[9].question` | Choose one learner the honest way. What is the $t$-statistic of its test accuracy against the base rate? Give ... | correct | statement; basis B32; 13 script checks on this node |
| homework-4 | `items[9].widget.answer` | 1.21 | correct | key, recomputed; basis B32; 13 script checks on this node |
| homework-4 | `items[9].widget.wrong[0].value` | 2.42 | correct | slip value, recomputed from the mistake its line names; basis B32; 13 script checks on this node |
| homework-4 | `items[9].widget.wrong[1].value` | 1.61 | correct | slip value, recomputed from the mistake its line names; basis B32; 13 script checks on this node |
| homework-4 | `items[9].widget.wrong[2].value` | 3.6 | correct | slip value, recomputed from the mistake its line names; basis B32; 13 script checks on this node |
| homework-4 | `items[9].widget.wrong[3].value` | 2.01 | correct | slip value, recomputed from the mistake its line names; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.correct` | The first learner wins the validation tie, and its test accuracy of 0.59 gives $t \approx 1.21$: no clear edge... | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.generic` | Choose on the validation scores, send the tie to the simpler learner, then compare its test score with 0.56. | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.byKey.besttest` | You chose the third learner by its test score, 0.62. That is choosing on the test rows. | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.byKey.tie` | You gave the tie to the second learner. A tie goes to the simpler one, listed first, with test accuracy 0.59. | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.byKey.coin` | You compared 0.59 with a coin's 0.5. The base rate here is 0.56. | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].feedback.byKey.valscore` | You used the validation score, 0.61. Report the test score, 0.59. | correct | feedback line; basis B32; 13 script checks on this node |
| homework-4 | `items[9].explain.text` | Two learners tie at 0.61 on validation, and the tie goes to the simpler. Its test accuracy is 0.59, so $t = (0... | correct | worked explanation; basis B32; 13 script checks on this node |
| problems-4 | `items[0].prose` | A spam filter is a linear support vector machine on two standardised features. It has $w = (1.5, -2)$ and $b =... | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].question` | What is the margin, the distance from the centre line to either edge? Give a decimal. | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].widget.answer` | 0.4 | correct | key, recomputed; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].widget.wrong[0].value` | 2.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].widget.wrong[1].value` | 0.8 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].widget.wrong[2].value` | 0.16 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].feedback.correct` | $\lVert w \rVert = \sqrt{2.25 + 4} = 2.5$, so the margin is $\tfrac{1}{2.5} = 0.4$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].feedback.generic` | Not quite. On an edge $w \cdot x + b = \pm 1$, so the margin is $\tfrac{1}{\lVert w \rVert}$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].feedback.byKey.gave-norm` | That is $\lVert w \rVert$ itself. The margin is 1 over it. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].feedback.byKey.street-width` | That is the whole street, edge to edge. The margin is half of it. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].feedback.byKey.squared-norm` | You divided by $\lVert w \rVert^2 = 6.25$. Divide by $\lVert w \rVert = 2.5$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[0].explain.text` | The distance from $x$ to the centre line is $\tfrac{/w \cdot x + b/}{\lVert w \rVert}$, and an edge has $/w \c... | correct | worked explanation; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].question` | An email has features $(0.2, 0.3)$. Using $\lVert w \rVert = 2.5$ from part 1, how far is it from the centre l... | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].widget.answer` | 0.08 | correct | key, recomputed; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].widget.wrong[0].value` | 0.2 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].widget.wrong[1].value` | 0.032 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].widget.wrong[2].value` | 0.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].feedback.correct` | $w \cdot x + b = 0.3 - 0.6 + 0.5 = 0.2$, so the distance is $\tfrac{0.2}{2.5} = 0.08$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].feedback.generic` | Not quite. Work out $w \cdot x + b$, then divide by $\lVert w \rVert$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].feedback.byKey.decision-value` | That is the decision value, which counts margins. Divide by $\lVert w \rVert = 2.5$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].feedback.byKey.squared-norm` | You divided by $\lVert w \rVert^2 = 6.25$. Divide by 2.5. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].feedback.byKey.carried` | You took the margin to be 2.5, part 1's slip. The distance is the decision value times the margin 0.4: 0.08. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[1].explain.text` | The decision value is $1.5(0.2) - 2(0.3) + 0.5 = 0.2$. Dividing by $\lVert w \rVert = 2.5$ gives 0.08: a fifth... | correct | worked explanation; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].question` | Using the margin 0.4 from part 1, suppose this email is a training row labelled spam. Where does it sit in the... | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[0].text` | Inside the street on the spam side, so it is a support vector | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[1].text` | Outside the street on the spam side, so it does not move the fit | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[1].why` | Outside means further than the margin, 0.4. The email is 0.08 from the centre line. | correct | wrong option, shown false; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[2].text` | On the non-spam side, misclassified | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[2].why` | Its decision value, 0.2, is positive: the spam side. | correct | wrong option, shown false; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[3].text` | Exactly on the spam edge | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].widget.options[3].why` | On the edge the decision value is 1. Here it is 0.2. | correct | wrong option, shown false; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].feedback.correct` | Right. 0.08 is less than the margin 0.4, so the email is inside the street. It helps hold the street in place. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].feedback.generic` | Not quite. Compare the email's distance, 0.08, with the margin, 0.4. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].feedback.byKey.outside` | Outside means further than the margin, 0.4. The email is 0.08 from the centre line. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].feedback.byKey.wrong-side` | Its decision value, 0.2, is positive: the spam side. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].feedback.byKey.edge` | On the edge the decision value is 1. Here it is 0.2. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[2].explain.text` | A decision value between 0 and 1 is inside the street on the positive side. A training point inside the street... | correct | worked explanation; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].question` | Refitted with a smaller $C$, the filter has $w = (0.9, -1.2)$ and $b = 0.3$: the same centre line. Using the m... | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].widget.answer` | 0.667 | correct | key, recomputed; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].widget.wrong[0].value` | 1.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].widget.wrong[1].value` | 1.333 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].widget.wrong[2].value` | 0.4 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].feedback.correct` | $\lVert w \rVert = \sqrt{0.81 + 1.44} = 1.5$, so the margin is $\tfrac{1}{1.5} \approx 0.667$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].feedback.generic` | Not quite. Find the new $\lVert w \rVert$, then the margin is $\tfrac{1}{\lVert w \rVert}$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].feedback.byKey.gave-norm` | That is $\lVert w \rVert$ itself. The margin is 1 over it. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].feedback.byKey.street-width` | That is the whole street, edge to edge. The margin is half of it. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].feedback.byKey.unchanged` | That is the old margin. The new $\lVert w \rVert$ is 1.5. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[3].explain.text` | $\lVert w \rVert = \sqrt{0.81 + 1.44} = 1.5$, so the margin is $\tfrac{1}{1.5} \approx 0.667$. A smaller $C$ c... | correct | worked explanation; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].question` | The linear filter is right on 0.93 of 500 test emails, and 90% of them are not spam. What is the $t$ statistic... | correct | statement; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].widget.answer` | 2.24 | correct | key, recomputed; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].widget.wrong[0].value` | 2.63 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].widget.wrong[1].value` | 0.1 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].widget.wrong[2].value` | 19.23 | correct | slip value, recomputed from the mistake its line names; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].feedback.correct` | $t = \tfrac{0.93 - 0.9}{\sqrt{0.9 \times 0.1/500}} = \tfrac{0.03}{0.01342} \approx 2.24$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].feedback.generic` | Not quite. Use $t = \tfrac{\hat h - b}{\sqrt{b(1 - b)/n}}$ with $b = 0.9$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].feedback.byKey.own-rate` | You used the filter's own hit rate in the standard error. Under the base rate the spread is $\sqrt{0.9 \times ... | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].feedback.byKey.no-root` | You divided by $\sqrt{0.9 \times 0.1} = 0.3$ and left out $n = 500$. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].feedback.byKey.coin` | You compared with a coin's 0.5. Always labelling 'not spam' already scores 0.9. | correct | feedback line; basis B33; 42 script checks on this node |
| problems-4 | `items[0].parts[4].explain.text` | The edge is 0.03, or 15 emails in 500, and its standard error under the base rate is 0.0134. So $t \approx 2.2... | correct | worked explanation; basis B33; 42 script checks on this node |
| problems-4 | `items[1].prose` | A desk groups six order sizes, as % of daily volume: 2, 4, 6, 18, 22 and 26. It runs k-means with two centres,... | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].question` | Do one round of the loop. Each order joins the centre it sits closest to, and each centre then jumps to the av... | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].widget.answer` | 18 | correct | key, recomputed; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].widget.wrong[0].value` | 13 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].widget.wrong[1].value` | 16 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].widget.wrong[2].value` | 22 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].widget.wrong[3].value` | 0.18 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.correct` | 6 is 3 from centre 1 and 2 from centre 2. So 6, 18, 22 and 26 join centre 2, and $\tfrac{72}{4} = 18$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.generic` | Not quite. Send each order to the nearer centre, then average each group. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.byKey.all-orders` | You averaged all six orders. Centre 2 moves to the mean of its own orders only. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.byKey.kept-centre` | You counted the old centre, 8, as a point. The update averages the orders only. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.byKey.six-misassigned` | You sent 6 to centre 1. It is 3 from 3 and only 2 from 8. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].feedback.byKey.percent-sign` | That is the right centre. Type the number alone, with no % sign. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[0].explain.text` | Orders 2 and 4 go to centre 1, which stays at 3. Orders 6, 18, 22 and 26 go to centre 2, whose mean is 18. | correct | worked explanation; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].question` | Starting from centres 3 and 18, repeat assign and update until nothing moves. Where does the second centre set... | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].widget.answer` | 22 | correct | key, recomputed; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].widget.wrong[0].value` | 18 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].widget.wrong[1].value` | 13 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].widget.wrong[2].value` | 0.22 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].feedback.correct` | 6 is now nearer 3 than 18. The groups become 2, 4, 6 and 18, 22, 26, with centres 4 and 22. Assigning again ch... | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].feedback.generic` | Not quite. Assign each order again with the moved centres before you average. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].feedback.byKey.no-reassign` | You kept 6 in group 2. With centres 3 and 18 it is 3 from the first and 12 from the second. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].feedback.byKey.all-orders` | You averaged all six orders. Each centre moves to the mean of its own group. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].feedback.byKey.percent-sign` | That is the right centre. Type the number alone, with no % sign. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[1].explain.text` | The second round moves 6 to the first group, so the centres become 4 and 22. A third assignment keeps every or... | correct | worked explanation; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].question` | Using the settled centres 4 and 22 from part 2, what is the inertia of the two groups? Give a whole number. | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].widget.answer` | 40 | correct | key, recomputed; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].widget.wrong[0].value` | 12 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].widget.wrong[1].value` | 6.67 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].widget.wrong[2].value` | 91 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].widget.wrong[3].value` | 226 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.correct` | $(4 + 0 + 4) + (16 + 0 + 16) = 40$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.generic` | Not quite. Add each order's squared distance to its own centre. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.byKey.unsquared` | 12 is the sum of the distances themselves. Square each one first: $4 + 0 + 4 + 16 + 0 + 16$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.byKey.averaged` | 6.67 is $40/6$. Inertia adds the squares and does not average them. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.byKey.carried` | You used centres 3 and 18, before the loop settled. At 4 and 22 the inertia is 40. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].feedback.byKey.not-settled` | You left 6 in the second group, with centres 3 and 18. After the loop settles the groups are 2, 4, 6 and 18, 2... | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[2].explain.text` | The first group sits 2, 0 and 2 from 4, the second 4, 0 and 4 from 22. Squared and added that is 40. | correct | worked explanation; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].question` | The desk puts one knot halfway between the settled centres 4 and 22 and fits $f(x) = 1 + 2.5x - 1.8(x - c)^+$ ... | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].widget.answer` | 38.4 | correct | key, recomputed; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].widget.wrong[0].value` | 51 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].widget.wrong[1].value` | 63.6 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].widget.wrong[2].value` | 22.2 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].widget.wrong[3].value` | 33.9 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.correct` | The knot is at 13, so $f(20) = 1 + 50 - 1.8 \times 7 = 38.4$ bp. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.generic` | Not quite. Find the knot, then add the hinge term $-1.8(20 - c)^+$ to the line. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.byKey.no-hinge` | You left out the hinge. Past the knot at 13, $(20 - 13)^+ = 7$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.byKey.sign` | You added the hinge term. Its coefficient is $-1.8$, so it bends the line down. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.byKey.knot-at-centre` | You put the knot at the first centre, 4. Halfway between 4 and 22 is 13. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].feedback.byKey.carried` | You put the knot halfway between 3 and 18, at 10.5. The settled centres give 13. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[3].explain.text` | The knot is $\tfrac{4 + 22}{2} = 13$. The line gives $1 + 2.5 \times 20 = 51$, and the hinge takes off $1.8 \t... | correct | worked explanation; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].question` | Splitting an order into two halves, each traded once the first's impact has faded, costs $f(s/2)$ bp instead o... | correct | statement; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].widget.answer` | 12.4 | correct | key, recomputed; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].widget.wrong[0].value` | -13.6 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].widget.wrong[1].value` | 7 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].widget.wrong[2].value` | 25 | correct | slip value, recomputed from the mistake its line names; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].feedback.correct` | $f(10) = 1 + 25 = 26$, since 10 is left of the knot, so the saving is $38.4 - 26 = 12.4$ bp. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].feedback.generic` | Not quite. Work out $f(10)$, then subtract it from $f(20)$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].feedback.byKey.summed-halves` | You added the two halves' costs in bp. Each half costs 26 bp of its own size, so the order costs 26 bp in all. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].feedback.byKey.negative-hinge` | You used $(10 - 13) = -3$ in the hinge. Left of the knot $(x - 13)^+ = 0$. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].feedback.byKey.carried` | You used $f(20) = 51$, the line without its hinge. With 38.4 the saving is 12.4 bp. | correct | feedback line; basis B33; 56 script checks on this node |
| problems-4 | `items[1].parts[4].explain.text` | At 10% the hinge is off, so $f(10) = 26$ bp. The bend makes large orders cheaper per unit than the line says, ... | correct | worked explanation; basis B33; 56 script checks on this node |
| problems-4 | `items[2].prose` | A network with one hidden ReLU unit predicts a delivery time $\hat y$, in hours, from a distance $x$ in tens o... | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].question` | What is the prediction $\hat y$ for this row? | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].widget.answer` | 7 | correct | key, recomputed; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].widget.wrong[0].value` | 9 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].widget.wrong[1].value` | 6 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].feedback.correct` | $h = \max(0, 4 - 1) = 3$, so $\hat y = 2 \times 3 + 1 = 7$ hours. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].feedback.generic` | Not quite. Work out the hidden unit first, then the output. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].feedback.byKey.no-hidden-bias` | You left out $b_1 = -1$, so $h$ came out as 4. It is $\max(0, 4 - 1) = 3$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].feedback.byKey.no-output-bias` | You left out the output's bias, $d = 1$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[0].explain.text` | The unit's input is $0.5 \times 8 - 1 = 3$, which is positive, so $h = 3$ and $\hat y = 2 \times 3 + 1 = 7$ ho... | correct | worked explanation; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].question` | Using $\hat y = 7$ from part 1, what is the loss $L$? Give a decimal. | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].widget.answer` | 4.5 | correct | key, recomputed; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].widget.wrong[0].value` | 9 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].widget.wrong[1].value` | -1.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].widget.wrong[2].value` | 0.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].feedback.correct` | $L = \tfrac12(7 - 10)^2 = \tfrac12 \times 9 = 4.5$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].feedback.generic` | Not quite. Square the error, then halve it. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].feedback.byKey.no-half` | You squared the error but left out the $\tfrac12$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].feedback.byKey.unsquared` | You halved the error without squaring it. A loss is never negative. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].feedback.byKey.carried` | You used $\hat y = 9$, part 1's slip. With $\hat y = 7$ the loss is 4.5. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[1].explain.text` | The error is $7 - 10 = -3$ hours, so $L = \tfrac12 \times 9 = 4.5$. | correct | worked explanation; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].question` | Using the error $\hat y - y = -3$, what is $\partial L/\partial w_1$? | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].widget.answer` | -48 | correct | key, recomputed; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].widget.wrong[0].value` | -9 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].widget.wrong[1].value` | -6 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].widget.wrong[2].value` | 48 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].widget.wrong[3].value` | -16 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.correct` | The unit is on, so $\partial L/\partial w_1 = (\hat y - y) \cdot v \cdot x = -3 \times 2 \times 8 = -48$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.generic` | Not quite. Chain three local slopes: the error, $v$, and $x$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.byKey.slope-for-v` | That is $\partial L/\partial v = (\hat y - y)h$. For $w_1$ the chain runs through $v$ and $x$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.byKey.dropped-x` | You stopped at $(\hat y - y)v$, which is the slope for $b_1$. The weight $w_1$ multiplies $x = 8$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.byKey.sign` | You lost the sign of the error. The prediction is too low, so $L$ falls as $w_1$ rises. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].feedback.byKey.carried` | You used the error $9 - 10 = -1$ from part 1's slip. With $-3$ the slope is $-48$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[2].explain.text` | The loss changes with $\hat y$ at rate $-3$, $\hat y$ with $h$ at rate $v = 2$, and $h$ with $w_1$ at rate $x ... | correct | worked explanation; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].question` | Take one gradient step of size $\eta = 0.002$ on $w_1$ alone, using the slope $-48$ from part 3. What is the n... | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].widget.answer` | 0.596 | correct | key, recomputed; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].widget.wrong[0].value` | 0.404 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].widget.wrong[1].value` | 48.5 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].widget.wrong[2].value` | 0.518 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].feedback.correct` | $w_1 \to 0.5 - 0.002 \times (-48) = 0.5 + 0.096 = 0.596$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].feedback.generic` | Not quite. Subtract $\eta$ times the slope from $w_1$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].feedback.byKey.uphill` | You moved with the slope. A step moves against it: $0.5 - 0.002 \times (-48)$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].feedback.byKey.no-rate` | You subtracted the whole slope. The step is $\eta = 0.002$ times it. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].feedback.byKey.carried` | You used the slope $-9$, which belongs to $v$. The slope for $w_1$ is $-48$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[3].explain.text` | The slope is negative, so a small rise in $w_1$ lowers the loss. The step of 0.002 moves $w_1$ from 0.5 to 0.5... | correct | worked explanation; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].question` | The unit switches on where $w_1 x + b_1 = 0$, so it is a hinge with a knot there. With $b_1 = -1$ and $w_1 = 0... | correct | statement; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].widget.answer` | 1.678 | correct | key, recomputed; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].widget.wrong[0].value` | 2 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].widget.wrong[1].value` | -1.678 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].widget.wrong[2].value` | 1.931 | correct | slip value, recomputed from the mistake its line names; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].feedback.correct` | $x = \tfrac{-b_1}{w_1} = \tfrac{1}{0.596} \approx 1.678$, so the bend moves in from 2 to about 1.68. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].feedback.generic` | Not quite. Solve $0.596x - 1 = 0$ for $x$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].feedback.byKey.old-knot` | That is the knot before the step, $\tfrac{1}{0.5}$. With $w_1 = 0.596$ it moves. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].feedback.byKey.sign` | You solved $0.596x + 1 = 0$. The bias is $-1$, so the knot is at $+\tfrac{1}{0.596}$. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].feedback.byKey.carried` | You used $w_1 = 0.518$, from the slope for $v$. With 0.596 the knot is at 1.678. | correct | feedback line; basis B33; 52 script checks on this node |
| problems-4 | `items[2].parts[4].explain.text` | A ReLU unit is a hinge: for $w_1 > 0$, $\max(0, w_1 x + b_1) = w_1\,(x - c)^+$ with $c = -\tfrac{b_1}{w_1}$. H... | correct | worked explanation; basis B33; 52 script checks on this node |
| problems-4 | `items[3].prose` | A subscription firm predicts whether a customer renews from 6 standardised features. It has 400 training rows,... | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].question` | How many parameters, weights and biases together, has a 6–16–1 network? | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].widget.answer` | 129 | correct | key, recomputed; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].widget.wrong[0].value` | 112 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].widget.wrong[1].value` | 23 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].feedback.correct` | $(6 \times 16 + 16) + (16 \times 1 + 1) = 112 + 17 = 129$. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].feedback.generic` | Not quite. A layer from $a$ units to $b$ units has $ab + b$ parameters. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].feedback.byKey.no-biases` | You counted the weights only. The 16 hidden units and the output each add a bias: 17 more. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].feedback.byKey.units` | You counted the units. Each arrow carries a weight: $6 \times 16$ of them into the hidden layer. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[0].explain.text` | The hidden layer has $6 \times 16 = 96$ weights and 16 biases, and the output 16 weights and 1 bias: 129 in al... | correct | worked explanation; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].question` | The network is fitted on 300 rows, with the other 100 kept for validation. It scores 0.96 on its 300 rows and ... | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[0].text` | Logistic regression: it has the best validation score, 0.78, and loses only 0.02 from its fitting rows | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[1].text` | The network, since 0.96 shows it found the most structure | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[1].why` | You ranked by the rows it was fitted on. With 129 parameters for 300 rows it has fitted their noise, and on va... | correct | wrong option, shown false; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[2].text` | The support vector machine, since both its scores sit between the other two | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[2].why` | Sitting in the middle wins nothing. Its 0.77 on validation is below logistic regression's 0.78. | correct | wrong option, shown false; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[3].text` | The network refitted on all 400 rows, since more rows per parameter will cure it | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].widget.options[3].why` | Nothing measured says the refit would reach 0.78. With 400 rows it still has only about 3 rows per parameter. | correct | wrong option, shown false; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].feedback.correct` | Right. Logistic regression's 7 parameters give 0.78 on validation; the network's 129 give 0.75. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].feedback.generic` | Not quite. Rank the learners by their validation scores, not by the rows they were fitted on. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].feedback.byKey.network` | You ranked by the rows it was fitted on. With 129 parameters for 300 rows it has fitted their noise, and on va... | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].feedback.byKey.svm` | Sitting in the middle wins nothing. Its 0.77 on validation is below logistic regression's 0.78. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].feedback.byKey.refit` | Nothing measured says the refit would reach 0.78. With 400 rows it still has only about 3 rows per parameter. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[1].explain.text` | The network has 129 parameters for 300 rows, about 2.3 rows each. It falls 0.21 from its fitting rows to valid... | correct | worked explanation; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].question` | Logistic regression scores 0.74 on the 500 test rows. What is the $t$ statistic of its hit rate against the ba... | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].widget.answer` | 1.95 | correct | key, recomputed; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].widget.wrong[0].value` | 2.04 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].widget.wrong[1].value` | 0.0873 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].widget.wrong[2].value` | 10.73 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].feedback.correct` | $t = \tfrac{0.74 - 0.7}{\sqrt{0.7 \times 0.3/500}} = \tfrac{0.04}{0.0205} \approx 1.95$. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].feedback.generic` | Not quite. Use $t = \tfrac{\hat h - b}{\sqrt{b(1 - b)/n}}$ with $b = 0.7$ and $n = 500$. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].feedback.byKey.own-rate` | You used the learner's own rate, 0.74, in the standard error. Under the base rate it is $\sqrt{0.7 \times 0.3/... | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].feedback.byKey.no-root` | You divided by $\sqrt{0.21}$ and left out $n = 500$. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].feedback.byKey.coin` | You compared with a coin's 0.5. Predicting 'renews' for everyone already scores 0.7. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[2].explain.text` | The edge is 0.04, or 20 customers in 500, and its standard error under the base rate is 0.0205. A $t$ of 1.95 ... | correct | worked explanation; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].question` | With the same edge of 0.04 over 0.7, how many test rows make $t$ at least 3? | correct | statement; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].widget.answer` | 1182 | correct | key, recomputed; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].widget.wrong[0].value` | 1181 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].widget.wrong[1].value` | 34.37 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].widget.wrong[2].value` | 1083 | correct | slip value, recomputed from the mistake its line names; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].feedback.correct` | $\tfrac{0.04}{\sqrt{0.21/n}} \ge 3$ needs $n \ge \tfrac{9 \times 0.21}{0.0016} = 1181.25$. Round up: $n = 1182... | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].feedback.generic` | Not quite. Solve $\tfrac{0.04\sqrt n}{\sqrt{0.21}} = 3$ for $n$, then round up. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].feedback.byKey.rounded-down` | 1,181 rows give $t$ just under 3. Round up to 1,182. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].feedback.byKey.no-square` | You solved for $\sqrt n$ and stopped. Square it: $34.37^2 \approx 1181.3$, so 1,182 rows. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].feedback.byKey.carried` | You used the learner's own rate in the standard error, part 3's slip. With $0.7 \times 0.3$ you need 1,182. | correct | feedback line; basis B33; 29 script checks on this node |
| problems-4 | `items[3].parts[3].explain.text` | $t$ grows with $\sqrt n$, so raising $t$ from 1.95 to 3 needs about $(3/1.95)^2 = 2.4$ times the rows. Exactly... | correct | worked explanation; basis B33; 29 script checks on this node |
| fluency-l15-widest-street | `families[0].prompt` | A fitted linear SVM has $w = ({w1}, {w2})$ and $b = {b}$, with edges at $w \cdot x + b = \pm 1$. What is its m... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].widget.accept` | ${key:dp4}$, within 0.00005 | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].wrong[0].value` | {norm} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].wrong[0].line` | You gave $\lVert w \rVert$. On an edge $w \cdot x + b = \pm 1$, so the margin is $\tfrac{{1}}{{\lVert w \rVert... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].wrong[1].value` | {width} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].wrong[1].line` | You gave the whole street, edge to edge. The margin is half of it, $\tfrac{{1}}{{\lVert w \rVert}}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].solution[0]` | $\lVert w \rVert = \sqrt{{{w1:()}^2 + {w2:()}^2}} = \sqrt{{{nsq}}}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[0].solution[1]` | The margin is $\tfrac{{1}}{{\lVert w \rVert}} \approx {key:dp4}$; the intercept $b$ moves the street but not i... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].prompt` | A linear SVM has $w = ({w1}, {w2})$ and $b = {b}$. What is the decision value $w \cdot x + b$ of the point $x ... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].wrong[0].value` | {nob} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].wrong[0].line` | You stopped at $w \cdot x$. Add the intercept $b = {b}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].wrong[1].value` | {one} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].wrong[1].line` | You used only the first feature. The second adds ${w2} \times {x2:()} = {t2}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].solution[0]` | $w \cdot x = {w1} \times {x1:()} {w2:+} \times {x2:()} = {t1} {t2:+}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[1].solution[1]` | Adding $b$ gives ${nob} {b:+} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].prompt` | A linear SVM has $w = ({w1}, {w2})$ and $b = {b}$. How far is the point $({x1}, {x2})$ from its centre line? G... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].widget.accept` | ${key:dp2}$, within 0.005 | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].wrong[0].value` | {af} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].wrong[0].line` | You gave $/w \cdot x + b/$, which counts margins, not distance. Divide by $\lVert w \rVert$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].wrong[1].value` | {squared} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].wrong[1].line` | You divided by $\lVert w \rVert^2 = {nsq}$. Divide by $\lVert w \rVert = \sqrt{{{nsq}}}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].solution[0]` | The decision value is ${f}$ and $\lVert w \rVert = \sqrt{{{nsq}}}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l15-widest-street | `families[2].solution[1]` | The distance is $\tfrac{{/w \cdot x + b/}}{{\lVert w \rVert}} = \tfrac{{{af}}}{{\sqrt{{{nsq}}}}} \approx {key:... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].prompt` | Five shares have {feat} {v1}, {v2}, {v3}, {v4} and {v5}{unit}. Two centres sit at {c1} and {c2}. After one ste... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].widget.accept` | ${key:dp2}$, within 0.005 | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[0].value` | {all} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[0].line` | You averaged all five shares. The second centre moves to the mean of the {n2} shares nearer to it than to {c1}... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[1].value` | {withc} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[1].line` | You counted the old centre, {c2}, as one of the points. The update averages the shares only. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[2].value` | {((k1*v1 + k2*(v1 + g2) + k3*(v1 + g2 + g3) + k4*(v1 + g2 + g3 + g4) + k5*(v1 + g2 + g3 + g4 + g5))/(k1 + k2 +... | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].wrong[2].line` | Type the number alone, with no % sign after it. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].solution[0]` | The shares nearer {c2} than {c1} are the {n2} largest, with total {s2}. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[0].solution[1]` | The second centre moves to their mean, ${s2} \div {n2} \approx {key:dp2}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].prompt` | One group holds four shares with {feat} {x1}, {x2}, {x3} and {x4}. What is its sum of squares about its own ce... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].wrong[0].value` | {unsq} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].wrong[0].line` | You added the distances without squaring them. Inertia sums squared distances. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].wrong[1].value` | {avg} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].wrong[1].line` | You divided by 4. Inertia is the sum of the squared distances, not their mean. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].solution[0]` | The centre is the mean, {m}, so the gaps are ${e1}$, ${e2}$, ${e3}$ and ${e4}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[1].solution[1]` | Their squares sum to ${key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].prompt` | Shares {p1} and {p2} have merged into one group. Share {p3} is at distance {a} from {p1} and {b2} from {p2}. U... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].widget.accept` | ${key:dp3}$, within 0.0005 | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[0].value` | {lo} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[0].line` | You took the nearest member, the rule of single linkage. {cname} linkage uses the {rule}. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[1].value` | {hi} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[1].line` | You took the farthest member, the rule of complete linkage. {cname} linkage uses the {rule}. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[2].value` | {mid} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].wrong[2].line` | You averaged the two distances, the rule of average linkage. {cname} linkage uses the {rule}. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].solution[0]` | Under {name} linkage the group's distance is the {rule} of {a} and {b2}. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l16-groups-nobody-labelled | `families[2].solution[1]` | That is ${key:dp3}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].prompt` | A network has $h_1 = \max(0,\, {a1:c}x_1 {a2:+c}x_2 {c1:+})$, $h_2 = \max(0,\, {b1:c}x_1 {b2:+c}x_2 {c2:+})$ a... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].wrong[0].value` | {norelu} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].wrong[0].line` | You kept a negative input to a hidden unit. The ReLU turns it into 0. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].wrong[1].value` | {nod} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].wrong[1].line` | You left out the output's bias, ${d}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].solution[0]` | The hidden inputs are ${u1}$ and ${u2}$, so $h_1 = {h1}$ and $h_2 = {h2}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[0].solution[1]` | $z = {v1} \times {h1} {v2:+} \times {h2} {d:+} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].prompt` | How many parameters, weights and biases together, has a {a}–{b}–{c} network with one hidden layer? | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].wrong[0].value` | {nobias} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].wrong[0].line` | You counted the weights only. Every unit after the inputs also has a bias: {b + c} more. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].wrong[1].value` | {units} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].wrong[1].line` | You counted the units. Each arrow carries a weight, so a layer from $a$ to $b$ units has $ab + b$ parameters. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].solution[0]` | A layer from $a$ units to $b$ units has $ab + b$ parameters: ${a} \times {b} + {b} = {l1}$ and ${b} \times {c}... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[1].solution[1]` | In all ${l1} + {l2} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[2].prompt` | For $\hat y = w_2\max(0, w_1 x)$ and $L = \tfrac12(\hat y - y)^2$, take $x = {x}$, $y = {y}$, $w_1 = {w1}$ and... | correct | statement; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].widget.answer` | {key} | correct | key, recomputed; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].wrong[0].value` | {g2} | correct | slip value, recomputed from the mistake its line names; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].wrong[0].line` | That is $\partial L/\partial w_2 = (\hat y - y)h$. For $w_1$ the chain passes through $w_2$ and $x$: $(\hat y ... | correct | statement; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].wrong[1].value` | {nochain} | correct | slip value, recomputed from the mistake its line names; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].wrong[1].line` | You dropped the factor $w_2 = {w2}$ that links the hidden unit to the output. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].solution[0]` | $h = {w1} \times {x} = {h}$, so $\hat y = {yh}$ and $\hat y - y = {err}$. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[2].solution[1]` | The unit is on, so $\partial L/\partial w_1 = (\hat y - y)\,w_2\,x = {err} \times {w2:()} \times {x} = {key}$. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l17-a-small-network | `families[3].prompt` | A weight ${name} = {w}$ has slope $\partial L/\partial {name} = {g}$. What is ${name}$ after one gradient step... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].wrong[0].value` | {uphill} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].wrong[0].line` | You moved with the slope. A gradient step moves against it: subtract $\eta$ times the slope. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].wrong[1].value` | {norate} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].wrong[1].line` | You subtracted the whole slope. The step is $\eta = {eta}$ times the slope. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].solution[0]` | The step moves ${name}$ by $-\eta \times {g:()} = {-move}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l17-a-small-network | `families[3].solution[1]` | ${w} {-move:+} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].prompt` | A linear spline is $f(x) = {a} {b:+c}x {d:+c}(x - {c})^+$. What is $f({x0})$? | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[0].value` | {nohinge} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[0].line` | You left out the hinge. Past the knot at {c}, $(x - {c})^+ = {hinge}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[1].value` | {always} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[1].line` | You used $x - {c}$ itself. Left of the knot the hinge $(x - {c})^+$ is 0. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[2].value` | {noa} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].wrong[2].line` | You left out the constant term, ${a}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].solution[0]` | At $x = {x0}$ the line gives ${line}$ and $(x - {c})^+ = {hinge}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[0].solution[1]` | $f({x0}) = {line} {d:+} \times {hinge} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[1].prompt` | A linear spline has slope {b} left of its first knot, knots at {k1} and {k2}, and hinge coefficients ${d1}$ an... | correct | statement; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].widget.answer` | {key} | correct | key, recomputed; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].wrong[0].value` | {coef} | correct | slip value, recomputed from the mistake its line names; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].wrong[0].line` | You gave the hinge's coefficient alone. It is added to the slope already in force. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].wrong[1].value` | {noearlier} | correct | slip value, recomputed from the mistake its line names; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].wrong[1].line` | You skipped a hinge. Every knot to the left has switched its hinge on, so add each coefficient once you pass i... | correct | statement; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].solution[0]` | Each hinge adds its coefficient to the slope once $x$ passes its knot, starting from {b}. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[1].solution[1]` | So the slope {where} is ${key}$. | correct | statement; basis B34; 1 script checks on this node |
| fluency-l18-bending-the-line | `families[2].prompt` | A {deg} spline in {feat} has {k} {kn}. How many coefficients does it have, {cnt}? | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].widget.answer` | {key} | correct | key, recomputed; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].wrong[0].value` | {noconst} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].wrong[0].line` | You left out the constant. The first piece has {base} coefficients, the constant among them, and each knot add... | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].wrong[1].value` | {k} | correct | slip value, recomputed from the mistake its line names; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].wrong[1].line` | You counted only the knots' terms. The first piece's {base} coefficients come before them. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].solution[0]` | A {deg} piece has {base} coefficients, and each of the {k} knots adds one term. | correct | statement; basis B34; 2 script checks on this node |
| fluency-l18-bending-the-line | `families[2].solution[1]` | ${base} + {k} = {key}$. | correct | statement; basis B34; 2 script checks on this node |
| l15-widest-street | `screens[8].widget mutant` | authored mutant: ignores n_val | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; first fails test 6, whose byKey line names this mistake |
| l15-widest-street | `screens[8].widget mutant` | ties to the larger gamma (>=) | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; fails a hidden test and gets the generic line |
| l16-groups-nobody-labelled | `screens[4].widget mutant` | summed absolute gaps in the assign step | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; first fails test 10, whose byKey line names this mistake |
| l16-groups-nobody-labelled | `screens[4].widget mutant` | squares of the first column only | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; first fails test 10, whose byKey line names this mistake |
| l16-groups-nobody-labelled | `screens[4].widget mutant` | authored mutant: inertia scores the nearest centre | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; first fails test 11, whose byKey line names this mistake |
| l17-a-small-network | `screens[7].widget mutant` | authored mutant: tests the sign of w1 | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7 and natively; first fails test 6, whose byKey line names this mistake |
| l17-a-small-network | `screens[8].widget mutant` | random_state fixed at 0 (the seed argument unused) | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7; first fails test 6, whose byKey line names this mistake |
| l17-a-small-network | `screens[8].widget mutant` | alpha left at its default | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7; first fails test 7, whose byKey line names this mistake |
| l19-which-learner | `screens[7].widget mutant` | one model per learner, reused across problems | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7; first fails test 6, whose byKey line names this mistake |
| l19-which-learner | `screens[7].widget mutant` | two builds per cell | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7; first fails test 6, whose byKey line names this mistake |
| l19-which-learner | `screens[8].widget mutant` | validation scored after fitting on all rows | correct | code behaviour: replayed in the page grader under Pyodide 0.27.7; first fails test 6, whose byKey line names this mistake |
