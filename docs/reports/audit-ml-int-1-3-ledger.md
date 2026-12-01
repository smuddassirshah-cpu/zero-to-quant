# Claim ledger: ml-int levels 1 to 3 (blind concept audit, session AO)

Files: `app/content/courses/ml-int/` l1 to l12, review-1 to 3, homework-1 to 3, problems-1 to 3; drills `app/content/drills/mi-*.json` (six); data `app/content/data/ai/ml-int-case-daily-mse.csv`. Script: `docs/reports/ml-int-concepts.py` (`sim:` rows name its check). Stage 3 course, so the full ledger: hints and feedback lines are covered with the screen they belong to where they repeat its claim.

Sources: GBC = Goodfellow, Bengio and Courville, *Deep Learning*; Bishop = Bishop and Bishop, *Deep Learning* (2024); PRML = Bishop, *Pattern Recognition and Machine Learning*; Murphy = *Probabilistic Machine Learning: An Introduction*; ESL = Hastie, Tibshirani and Friedman, *Elements of Statistical Learning* 2e; K&B = Kingma and Ba (2015), "Adam"; L&H = Loshchilov and Hutter (2019), "Decoupled weight decay regularization"; He = He et al. (2015), "Delving deep into rectifiers"; Vaswani = Vaswani et al. (2017); A&V = Arthur and Vassilvitskii (2007), "k-means++"; Higham = *Accuracy and Stability of Numerical Algorithms*; IEEE 754; NW = Newey and West (1987); D&M = Diebold and Mariano (1995); LdP = López de Prado, *Advances in Financial Machine Learning* ch. 7. Papers were not reachable from the sandbox; a row that rests on a paper's exact figure is `unverified`.

Verdict counts: 298 rows; correct 275, wrong 3, imprecise 12, misleading 4, unverified 4.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | screens[0].prose | Interview pace is five minutes for the derivation | correct | course convention (pace field 300), not a factual claim |
| l1 | screens[0] rows, hints, explain | Forward pass: h = (-1, 2.5), a = (0, 2.5), yhat = -2.5, L = 6.125 | correct | derivation; sim: l1 s4 |
| l1 | screens[0].widget wrong, feedback.byKey | Slips: a1 = -1 (no ReLU), yhat = -4.5, L = 12.25 (no half) | correct | derivation: 2(-1) - 2.5 = -4.5; 3.5^2 = 12.25 |
| l1 | screens[1].prose | Each node multiplies the arriving gradient by its local derivative; the order never changes | correct | GBC 6.5.2 (chain rule on a graph, reverse topological order) |
| l1 | screens[1].widget lines, same, explain | Order loss, output, {last weights, activations}, gate, first weights; the middle two may swap | correct | GBC alg. 6.4; both need only dL/dyhat |
| l1 | screens[1] canvas frames | dL/dyhat = -3.5; dL/dw2 = (0, -8.75); dL/da = (-7, 3.5); delta = (0, 3.5); dL/dW1 = [[0,0],[3.5,7]] | correct | sim: l1 s3, l1 s4 |
| l1 | screens[2] | dL/dyhat = yhat - y = -3.5; the half cancels the 2; negative means raising yhat lowers the loss | correct | derivation |
| l1 | screens[2].feedback.byKey | Slips 3.5 (y - yhat) and -7 (no half) | correct | derivation |
| l1 | screens[3] | Each last weight's local derivative is the activation it multiplies; dL/dw2 = -3.5 (0, 2.5) | correct | GBC 6.5.4; sim: l1 s3 |
| l1 | screens[3].feedback.byKey | (3.5, -8.75) uses h; (-7, 3.5) is dL/da | correct | derivation |
| l1 | screens[4] | Gate multiplies by 1 where h > 0 and 0 where h < 0; row i of dL/dW1 is delta_i times x | correct | GBC 6.5.4; sim: l1 s4 |
| l1 | screens[4].feedback.byKey | No gate gives [[-7,-14],[3.5,7]]; inputs on rows gives the transpose | correct | derivation |
| l1 | screens[5].prose, options[0], hints | At h = 0 the ReLU has slopes 0 and 1; any slope in [0, 1] is a subgradient | correct | Rockafellar, *Convex Analysis* s23; sim: l1 s5 |
| l1 | screens[5].hints[2] | Most libraries use 0 at the corner | correct | PyTorch and TensorFlow ReLU gradients are 0 at 0 (library documentation; GBC 6.3) |
| l1 | screens[5].options[1..3].why, byKey | Undefined gradient does not stop training; 0.5 is valid but not the only or usual choice; "it is 1" has a wrong reason (value, not slope) | correct | 1 is itself a subgradient, as the why says; the option fails on its reason and on "it is" |
| l1 | screens[5].explain | Inputs of exactly 0 are rare in float arithmetic, so the choice almost never matters | correct | GBC 6.3 (hidden units not differentiable at a point) |
| l1 | screens[6] lines | delta2 = yhat - y; dL/da = W2^T delta2; delta1 = (W2^T delta2) . 1[h > 0]; dL/dW1 = delta1 x^T | correct | Bishop 8.1 (backpropagation formula); sim: l1 s4 |
| l1 | screens[6].lines[4].why, byKey.dx | x delta1^T puts inputs on rows; the gradient has the shape of W1 | correct | derivation |
| l1 | screens[7] | Log loss on a logit: dL/dyhat = sigma(yhat) - y = -0.9241; wrongs -3.5, 0.0759, 0.9241 | correct | PRML 4.3.2; sim: l1 s7 |
| l1 | screens[7].explain | Only dL/dyhat changes; dL/dW1 rows 0 and (0.9241, 1.8483) | correct | sim: l1 s7 |
| l1 | screens[8] solution, tests, how | two_layer_grads matches central differences to 1e-6; six tests as described | correct | grade-all --code (see audit); sim: l1 s4 |
| l1 | screens[8].mutants, feedback.byKey | Dropped half doubles loss and gradients; h for a; no gate; outer(x, delta) | correct | grade-all --code |
| l1 | screens[8].explain | Central differences agree everywhere away from a ReLU corner | correct | sim: l8 s4 (disagreement only at the kink) |
| l1 | screens[9] | tanh gate is 1 - a^2 from the stored activation; 1 - h^2 squares the input; a(1 - a) is the sigmoid's | correct | d tanh = 1 - tanh^2; GBC 6.3.2 |
| l1 | screens[9].explain | Unit 1 would pass 0.42 of its gradient | correct | sim: l1 s9 |
| l1 | summary | Fixed order; shut ReLU passes none; changing the loss changes only dL/dyhat; trap matrix | correct | rows above |
| l1 | quiz[0] | Target -2.5 gives the zero matrix | correct | every gradient carries the factor yhat - y = 0 |
| l1 | quiz[1] | x = (2, 1): h = (1, 2), yhat = 0, top-left entry -4; wrongs 0, 4 | correct | derivation: -1 x 2 x 2 |
| l1 | quiz[2] | One backward pass costs a small constant multiple of a forward pass; finite differences need a pass per parameter | correct | Griewank and Walther, *Evaluating Derivatives* ch. 3 (cheap gradient principle); GBC 6.5.7 |
| l2 | screens[0] | First Adam step moves all three parameters by 0.001 whatever g is | correct | K&B alg. 1; sim: l2 s0 |
| l2 | screens[0].options[1..3].why | SGD step is rate times gradient; Adam does not favour small gradients on step 1; the correction undoes the zero start | correct | K&B s3 |
| l2 | screens[1] | m and v recursions from 0; correction factors 1/(1 - beta^t): 1000 for v and 10 for m at step 1 | correct | K&B s3 |
| l2 | screens[1].explain | By step 40 the m factor is almost 1 and the v factor still about 25 | correct | sim: l2 s1 |
| l2 | screens[2] | g = 100: m1 = 10, v1 = 10, corrected step 0.001; wrongs 0.1 (SGD), 0.0316 (m only) | correct | sim: l2 s0 |
| l2 | screens[3].prose | RMSProp with momentum has no correction and uses m1 and v1 as they are | imprecise | K&B s5: RMSProp with momentum applies momentum to the rescaled gradient, not an average of gradients; its first step is 1/sqrt(1 - alpha) times the rate (31.6 at alpha 0.999). sim: l2 s3. Finding 3 |
| l2 | screens[3] answer, hints, feedback | Uncorrected first step is 0.1/sqrt(0.001) = 3.1623 times larger; wrongs 100, 0.1 | correct | sim: l2 s3 |
| l2 | screens[3].explain | Without the correction the first steps would overshoot | correct | K&B s3 (large initial steps when beta2 is near 1) |
| l2 | screens[4] | g = 1, -1: m2 = -0.01, v2 = 0.001999, step 0.0526 of the rate | correct | sim: l2 s4 |
| l2 | screens[4].explain | Adam's step is a signal-to-noise ratio; a parameter whose gradient flips sign barely moves | correct | K&B s2.1 |
| l2 | screens[5] | The step ignores the scale of g; scaling by 100 changes nothing | correct | K&B s2.1 (invariance to rescaling); sim: l2 s5 |
| l2 | screens[5].explain | That is why one rate suits layers whose gradients differ by orders of magnitude | correct | K&B s2.1 |
| l2 | screens[6] | g = eps = 1e-8 gives a step of 0.0005; eps is a floor under sqrt(v-hat); some models raise it | correct | sim: l2 s6 |
| l2 | screens[7].prose | L2 inside Adam divides lambda w by sqrt(v-hat); AdamW decays the weight directly, formula as shown | correct | L&H alg. 2 |
| l2 | screens[7] options, explain | With L2 inside Adam, weights with large gradients are decayed least; AdamW decays all by the same factor | correct | L&H s2; sim: l2 s7 |
| l2 | screens[7].explain | SGD with momentum is reported to generalise better on some vision tasks; a tuned schedule matters more | correct | hedged report of Wilson et al. (2017) and L&H s4 |
| l2 | screens[8].options[0], options[1].why, byKey.reset, explain | Save weights with m, v and t; with fresh moments the first step is the full rate in every coordinate | correct | sim: l2 s8 (full reset) |
| l2 | screens[8].options[2].why, feedback.byKey.t1 | With t reset to 1, the correction divides warm moments by 0.1 and 0.001 again, "inflating the steps", "steps far too large" | wrong | m is multiplied by 10 and sqrt(v) by 31.6, so the step shrinks to 0.316 of its size. sim: l2 s8 (median ratio 0.32). Finding 2 |
| l2 | screens[8].options[3].why | The correction rescales the zero start, which is what makes every first step full size | correct | K&B s3 |
| l2 | screens[9] | AdamW order: m, v (either order), correction, Adam step, decay on the weight; adding lambda w to g is L2 inside Adam | correct | L&H alg. 2 |
| l2 | screens[9].explain | Every weight shrinks by the same factor 1 - eta lambda | correct | L&H eq. for decoupled decay |
| l2 | screens[10] solution, tests, mutants, feedback | adam_first_step; eps outside the root; sign kept; ratio 3.1623 | correct | grade-all --code; sim: l2 s3 |
| l2 | summary | Scale-free step; correction 3.1623; AdamW; first corrected step is eta sign(g) | correct | rows above |
| l2 | quiz[0] | w = 0.5, g = -3, rate 0.01: w becomes 0.51 | correct | first step eta sign(g) |
| l2 | quiz[1] | Factor at step 2 is 1/(1 - 0.999^2) = 500.25; falls towards 1 only after a few thousand steps | correct | sim: l2 quiz2 |
| l2 | quiz[2] | AdamW decays the weights outside the gradient; keeps the correction and the place of eps | correct | L&H alg. 2 |
| l2 | quiz[3].options[0], explain | Tuned SGD with momentum often generalises better than adaptive methods on vision tasks (Wilson, 2017) | correct | Wilson et al. (2017), "The marginal value of adaptive gradient methods" (qualitative finding) |
| l2 | quiz[3].options[2].why | Early v-hat rests on a few noisy gradients, which is why Adam runs are usually warmed up | correct | Liu et al. (2020), RAdam (variance of the adaptive rate early on) |
| l2 | quiz[3].options[3].why | Reddi et al. found Adam can fail to converge, which AMSGrad targets; separate from Wilson's gap | correct | Reddi, Kale and Kumar (2018) |
| l2 | quiz[3].explain | SGD with momentum stores one buffer instead of two | correct | definition of the two optimisers |
| l3 | screens[0] | Min-norm least squares on p random ReLU features, 40 points: error peaks at p = 40 (7.63), 0.249 at 10, 0.0644 at 400, 0.0646 at 2,000 | correct | sim: l3 s0; number script L1 |
| l3 | screens[0].options[2].why, hints | Past 40 every fit interpolates; least squares returns the smallest norm, which gets smoother as p grows | correct | Hastie, Montanari, Rosset and Tibshirani (2022), "Surprises in high-dimensional ridgeless least squares interpolation"; sim: l3 s1 |
| l3 | screens[1].prose | At p = n the system has exactly one solution, through every noisy point | correct | square full-rank system (almost surely) |
| l3 | screens[1] | Median norm 1.166 at 10, 10.14 at 40 (8.7 times), 0.341 at 400 | correct | sim: l3 s1 |
| l3 | screens[1].explain | Large coefficients amplify noise at new points, which is the peak | correct | ESL 3.4.1 (variance of least squares through small singular values) |
| l3 | screens[2], screens[3] | Peak is 31 times the error at 10; 400 features reach 0.26 of the first minimum | correct | 7.63/0.249, 0.0644/0.249 |
| l3 | screens[3].explain | Gradient descent from zero on this fit ends at the smallest-norm solution with no explicit penalty | correct | iterates stay in the row space; sim: l3 s3 |
| l3 | screens[4] | Noise sd 0.2: peak 8.43, floor 0.122, threshold stays at 40 | correct | sim: l3 s4; number script L1 |
| l3 | screens[4].explain | With no label noise the peak is about 2.5: unrepresented target is amplified too | correct | number script L1 line 208 |
| l3 | screens[5] | The decomposition still holds; variance peaks at p = n and falls past it; parameter count is a poor measure of capacity for a smallest-norm fit | correct | Belkin et al. (2019); sim: l3 s5 |
| l3 | screens[5].options[3].why | More data moves the threshold; at fixed data the error still falls past it | correct | sim: l3 quiz1 |
| l3 | screens[6].prose, options[0], explain | "Pick the best ridge penalty from a grid at each p": 0.105 at 40, 0.0463 at 400 | misleading | number script L1 line 187 takes the minimum test error over the grid per seed, an oracle choice the text does not name. Finding 4 |
| l3 | screens[6].options[1..2].why | The peak comes from huge coefficients, which a penalty caps; ridge trades a little bias for a large cut in variance | correct | ESL 3.4.1 |
| l3 | screens[6].explain | Double descent is sharpest with no regularisation | correct | Nakkiran et al. (2021), "Optimal regularization can mitigate double descent" |
| l3 | screens[7].prose | Belkin et al. (2019) named the second descent | correct | Belkin, Hsu, Ma and Mandal (2019), PNAS |
| l3 | screens[7].prose | Nakkiran et al. (2019) found it in deep networks, model-wise and epoch-wise; peak where effective complexity is about n | correct | Nakkiran et al., "Deep double descent" (effective model complexity) |
| l3 | screens[7].options[2].why | Near the threshold more data can even hurt | correct | Nakkiran et al., sample-wise non-monotonicity |
| l3 | screens[7].explain | Training longer lets a large network fit more of the noise, so its effective size grows with epochs | correct | Nakkiran et al. (EMC grows with training time) |
| l3 | screens[8].options[0] | Daily returns have out-of-sample R^2 under 1 per cent | unverified | order-of-magnitude empirical claim (Gu, Kelly and Xiu 2020 report monthly figures); paper not reachable |
| l3 | screens[8] other options, explain | 2,000 is far past p = n = 40; a 40 by 2,000 pseudo-inverse is fast; the chart's target is smooth with small noise | correct | make_data in screens[9].prelude |
| l3 | screens[9] solution, tests, mutants | pinv gives least squares below 40 and the smallest exact fit above; normal equations are singular past p = n | correct | Golub and Van Loan 5.5; grade-all --code |
| l3 | screens[10] | Fixed lambda = 0.01: peak still at p = n, 0.471; lambda = 0.001 leaves about 1.64 | correct | sim: l3 s10; number script L1 line 198 |
| l3 | summary.formula | beta-hat = F+ y is the minimum-norm least-squares solution | correct | Golub and Van Loan 5.5.2 |
| l3 | quiz[0] | With 60 training points the peak is at 60 features | correct | sim: l3 quiz1 |
| l3 | quiz[1] | The one exact fit needs huge coefficients; least squares is solved exactly | correct | sim: l3 s1 |
| l3 | quiz[2] | 0.122/0.0646 = 1.9; the noise part goes from 0.0185 to 0.0763, four times; floor with no noise 0.0461 | correct | the fit is linear in y, so the noise term scales with variance; number script L1 |
| l4 | screens[0] | Step-0 loss for 65 classes is ln 65 = 4.1744; a first loss far from this means a bug | correct | uniform softmax; Karpathy, "A recipe for training neural networks" |
| l4 | screens[0] wrongs | 0.0154 = 1/65; 1.8129 = log10 65 | correct | arithmetic |
| l4 | screens[1] | q.k with d independent standard normal entries has variance d, sd sqrt(d) = 8 | correct | Vaswani s3.2.1 footnote 4; sim: l4 s1 |
| l4 | screens[1].explain | Dividing by sqrt(64) brings the sd to about 1 so the softmax does not saturate | correct | Vaswani s3.2.1 |
| l4 | screens[2] answer, hints[0] | He initialisation: variance 2/fan-in, sd 0.0625 for fan-in 512; wrongs 0.0442, 0.0039 | correct | He s2.2 eq. 10 |
| l4 | screens[2].explain, hints[1], prose | "A ReLU passes about half the variance"; "keeps the variance of activations steady" | imprecise | He eq. 7 to 10: E[x^2] = Var[y]/2, the mean square; the variance kept is 0.34. sim: l4 s2. Finding 5 |
| l4 | screens[3] | Inverted dropout multiplies kept units by 1/(1 - p) = 1.25 in training; nothing at test time | correct | GBC 7.12; sim: l4 s3 |
| l4 | screens[4] | Batch norm uses running averages at test time; layer norm stores nothing and computes per token | correct | Ioffe and Szegedy (2015) s3.1; Ba, Kiros and Hinton (2016) |
| l4 | screens[5] | Dropout off at test time; multiplying by 0.8 at test time is the non-inverted form; a fresh mask per example is an uncertainty technique | correct | Srivastava et al. (2014); Gal and Ghahramani (2016) |
| l4 | screens[6] | Batch of one in a fully connected batch-norm layer: every centred value is 0, output beta, no gradient to the input; eps prevents division by zero | correct | sim: l4 s6 (PyTorch refuses this case with an error rather than computing it) |
| l4 | screens[7] | Three correct reasons; layer norm needs no running statistics; inverted dropout does nothing at test time | correct | rows above |
| l4 | screens[8] | First loss 9.7 for 65 classes: output weights too large, confidently wrong; step 0 is before any update | correct | Karpathy recipe; large logits raise cross-entropy |
| l4 | screens[8].options[3].why | "A leak makes the loss too low, not too high" (at step 0) | wrong | before any update a leak has no effect on the loss. sim: l4 s9. Finding 1 |
| l4 | screens[9].options[0], options[1], hints[1], explain | A loss that starts at 0.01 for 65 classes can come from a label leak or a missing causal mask | wrong | an untrained network is near uniform whatever its inputs hold: loss 4.177 with the label in the input, 4.174 with no mask. sim: l4 s9. Finding 1 |
| l4 | screens[9].options[2] | Dividing the loss by V as well makes it too low at step 0 | correct | sim: l4 s9 options[2] (0.064) |
| l4 | screens[9].options[3..4].why, byKey.good | An untrained model sits near ln 65; step 0 is before any update | correct | these lines contradict the two keyed options above |
| l4 | screens[10] solution, tests, mutants | sanity_checks: ln V, stable mean cross-entropy, two-sided flag | correct | grade-all --code |
| l4 | screens[10].how, feedback.byKey.test-3, mutants[3] | Test 3 is "a planted leak" | imprecise | the test passes confident, correct logits; a leak cannot produce them before training. Finding 1 |
| l4 | summary | ln V; He sd; inverted dropout; batch norm running statistics, fails with a batch of one; sqrt(d) | correct | rows above |
| l4 | quiz[0..3] | ln 27 = 3.2958; factor 2 at p = 0.5; He sd 0.125 for fan-in 128; sd 4 for d = 16 | correct | arithmetic |
| review-1 | items[0] | x = (2, -1): h = (1, -4), yhat = 3, entry 12; wrongs 6, 24 | correct | derivation |
| review-1 | items[1] | tanh output 0.6 passes 0.64; wrongs 0.4, 0.24 | correct | 1 - a^2 |
| review-1 | items[2] | betas 0.8, 0.99: uncorrected first step 2 times larger | correct | 0.2/sqrt(0.01) |
| review-1 | items[3] | Adam with L2 under-decays large-gradient weights; AdamW fixes it; raising eps damps small-gradient weights | correct | L&H s2; sim: l2 s7 |
| review-1 | items[4], items[5] | 250 points: peak near 250 features; a small fixed ridge lowers it in place; tuned at each size it nearly vanishes | correct | sim: l3 quiz1, l3 s10 |
| review-1 | items[6], items[7] | ln 50,257 = 10.825; He sd 0.03125 for fan-in 2,048 | correct | arithmetic |
| homework-1 | items[0] | mlp_backward: softmax minus one-hot over B, gate 1 - h^2, bias column sums | correct | Bishop 8.1; grade-all --code |
| homework-1 | items[1] | adamw_step: 0.899 from a fresh state; lands 0.001 below L2 inside Adam | correct | L&H alg. 2; grade-all --code |
| homework-1 | items[2] | Spoken backprop: graph, forward values, local derivatives (either order), chain rule, sums at branches, cost | correct | GBC 6.5 |
| homework-1 | items[3] | Constant g = 2: m2 = 0.38, m-hat = 2, v-hat = 4, step 0.003; wrongs 0.006, 0.0127 | correct | sim: l2 / hw1 item 4 |
| homework-1 | items[4] | Log loss, y = 0: entry (2, 2) is -0.1517; wrongs 0.1517, -0.0759, 5.0 | correct | sigma(-2.5) x (-1) x 2 |
| homework-1 | items[5].model, rubric | Double descent answer: U, peak at p = n with norms 1.17 and 10.1, min-norm second descent, ridge and signal caveats | correct | l3 rows |
| homework-1 | items[6].model, rubric | tanh two-layer derivation with biases | correct | Bishop 8.1 |
| problems-1 | items[0].parts[0..2] | h = (0.5, -2), yhat = 0.75, L = 1.1369; dL/dyhat = 0.6792; entry 3.056 | correct | derivation |
| problems-1 | items[0].parts[3] | Adam first step: 0.5 to 0.49; wrongs 0.4694, 0.4684 | correct | K&B alg. 1 |
| problems-1 | items[0].parts[4] | Second step with g = -1: m-hat 0.9213, root v-hat 2.2732, weight 0.4859; momentum keeps m-hat positive | correct | derivation; number script L1 |
| problems-1 | items[1].parts[0..2] | d_h = 36: sd 6; unscaled lower weight sigma(-6) = 0.002473; scaled sigma(-1) = 0.2689 | correct | arithmetic |
| problems-1 | items[1].parts[3] | dp/ds = p(1 - p); scaled gradient to the raw score is 13.3 times larger | correct | softmax Jacobian for two keys; 0.03277/0.002467 |
| problems-1 | items[1].parts[4] | Dividing by sqrt(d_h) keeps unit-sd scores so the softmax starts soft; not about overflow or cost; variance becomes 1, not 1/d_h | correct | Vaswani s3.2.1 |
| problems-1 | items[2].parts[0..2] | Min-norm fit (1.2, 1.6), norm 2; two-day fit (-14/3, 6), norm 7.60; prediction -10.67; day 2 noise 0.25 | correct | derivation |
| problems-1 | items[2].parts[3] | Adam from zero: first step (0.01, 0.01), not along x1; it ends on an exact fit that is not the minimum-norm one | correct | sim: problems-1 item 3 part 4 (ends at (1.429, 1.429)) |
| problems-1 | items[2].parts[3].explain | Gradient descent from zero moves only along x1 and ends at the minimum-norm fit; that implicit regularisation is behind the second descent | correct | sim: l3 s3 |
| l5 | screens[0] | Naive softmax of (1000, 1001, 1002): inf over inf is nan; e^1000 has 435 digits; largest float64 about 1.8e308 | correct | IEEE 754; sim: l5 s0 |
| l5 | screens[1] | Softmax of (1, 2, 3) + c is (0.0900, 0.2447, 0.6652) for every c | correct | shift invariance; sim: l5 s2 |
| l5 | screens[2] | Subtracting the maximum leaves exponentials at most 1 | correct | sim: l5 s2 |
| l5 | screens[3] | log-sum-exp = m + log sum e^(z - m) = 1002.4076; a smooth maximum | correct | Murphy 2.5.4 |
| l5 | screens[4] | Cross-entropy for target t is log-sum-exp minus z_t: 2.4076 and 0.4076; never negative | correct | Murphy 2.5.4 |
| l5 | screens[5] | -log(softmax) for logits (0, 800) returns inf: e^-800 is about 1e-348, below the smallest float64 5e-324 | correct | IEEE 754 subnormals; sim: l5 s5 |
| l5 | screens[6] | Masked entry in a row with a finite maximum is exactly 0; a fully masked row gives nan and needs a guard | correct | sim: l5 s6 |
| l5 | screens[7] | Row maximum makes every exponential at most 1 and the sum at least 1; mean can overflow; batch maximum can underflow a low row | correct | sim: l5 quiz3 |
| l5 | screens[8].options, hints | log of softmax fails as logits grow; compute z - logsumexp(z) | correct | PyTorch documentation of log_softmax |
| l5 | screens[8].explain | "Their log is -inf, and 0 x (-inf) in the gradient is nan" | imprecise | the backward factor is the slope 1/p = +inf, times an upstream 0; 0 x (-inf) is the forward product in a one-hot sum. Derivation. Finding 16 |
| l5 | screens[9], screens[10] code | max_shift and log_sum_exp_rows; batch-maximum mutant underflows to -inf | correct | grade-all --code |
| l5 | screens[11] | float16 largest finite 65,504; e^z overflows above 11.09; wrongs 4.82, 709.78 | correct | IEEE 754 binary16; sim: l5 s11 |
| l5 | screens[11].explain | Libraries run the softmax in float32 inside mixed-precision training | correct | PyTorch autocast op list (softmax and log_softmax autocast to float32) |
| l5 | summary, quiz[0..2] | -999.3069; (3, 1, 1) target 2 gives 2.2395; row maximum, not batch | correct | arithmetic; sim: l5 quiz3 |
| l6 | screens[0] | Q is T by d, scores T by T, output T by d | correct | Vaswani s3.2.1 |
| l6 | screens[1] | Order: project, split, score and scale, mask, softmax, mix and merge, output projection | correct | Vaswani s3.2.2 |
| l6 | screens[1] canvas, screens[2] | Scores [[0.7071, 0], [0.7071, 1.4142]]; weights [[1, 0], [0.3302, 0.6698]] | correct | sim: l6 s1 |
| l6 | screens[3] | Mask j > i: the strict upper triangle, six of sixteen; the diagonal stays so no row is fully masked | correct | Vaswani s3.2.3 |
| l6 | screens[4] | Each head has d_h = d/h columns and divides by sqrt(d_h) = 2.8284; sqrt(64) would flatten the weights | correct | Vaswani s3.2.2; sim: l6 s4 |
| l6 | screens[5] | Masking after the softmax: rows stop summing to 1, the future sets the normaliser, first row keeps 0.6698 | correct | sim: l6 s5 |
| l6 | screens[5].explain | Zeroing after the softmax and renormalising would also work; masking first is the norm | correct | sim: l6 s5 (equal) |
| l6 | screens[6] | T = 1: the weight is 1 whatever the score | correct | softmax over one entry |
| l6 | screens[7] | Scores take T^2 d multiply-adds, the weighted sum the same: O(T^2 d) time, O(T^2) memory per head | correct | Vaswani table 1 |
| l6 | screens[8] | KV cache: project only the new token, append key and value, attend over all t; O(t d) a step instead of O(t^2 d) | correct | sim: l6 s8 |
| l6 | screens[8].options[2].why | Without future tokens the mask has nothing to hide | correct | sim: l6 s8 |
| l6 | screens[9], screens[10] code | Split heads by reshape (T, h, d_h) then transpose; additive mask 0 and -inf | correct | grade-all --code |
| l6 | screens[11] | Batched scores (B, h, T, T) with one broadcast mask; (BT, BT) lets sequences see each other and does B times the work | correct | derivation: B^2 T^2 against B T^2 |
| l6 | summary, quiz[0..2] | 0.5 for scores (0, 0, ln 2); 45 masked entries for T = 10; divide by 8 for d = 512, 8 heads | correct | arithmetic |
| l7 | screens[0] | Labels 0, 1, 0, 1, 1, 1 from centres (0, 0), (0, 1) | correct | sim: l7 s1 |
| l7 | screens[1] | Three assignment passes; passes number one more than the useful updates | correct | sim: l7 s1 |
| l7 | screens[2], screens[3] | First update (4, 4.25); final centres (1/3, 1/3), (16/3, 16/3); inertia 8/3; wrongs 1.3333, 3.9242 | correct | sim: l7 s1 / s3 |
| l7 | screens[4] | Stop on unchanged labels; a flat inertia can hide label changes; inertia never rises with exact means and nearest assignment | correct | ESL 14.3.6; sim: l7 s4 |
| l7 | screens[4].explain | Unchanged labels mean unchanged centres, so every later pass is identical | correct | deterministic map |
| l7 | screens[5] | Duplicate start: cluster 1 empty on pass 1, keeps its centre; run ends with centres (5, 5) and (0, 0) | correct | sim: l7 s5 |
| l7 | screens[6].prose | k-means++ picks each new centre with probability proportional to D(x)^2 | correct | A&V s2.2 |
| l7 | screens[6].options | Spreads the starts; expected inertia within a log factor of the best; not the global minimum | correct | A&V theorem 1.1 (O(log k)); sim: l7 s6 |
| l7 | screens[6].options[2].why | It needs fewer passes and lands lower | correct | A&V s6 (empirical) |
| l7 | screens[7].prose | For series standardised to mean 0 and sd 1, squared distance is 2T(1 - rho) | imprecise | holds with the population sd; the sample sd (pandas default) gives 2(T - 1)(1 - rho) = 199.2. sim: l7 s7. Finding 6 |
| l7 | screens[7].explain | k-means on standardised returns groups stocks by correlation | correct | distance is monotone in rho |
| l7 | screens[8], screens[9] code | assign_nearest (argmin takes the first minimum); update_centres keeps an empty cluster's centre and does not alias | correct | NumPy documentation of argmin; grade-all --code |
| l7 | screens[10] | The broadcast table holds n k d differences; expanding the square needs only n k; 5e9 numbers for the example | correct | arithmetic |
| l7 | summary, quiz[0..2] | Mean (4, 4); ties to index 0; unchanged labels are a fixed point, not the global minimum | correct | ESL 14.3.6 |
| l8 | screens[0] | Each gradient has its array's shape: 2 by 3, 2 by 2, 1 by 3; the bias gradient sums over the batch | correct | GBC 6.5.6 |
| l8 | screens[1] | dW = X^T dZ; dX = dZ W^T; db = column sums | correct | Bishop 8.1; sim: l8 s2 |
| l8 | screens[1].options[3].why | X dZ multiplies here by luck (X is square) but pairs batch rows with features | correct | shapes |
| l8 | screens[2], screens[3] | dX = [[-1, 2], [-1, -1]]; with the gate dX = [[1, 2], [-1, -2]], dW = [[-2, 0, 0], [3, 0, 0]], db = 0 | correct | sim: l8 s2, l8 s3 |
| l8 | screens[4] | At the kink the central difference gives -1.5, the average of -2 and -1; a check must avoid kinks | correct | sim: l8 s4 |
| l8 | screens[5].options, hints | dZ @ X.T fails with these shapes; matrix products do not commute | correct | sim: l8 s5 |
| l8 | screens[5].explain, summary.trap | "With a square layer it would run and be silently wrong" | imprecise | dZ @ X.T is B by B; it has W's shape only when batch size, fan-in and fan-out are all equal. sim: l8 s5. Finding 7 |
| l8 | screens[6] | Layer-norm backward: dbeta, dgamma sums over rows; dx-hat = dy gamma; dx = (dx-hat - mean - x-hat mean(dx-hat x-hat))/sigma; rows of dx sum to 0 | correct | derivation with sigma = sqrt(var + eps); sim: l8 s6 |
| l8 | screens[7] code | relu_gate uses the strict z > 0 | correct | grade-all --code |
| l8 | screens[8] code, how | Central difference; one-sided error about 1 part in 4,000 on exp(5x) with step 1e-4 | correct | Higham 1.14; sim: l8 s8 |
| l8 | screens[8].explain | Central difference error is of order eps^2, one-sided of order eps | correct | Taylor expansion |
| l8 | screens[9] | Test in float64, away from kinks, central differences, relative error below about 1e-6; float32 with step 1e-8 drowns in rounding | correct | GBC 11.5; float32 epsilon 1.2e-7 |
| l8 | screens[10] | SiLU derivative sigma(x)(1 + x(1 - sigma(x))); 1.0908 at x = 2; above 1 unlike a ReLU | correct | sim: l8 s10 |
| l8 | screens[11] | Session plan: 20 minutes each and 20 to test | correct | course convention |
| l8 | quiz[0..2] | Bias gradient 3; at an exact kink the central difference is the mean slope for any step; layer-norm dx rows sum to 0 | correct | sim: l8 s4, l8 s6 |
| review-2 | items[0..4] | 0.75; ln 4 = 1.3863; divide by 4 for 96 wide and 6 heads; 4 masked entries in row 2 of 6; centre y = 3 | correct | arithmetic |
| review-2 | items[5] | Stop on unchanged labels, keep the limit as a guard | correct | l7 rows |
| review-2 | items[6] | dW = x^T dZ = [[6, -2], [3, -1]]; entry 3 | correct | derivation |
| review-2 | items[7] | float32 with step 1e-6 gives relative errors of 1e-3 from rounding alone; float64 gives about 1e-9 | correct | sim: review-2 item 8 (5e-2 and 1e-10) |
| homework-2 | items[0] | mlp_train_step: stable loss, backward, SGD step, no aliasing, finite with weights times 100 | correct | grade-all --code |
| homework-2 | items[1] | top_k_attention_weights with a stable sort for ties, rescaled to sum to 1 | correct | grade-all --code |
| homework-2 | items[2] | 15-minute plan: shapes, edge cases, forward, hand case, edge handling, cost | correct | course convention |
| homework-2 | items[3] | Layer norm of (1, 2, 4), eps 0: entry 4 becomes 1.3363; layer norm uses the variance over N | correct | Ba et al. (2016); PyTorch LayerNorm uses the biased variance |
| homework-2 | items[4] | 2048^2 x 1024 = 4.29 billion multiply-adds | correct | arithmetic |
| homework-2 | items[5].model, rubric | Session note: record, cause, change, cut-off | correct | course convention |
| problems-2 | items[0].parts[0..1] | Scaled scores (3, 0, 2); weights (0.70538, 0.03512, 0.25950); output 1.4136 | correct | arithmetic |
| problems-2 | items[0].parts[2] | do/dz_j = w_j (v_j - o); raw-score gradient 0.2058 | correct | softmax Jacobian |
| problems-2 | items[0].parts[3] | Relative error 0.50 | correct | sim: problems-2 item 1 part 4 |
| problems-2 | items[0].parts[3].feedback.byKey.by-min | Dividing by the larger gradient "keeps the error at most 1" | imprecise | true only for gradients of one sign; a sign error gives 2. sim: problems-2. Finding 8 |
| problems-2 | items[0].parts[4] | A dropped 1/sqrt(d_h) gives exactly one half; the shift changes no gradient; dropping -o gives 0.47; query 3 has nothing to mask | correct | arithmetic |
| problems-2 | items[1].parts[0..2] | First update 16.6; four passes; inertia 56/3 | correct | sim: problems-2 item 2 |
| problems-2 | items[1].parts[3..4] | Soft k-means weights underflow to 0/0 = nan; float64 holds 0 below about e^-745; log weight -591.11 | correct | sim: l5 s5 |
| problems-2 | items[2].prose, parts[3] | The layer is stated as Z = XW, then part 4 asks for its bias gradient | imprecise | the stated layer has no bias. Finding 9 |
| problems-2 | items[2].parts[0..3] | Loss 0.9486; dZ entry -0.375; dW entry -1.4; bias gradient 0.35 | correct | arithmetic |
| problems-2 | items[2].parts[4] | No gradient reaches the logits through the shift m: each row of P - Y sums to 0 | correct | shift invariance of the softmax |
| mi-row-softmax | brief, definition, notes, tests.why, planted | Row softmax with the max shift; masked entry exactly 0; batch-maximum, no-shift and row-minimum slips | correct | grade-all --code |
| mi-cross-entropy-logits | brief, definition, notes, tests.why, planted | Mean of log-sum-exp minus target logit; never the log of a softmax; slips as described | correct | grade-all --code |
| mi-causal-attention | brief, definition, notes, tests.why, planted | Heads, scale by sqrt(d_h), additive mask, merge, Wo; changing the last token changes only the last row | correct | grade-all --code; sim: l6 s8 |
| mi-kmeans-fixed-start | brief, definition, notes, tests.why, planted | Fixed start, ties low, empty cluster keeps its centre, stop on unchanged labels | correct | grade-all --code; sim: l7 |
| mi-linear-relu-backward | brief, definition, notes, tests.why, planted | dZ = dout 1[Z > 0]; dx, dW, db; gradient 0 at the kink | correct | grade-all --code; sim: l8 s3 |
| mi-layernorm-backward | brief, definition, notes, tests.why, planted | Layer-norm backward with eps inside the root; rows of dx sum to 0; zero variance gives a scale of about 316 | correct | grade-all --code; sim: l8 s6 |
| l9 | screens[0] | First questions: target and loss, data size, current score against a baseline, the comparison | correct | course convention (research-int l11) |
| l9 | screens[1].prose | Grinsztajn, Oyallon and Varoquaux (2022): on medium-sized tabular data trees usually win | correct | Grinsztajn et al., NeurIPS 2022 (qualitative finding) |
| l9 | screens[1] | World A seed 0: boosting 0.0386, network 0.0282, ridge 0.0231, oracle 0.0411; share 0.94 | correct | sim: l9 s1 |
| l9 | screens[1].hints[0] | No model can beat the oracle on average | correct | conditional mean minimises expected squared error (PRML 1.5.5) |
| l9 | screens[1].feedback.byKey.inverse; quiz[2].explain | "Boosting cannot beat the oracle"; "a network can gain at most that" | imprecise | true in expectation only; ridge beats the oracle on 9% of small test sets. sim: l9 s1. Finding 11 |
| l9 | screens[2], screens[4] | Frame: metric, baselines, paired test on the same split, pre-stated condition; training R^2 rewards noise | correct | ESL 7.2 |
| l9 | screens[3] | Trees add 0.0155 over ridge; the network 0.0051 | correct | arithmetic |
| l9 | screens[5] | Universal approximation says a function exists, not that training finds it; inductive bias decides on noisy tabular data | correct | GBC 6.4.1; Grinsztajn et al. |
| l9 | screens[5].explain | Grinsztajn et al. find trees win on irregular targets with uninformative features | correct | Grinsztajn et al. s5 (findings 1 and 2) |
| l9 | screens[6].prose | "The same three models" give boosting -0.029, network 0.0236, ridge 0.0222 on 2,800 rows | imprecise | the figures reproduce, but the models are not the same: scikit-learn's boosting early-stops above 10,000 rows (57 rounds on the main panel) and runs all 200 here. sim: l9 s6. Finding 10 |
| l9 | screens[6] options, explain | With 2,800 noisy rows 200 rounds overfit; negative out-of-sample R^2 means worse than the test mean | correct | sim: l9 s6 / l11 s8 |
| l9 | screens[7] | Smooth, oblique signals favour the network; thresholds and useless features favour trees | correct | Grinsztajn et al. s5 |
| l9 | screens[8] | Twenty variants on one test period bias the best upwards; use a fresh period with rules fixed in advance | correct | sim: l9 s8 |
| l9 | screens[9] solution, explain | R^2 = 1 - SSE/SST about the test mean; day sums give the same ratio with equal stocks per day | correct | derivation; grade-all --code |
| l9 | screens[9].explain | Return papers often measure R^2 against 0 or the training mean | correct | Gu, Kelly and Xiu (2020) (zero benchmark); Campbell and Thompson (2008) (historical mean) |
| l9 | screens[9].how | Hand cases include "one worse than the mean" | imprecise | that test's expected R^2 is 0.0: equal to the mean, not worse. Finding 12 |
| l9 | screens[10], summary | A conditional yes: paired win on fresh data, two seeds, interval clear of 0, survives costs | correct | course convention |
| l9 | quiz[0..2] | R^2 = -0.05; uninformative features favour trees; gap to the oracle 0.0027 | correct | arithmetic; Grinsztajn et al. |
| l10 | screens[0] | Two numbers cannot say; pair the models by day; shared noise cancels in differences | correct | D&M; Casella and Berger 8.3 (paired comparisons) |
| l10 | screens[1], screens[2], screens[3] | Boosting wins 104 of 150 days; mean 0.0414, sd 0.0964, standard error 0.0079, t = 5.26 | correct | sim: l10 s1, l10 / l11 |
| l10 | screens[2].explain | Days are drawn independently here, so the plain standard error is right; with an h-day target use Newey-West with at least h - 1 lags | correct | D&M s1; NW; sim: l10 s2, l10 quiz4 |
| l10 | screens[4] | Seed 1: t = 5.53; a second seed redraws the whole panel, which real data never offers | correct | sim: l10 / l11 |
| l10 | screens[5] | Unequal budgets give a selection bonus; 15,000 rows from 150 days are not independent in real data; pooled is valid for this generator | correct | Moulton (1990) clustering; sim: l10 s5 |
| l10 | screens[6] | The gap 0.0104 is about a quarter of the oracle's R^2 | correct | arithmetic |
| l10 | screens[7] | Interval 0.04139 +/- 1.976 x 0.00787 = (0.0258, 0.0569); significance is not size | correct | sim: l12 s3 / l10 s7 |
| l10 | screens[8] | Pair two signals by day; a two-sample test ignores the shared shocks and loses power | correct | sim: l10 s8 |
| l10 | screens[9] code | paired_day_test with the sample sd | correct | grade-all --code |
| l10 | screens[10] | Purged time split; a five-day label needs h - 1 = 4 purged days | correct | LdP 7.4.1 |
| l10 | screens[11] | Decide on net P&L after costs with the same paired test | correct | course convention |
| l10 | summary.formula.note | The day is the independent unit; with overlap use Newey-West | correct | NW; sim: l10 s5 |
| l10 | quiz[0..2] | t = 2; rows share market moves; 346 training days | correct | arithmetic |
| l10 | quiz[3] key, why | Overlapping 5-day forecasts need a HAC standard error with at least 4 lags; overlap makes the true standard error larger | correct | D&M s1; sim: l10 quiz4 (0.38 against 0.12) |
| l10 | quiz[3].explain | "Treat it as a warning: on world B seed 1, five lags move t from -1.91 to -2.43, past the bar of 2" | misleading | the figure is right, but that series has independent days and abs(t) grows, the opposite of the correction just described; the move is sampling noise. sim: l10 quiz4. Finding 13 |
| l11 | screens[0] | World A: steps on single features; world B: smooth along a diagonal; B should favour the network | correct | generator in screens[8].prelude; Grinsztajn et al. |
| l11 | screens[1], screens[2], screens[3] | World B: 0.0386 against 0.0331, t = -3.45 on seed 0; t = -1.91 on seed 1; same sign, not significant alone | correct | sim: l10 / l11 |
| l11 | screens[4] | One seed is an anecdote; a seed redraws the panel and the signal's direction | correct | generator |
| l11 | screens[5] | Ridge beats boosting by 0.0023 on seed 1; much of the signal is close to linear in u | correct | arithmetic; generator (0.5 tanh(1.5u)) |
| l11 | screens[6] | Networks: smooth oblique signals, shared structure, text; trees: thresholds, useless features, heavy tails or odd scales | correct | Grinsztajn et al. s5 |
| l11 | screens[6].explain | A tree uses only the order of a feature's values | correct | ESL 10.7 (invariance under monotone transformations) |
| l11 | screens[7] | Try the network on the headlines with one shared model; per-stock networks have too little data | correct | course convention; Gu, Kelly and Xiu (pooled panels) |
| l11 | screens[8] solution, tests | small_panel_compare reproduces ridge 0.0222, oracle 0.0342, network above boosting | correct | grade-all --code; sim: l9 s6 / l11 s8 |
| l11 | screens[8].explain | The network's early stopping holds out a shuffled tenth of the training rows | correct | scikit-learn 1.6 MLPRegressor (validation_fraction 0.1, shuffled) |
| l11 | screens[9] | Trees catch up with rotated features, more depth or rounds with early stopping, a linear base | correct | ESL 10.7 and 9.2.4 (linear combination splits) |
| l11 | summary, quiz[0..2] | Shapes list; one seed clears the bar; ridge fits a slope in one step | correct | rows above |
| l12 | screens[0], screens[5] | Frame first with the decision rule; conclusions before evidence read as advocacy | correct | course convention |
| l12 | screens[1] | Three of four runs have a paired t beyond 2 | correct | sim: l10 / l11 |
| l12 | screens[2] | A regime found after looking needs a pre-stated test on fresh days | correct | Gelman and Loken (2013), forking paths |
| l12 | screens[3] | k >= (2s/g)^2 = 7.11, so 8 seeds; with so few the bar is 2.36 | correct | sim: l12 s3 |
| l12 | screens[3].explain | Training seeds measure only the model's own randomness on one period | correct | Bouthillier et al. (2021), "Accounting for variance in machine learning benchmarks" |
| l12 | screens[4], screens[6] | Shadow, compare live, small capital, scale with a fallback; a tie keeps the incumbent | correct | course convention |
| l12 | screens[7], screens[8] | The structure carries to any A or B; incumbent linear model, ridge baseline, paired test over days on a purged split | correct | l10 rows |
| l12 | screens[8].prose | Chip Huyen's Introduction to Machine Learning Interviews is free online | unverified | the sandbox cannot reach the site |
| l12 | screens[9], summary, quiz[0..2] | Lead with the recommendation; 9 seeds for mean 0.002, sd 0.003; t = -0.7 keeps the trees | correct | arithmetic |
| review-3 | items[0..4] | R^2 = -0.03; share 0.2; t = 1.5; no change; 290 training days | correct | arithmetic; LdP 7.4.1 |
| review-3 | items[5..7] | Smooth average of all features suits a network or ridge; equal budgets, same purged split, several seeds; shadow first | correct | l9 to l12 rows |
| homework-3 | items[0] | case_report: R^2, paired t and verdict per world and seed | correct | grade-all --code; sim: l10 / l11 |
| homework-3 | items[1] code, prose | seeds_to_decide: the smallest k >= 2 whose first k differences give abs(t) >= 2 | misleading | optional stopping with a fixed bar of 2: with no true gap it decides in 44% of runs of up to 8 seeds, 29% at k = 2. sim: homework-3 item 2. Finding 14 |
| homework-3 | items[1].explain | "A sequential test, so in practice fix the maximum in advance" | misleading | fixing the maximum does not repair it (the 44% above has a maximum of 8). Finding 14 |
| homework-3 | items[2] | Case order: frame, baseline, current model, candidate, fair comparison, result, decision, next step | correct | research-int l11 to l15 |
| homework-3 | items[3] | Upper end -0.0233 + 1.976 x 0.0068 = -0.0099; wrongs -0.01 (z), -0.0367, 0.0099 | correct | arithmetic |
| homework-3 | items[4] | Network reaches 0.82 of the oracle on world B seed 1 | correct | 0.0259/0.0314 |
| homework-3 | items[5].model, rubric | One-page note: recommendation, fair comparison, numbers from both worlds, condition, next step | correct | l9 to l12 rows |
| problems-3 | items[0].parts[0] answer, feedback | 10-day labels: purge 9 days, 741 train | correct | LdP 7.4.1 |
| problems-3 | items[0].parts[0].explain | "The label on the last training day must end before the first test day" | imprecise | read literally this purges h = 10 days and gives the wrong option 740; the condition is no overlap with the first test label. Finding 15 |
| problems-3 | items[0].parts[1] | Plain t = -2.57 | correct | -0.013/(0.08/sqrt(250)) |
| problems-3 | items[0].parts[2] | Newey-West with Bartlett weights 1 - k/(L + 1) multiplies the variance by 6.7 and the standard error by 2.59 | correct | NW eq. 5; sim: problems-3 item 1 |
| problems-3 | items[0].parts[3..4] | Newey-West t = -0.99; keep boosting; at least h - 1 = 9 lags; the full factor is sqrt(h) = 3.2 | correct | sim: problems-3 item 1 |
| problems-3 | items[1].parts[0..3] | Oracle R^2 0.0506; stump 0.0380, 0.75 of the oracle; m equal leaves keep 1 - 1/m^2; 10 leaves for 99% | correct | sim: problems-3 item 2 |
| problems-3 | items[1].parts[4] | Ridge or least squares is the bar on a linear signal; deep trees fit noise first | correct | ESL 9.2.4 |
| problems-3 | items[2].parts[0..2] | sd 0.00165; t = 1.90; rule asks for 6 seeds | correct | arithmetic |
| problems-3 | items[2].parts[3] | t quantiles 2.571, 2.447, 2.365, 2.306, 2.262 for k = 6 to 10; smallest k is 8 | correct | Student t tables; sim: l12 s3 |
| problems-3 | items[2].parts[4] | Seeds measure the model's own randomness on one period; fresh periods test the gap | correct | Bouthillier et al. (2021) |
| data | ml-int-case-daily-mse.csv | 600 rows: 4 runs of 150 days; columns reproduce the R^2 and t values quoted in l9 to l12 | correct | sim: l9 s1, l10 / l11 |
| l3 | screens[5].options[2].why | The peak is about 31 times the first minimum | correct | 7.63/0.249 |
| l4 | screens[5].options[1].why | A fixed mask throws away a fifth of the network | correct | p = 0.2 |
| l6 | screens[1].lines[7].why | Zeroing after the softmax leaves rows that no longer sum to 1 | correct | sim: l6 s5 |
| l7 | screens[5].options[3].why | Moving an empty cluster to a random point makes the result depend on a random stream | correct | scikit-learn relocates empty clusters; either rule is valid if stated |
| l9 | screens[5].options[1].why | The network trails by 0.0104 of R^2 on this panel | correct | 0.0386 - 0.0282 |
| l10 | screens[7].options[2].why | Boosting won 69% of days | correct | 104/150 |
| l11 | screens[0].explain | World A is two thresholds on two of eight features with heavy-tailed noise | correct | generator: steps on x1 and x2 (with one interaction step at x2 > 0.5), Student t(3) noise |
| l11 | screens[4].options[2].why | The network leads on both seeds in R^2 | correct | 0.0386 > 0.0331; 0.0259 > 0.0231 |
| l12 | screens[1].explain | Trees win world A on both seeds; the network wins B on seed 0 and leans on seed 1 | correct | sim: l10 / l11 |
| l2 | screens[10].how | Tests 1 and 2 take the corrected step where eps matters | correct | expected values differ from 0.001 in the 8th and 4th figure |
| l5 | screens[7].options[2].why | The batch maximum keeps exponentials at most 1 but a far lower row underflows | correct | sim: l5 quiz3 |
| l8 | screens[9].explain | Relative error because gradients differ in size; a failure at a kink is the check working | correct | GBC 11.5; sim: l8 s4 |
| l12 | summary.formula | k >= (2s/g)^2 seeds reach t >= 2; with few seeds the bar is above 2 | correct | sim: l12 s3 |
| l3 | screens[8].explain | Huge networks generalise when there is structure and the implicit bias suits it; with under 1 per cent of signal the min-norm fit interpolates noise | unverified | qualitative reading of Belkin et al. and Nakkiran et al.; the 1 per cent figure as the row above |
| l9 | screens[1].explain | Daily returns are mostly noise: even the oracle explains 0.0411 | unverified | true of the simulated panel (sim: l9 s1); as a statement about real returns it rests on the unreachable empirical literature |
