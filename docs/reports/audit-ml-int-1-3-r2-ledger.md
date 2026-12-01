# Claim ledger: ml-int levels 1 to 3, round 2 blind audit (session AO)

Auditor: Fable, blind to `docs/reviews/review-ml-int*.md`, `docs/reviews/audit-ml-int-1-3.md`, its ledger and the author reports until this file and the findings were committed. One slip, stated plainly: while looking up how the concepts script is run I printed the first 60 lines of round 1's `docs/reports/ml-int-concepts.py` (its docstring and five l1 checks, all passing). It showed no finding. Nothing else of round 1 was opened.

Paths: `s3` is `screens[3]`, `q1` is `quiz[1]`, `i2` is `items[2]`, `p4` is `parts[4]`; `opt:x` is the option or line with id `x`; `fb` is feedback, `ex` is explain. Verdicts as in `docs/briefs/concept-audit.md`. `sim S<n>` is a check in `docs/reports/ml-int-concepts-r2.py`; `num` means the level's number script (`docs/reports/ml-int-L<n>-numbers.py`, run strict, passing) covers the figure and I rechecked it by hand or in the sim named.

Sources: GBC = Goodfellow, Bengio and Courville, *Deep Learning*; Bishop = *Pattern Recognition and Machine Learning*; KB = Kingma and Ba (2015), Adam; LH = Loshchilov and Hutter (2019), decoupled weight decay; He = He et al. (2015); GB = Glorot and Bengio (2010); IS = Ioffe and Szegedy (2015); Ba = Ba, Kiros and Hinton (2016); Sri = Srivastava et al. (2014); Vas = Vaswani et al. (2017); Belkin = Belkin, Hsu, Ma and Mandal (2019); Nak = Nakkiran et al. (2019); Hastie = Hastie, Montanari, Rosset and Tibshirani (2022); Wilson = Wilson et al. (2017); AV = Arthur and Vassilvitskii (2007); Grin = Grinsztajn, Oyallon and Varoquaux (2022); NW = Newey and West (1987); DM = Diebold and Mariano (1995); LdP = López de Prado, *Advances in Financial Machine Learning* ch. 7; CB = Casella and Berger; IEEE = IEEE 754 binary64 arithmetic. Papers were not reachable from the sandbox: every paper row rests on what the paper is known to say, never on an exact figure, and the list for a networked session is in the audit file.

| # | file | path | claim | verdict | basis |
|---|---|---|---|---|---|
| 1 | l1 | s0 prose, widget, hints, ex | Forward pass: h = (-1, 2.5), a = (0, 2.5), ŷ = -2.5, L = 6.125 | correct | derivation; num |
| 2 | l1 | s0 wrong, fb.byKey | Slips: a1 = -1 (no ReLU), ŷ = -4.5, L = 12.25 (no half) | correct | derivation: 2(-1) - 2.5 = -4.5; 3.5² = 12.25 |
| 3 | l1 | s1 prose | Each node multiplies the arriving gradient by its local derivative; the order never changes | correct | GBC 6.5 (reverse-mode chain rule) |
| 4 | l1 | s1 frames, widget, ex | Order: loss, output, last weights, activations, gate, first weights; last weights and activations interchangeable | correct | GBC 6.5.4; both need only ∂L/∂ŷ |
| 5 | l1 | s1 opt:dx | Starting from the first weights is wrong: they need every gradient to their right | correct | GBC 6.5 |
| 6 | l1 | s2 | ∂L/∂ŷ = ŷ - y = -3.5; the half cancels the 2; negative means raising ŷ lowers the loss | correct | derivation |
| 7 | l1 | s2 wrong | 3.5 (sign), -7 (no half) | correct | derivation |
| 8 | l1 | s3 | ∂L/∂w2 = δ a = (0, -8.75); a weight's local derivative is the activation it multiplies | correct | derivation; GBC 6.5 |
| 9 | l1 | s3 wrong, fb | (3.5, -8.75) used h; (-7, 3.5) is ∂L/∂a | correct | derivation |
| 10 | l1 | s3 ex | Unit 1 sent 0 forward, so its outgoing weight gets no gradient | correct | derivation |
| 11 | l1 | s4 | ∂L/∂a = (-7, 3.5); gate gives δ = (0, 3.5); ∂L/∂W1 = δ xᵀ = [[0,0],[3.5,7]], row i for unit i | correct | derivation; num |
| 12 | l1 | s4 wrong, fb | No gate: [[-7,-14],[3.5,7]]; transposed: [[0,3.5],[0,7]] | correct | derivation |
| 13 | l1 | s4 ex | The gate multiplies by 1 where h > 0 and by 0 where h < 0 | correct | ReLU derivative |
| 14 | l1 | s5 prose, key, hints | At h = 0 the ReLU has a corner; any slope in [0, 1] is a subgradient; choose 0 and say so | correct | Rockafellar, *Convex Analysis* §23 (subdifferential of max(0, z) at 0 is [0, 1]) |
| 15 | l1 | s5 opt:undef, half, one | Undefined does not stop training; 0.5 is valid but not usual; 1 confuses value with slope | correct | as row 14 |
| 16 | l1 | s5 hint step | Most libraries use 0 at the corner | correct | PyTorch and TensorFlow ReLU gradients return 0 at 0 |
| 17 | l1 | s5 ex | Exact zeros are rare in float arithmetic, so the choice almost never matters | correct | GBC 6.3.1 |
| 18 | l1 | s6 lines d1 to d4 | δ2 = ŷ - y; ∂L/∂a = W2ᵀδ2; δ1 = (W2ᵀδ2) ⊙ 1[h > 0]; ∂L/∂W1 = δ1 xᵀ | correct | GBC alg. 6.4; Bishop 5.3 |
| 19 | l1 | s6 opt:dx | x δ1ᵀ puts inputs on the rows; the gradient must have W1's shape | correct | derivation |
| 20 | l1 | s6 ex | W2ᵀδ2 = (-7, 3.5), gate (0, 3.5), outer product with x = (1, 2) | correct | derivation |
| 21 | l1 | s7 | Log loss on a logit: ∂L/∂ŷ = σ(ŷ) - y = σ(-2.5) - 1 = -0.9241 | correct | Bishop 4.3.2; num |
| 22 | l1 | s7 wrong | -3.5 (squared loss), 0.0759 (no y), 0.9241 (sign) | correct | derivation |
| 23 | l1 | s7 ex | Only ∂L/∂ŷ changes; ∂L/∂W1 rows 0 and (0.9241, 1.8483) | correct | derivation: -0.9241 × (-1) × (1, 2) |
| 24 | l1 | s8 solution, tests, mutants | `two_layer_grads` matches hand values and central differences; four mutants fail the test named | correct | grade-all --code: 0 failures |
| 25 | l1 | s8 ex | Central differences agree everywhere away from a ReLU corner | correct | sim S20 (corner case) |
| 26 | l1 | s8 fb.byKey | test-1 half; test-2 a not h; test-3 gate before outer product, units on rows | correct | matches mutants |
| 27 | l1 | s9 key, opts | tanh gate is 1 - a²; 1 - h² squares the input; a(1 - a) is the sigmoid's | correct | d/dh tanh h = 1 - tanh² h |
| 28 | l1 | s9 fb, ex | Every tanh unit passes some gradient; unit 1 would pass 1 - tanh²(-1) = 0.42 | correct | 1 - 0.7616² = 0.420 |
| 29 | l1 | summary | Fixed order; shut ReLU passes none; changing the loss changes only ∂L/∂ŷ | correct | rows 4, 13, 23 |
| 30 | l1 | q0 | Target -2.5 gives the zero matrix: every gradient carries the factor ŷ - y = 0 | correct | derivation |
| 31 | l1 | q1 | x = (2, 1): h = (1, 2), ŷ = 0, top-left entry -4 | correct | derivation: (0 - 1) × 2 × 2 |
| 32 | l1 | q2 | A backward pass costs a small constant multiple of a forward pass for every gradient; finite differences need a pass per parameter | correct | Baur and Strassen (1983); GBC 6.5.9 |
| 33 | l2 | s0 | Adam's first corrected step is lr × sign(g) for any g, give or take ε: all three move 0.001 | correct | KB alg. 1: m̂1 = g, v̂1 = g² |
| 34 | l2 | s0 opts | Plain GD is lr × g; Adam does not favour small gradients; the correction undoes the zero start | correct | KB §3 |
| 35 | l2 | s1 prose | m and v recursions from 0; factors 1/(1 - βᵗ) undo the zero start | correct | KB §3 |
| 36 | l2 | s1 widget, ex | At t = 1 the factor for v is 1000 (10 for m); by t = 40 m's is 1.015 and v's about 25 | correct | 1/(1 - 0.999⁴⁰) = 25.49 |
| 37 | l2 | s1 hints[0] | "Read the lower curve at t = 1" for the v factor | wrong | the v series (1000) is the upper curve; the lower curve reads 10, the slip `m-factor`. sim S4. Finding 2 |
| 38 | l2 | s2 | g = 100: m1 = 10, v1 = 10; corrected step 0.001; slips 0.1 (sgd), 0.0316 (m only) | correct | derivation |
| 39 | l2 | s2 ex | Same sum gives 0.001 for g = 1 and, to four places, for g = 10⁻⁴ | correct | 0.001 × 10⁻⁴/(10⁻⁴ + 10⁻⁸) = 0.00099990 |
| 40 | l2 | s3 prose | RMSProp has no bias correction | correct | Tieleman and Hinton (2012) lecture 6.5; KB §5 |
| 41 | l2 | s3 | Uncorrected first step is 0.1/√0.001 = 3.1623 times larger; first steps would overshoot | correct | KB §3; derivation |
| 42 | l2 | s3 wrong | 100 (no root); 0.1 (v only corrected) | correct | derivation |
| 43 | l2 | s4 | g = 1, -1: m2 = -0.01, v2 = 0.001999, |m̂2|/√v̂2 = 0.0526 | correct | derivation |
| 44 | l2 | s4 fb, ex | Only the first step is the full rate; Adam's ratio is a signal-to-noise ratio, so a sign-flipping gradient barely moves | correct | KB §2.1 |
| 45 | l2 | s5 | The step η m̂/√v̂ is invariant to the scale of g; one rate suits layers whose gradients differ by orders of magnitude | correct | KB §2.1; sim S1 |
| 46 | l2 | s5 opts | Momentum is proportional to g; larger gradients do not take smaller steps; the first step is exactly lr | correct | as row 45 |
| 47 | l2 | s6 | g = ε = 10⁻⁸: step 0.0005; ε is a floor under √v̂ and sets the step for tiny gradients; some models raise it | correct | derivation; KB alg. 1 |
| 48 | l2 | s7 prose | L2 adds λw to the gradient, so inside Adam it is divided by √v̂; AdamW decays the weight directly | correct | LH §2, alg. 2 |
| 49 | l2 | s7 key, opts | With L2 inside Adam, weights with large gradients are decayed least | correct | LH §2 |
| 50 | l2 | s7 ex | AdamW decays every weight by the same factor; SGD with momentum reported to generalise better on some vision tasks; a tuned schedule matters more | correct | LH; Wilson (hedged as reported) |
| 51 | l2 | s8 key | Save m, v and t with the weights | correct | derivation; sim S3 |
| 52 | l2 | s8 opt:reset | With fresh moments the first step is the full rate in every coordinate | correct | row 33; sim S3 |
| 53 | l2 | s8 opt:t1 | Warm m, v with t = 1: m × 10, √v × about 32, steps a third or less | correct | 10/√1000 = 0.316; sim S3 (ratio 0.317) |
| 54 | l2 | s9 lines, after rules | AdamW: averages from the loss gradient alone, correction, Adam step, decay on the weight; g + λw is L2 inside Adam | correct | LH alg. 2; the `after` rules leave the decay line free, so the PyTorch order (decay first) is also accepted |
| 55 | l2 | s9 ex | Every weight shrinks by the same factor 1 - ηλ | correct | LH alg. 2 |
| 56 | l2 | s10 solution, tests, mutants | `adam_first_step`: ε outside the root, sign kept, correction optional | correct | grade-all --code |
| 57 | l2 | summary | Scale-free step; correction; AdamW decouples decay | correct | rows 41, 45, 48 |
| 58 | l2 | q0 | w = 0.5, g = -3, lr 0.01: w becomes 0.51 | correct | derivation |
| 59 | l2 | q1 | Factor for v at t = 2 is 500.25; it nears 1 only after a few thousand steps | correct | 1/(1 - 0.999²); at t = 3000 it is 1.05 |
| 60 | l2 | q2 key | AdamW decays the weights directly, outside the gradient | correct | LH |
| 61 | l2 | q2 ex | AdamW subtracts ηλw "after the Adam step" | imprecise | LH alg. 2 applies both to w(t-1) in one line; PyTorch decays first. Finding 7 |
| 62 | l2 | q3 key, ex | For a vision model that tests a little worse under Adam, try tuned SGD with momentum; it stores one buffer instead of two | correct | Wilson (hedged "often"); momentum keeps one buffer, Adam two |
| 63 | l2 | q3 opts | ε = 0 removes the guard; early v̂ is noisy, hence warm-up; AMSGrad targets convergence (Reddi et al.), not the generalisation gap | correct | Reddi, Kale and Kumar (2018); Liu et al. (2020) on warm-up |
| 64 | l3 | s0 | Median test error: first U, peak 7.63 at p = n = 40, then falls to 0.0644 at 400 and 0.0646 at 2,000 | correct | num; sim S6 (same shape at n = 60) |
| 65 | l3 | s0 hints, opt:flat | Past 40 many fits interpolate; the pseudo-inverse picks the smallest norm, which gets smoother as p grows | correct | Belkin; Hastie §1 |
| 66 | l3 | s1 prose | At p = n the system has exactly one solution, through every noisy point | correct | F is square and almost surely invertible |
| 67 | l3 | s1 widget, ex | Median norm 10.14 at 40 against 1.166 at 10 (8.7 times); 0.341 at 400; large coefficients are the peak | correct | num; Hastie §3 |
| 68 | l3 | s2 | Peak is about 31 times the error at 10 features | correct | 7.63/0.249 |
| 69 | l3 | s3 | 0.0644/0.249 = 0.26 | correct | arithmetic |
| 70 | l3 | s3 ex | Gradient descent from zero ends at the smallest-norm solution with no explicit penalty | correct | sim S8; Hastie §2 |
| 71 | l3 | s4 | Noise sd 0.2: peak 8.43, floor 0.122; threshold stays at 40 | correct | num |
| 72 | l3 | s4 ex | With no label noise the peak is still about 2.5: the unrepresented part of the target is amplified too | correct | num; Hastie §5 (misspecification acts as noise) |
| 73 | l3 | s5 key, ex | The decomposition still holds; variance peaks at p = n and falls past it; parameter count is a poor measure of capacity for a smallest-norm fit | correct | sim S7; Hastie §1.1 |
| 74 | l3 | s5 hints[2] | "The trade-off still holds; what fails is variance rising with the parameter count" | imprecise | the decomposition holds; the monotone trade-off is what fails. Contradicts the key. Finding 5 |
| 75 | l3 | s5 opts | U is the left half; more parameters hurt near p = n; more data moves the threshold | correct | Nak §4 |
| 76 | l3 | s6 | Best ridge in hindsight: 0.105 at 40; a held-out choice from the same grid cannot do better; double descent is sharpest with no regularisation | correct | num (minimum per seed over the grid); Nakkiran et al. (2021), optimal regularisation |
| 77 | l3 | s6 opts | The peak comes from huge coefficients, which a penalty caps; ridge trades a little bias for a large cut in variance | correct | Hastie §5 |
| 78 | l3 | s7 prose | Belkin et al. (2019) named the second descent; Nakkiran et al. (2019) found it in deep nets, model-wise and epoch-wise; peak where the model can just interpolate (effective complexity about n) | correct | Belkin; Nak §2 (effective model complexity) |
| 79 | l3 | s7 opts, ex | Epoch-wise: test error rises then falls as one net trains longer; near the threshold more data can hurt | correct | Nak §5, §6 |
| 80 | l3 | s8 key | A 2,000-feature minimum-norm fit on 40 days of returns needs a learnable signal; daily out-of-sample R² is under 1 per cent | correct | Gu, Kelly and Xiu (2020) report monthly R² well under 1 per cent; daily is lower |
| 81 | l3 | s8 opts | 2,000 is far past the peak; a 40 by 2,000 pseudo-inverse is fast | correct | derivation |
| 82 | l3 | s9 solution, prelude, tests | `min_norm_test_error` with `np.linalg.pinv`; medians 0.249, 7.63, 0.0644; normal equations singular past p = n | correct | grade-all --code; num |
| 83 | l3 | s9 ex, summary.formula | The pseudo-inverse is the least-squares fit below the threshold and the smallest exact fit above | correct | Moore-Penrose: F⁺y is the minimum-norm least-squares solution |
| 84 | l3 | s10 | Fixed ridge 0.01: peak still at p = n, 0.471; a penalty of 0.001 leaves about 1.64; stronger penalty, flatter bump | correct | num |
| 85 | l3 | q0 | With 60 training points the peak is at 60 features | correct | sim S6 |
| 86 | l3 | q1 | Error is large at p = n because the one exact fit needs huge coefficients that amplify noise | correct | row 67 |
| 87 | l3 | q2 | 0.122/0.0646 = 1.9; noise part 0.0185 to 0.0763, "four times"; floor with no noise 0.0461 | correct | num (ratio 4.12; exactly 4 in expectation, medians are not additive) |
| 88 | l4 | s0 | Initial loss ln 65 = 4.1744 for near-uniform predictions; far from it means a bug | correct | -ln(1/V) |
| 89 | l4 | s0 wrong | 0.0154 (1/65), 1.8129 (log base 10) | correct | arithmetic |
| 90 | l4 | s1 | For independent standard normal entries sd(q·k) = √d (8 for d = 64); dividing by √d gives sd 1 so the softmax does not saturate | correct | Vas §3.2.1 footnote 4; sim S12 |
| 91 | l4 | s2 canvas row | "Xavier (tanh): weight variance 1 / fan-in" | imprecise | GB eq. 12 gives 2/(fan-in + fan-out); 1/fan-in is LeCun's rule (the fan-in variant). Finding 4 |
| 92 | l4 | s2 | He: variance 2/fan-in, sd 0.0625 for fan-in 512, because a ReLU keeps half the mean square of a symmetric input; keeps pre-activation variance steady | correct | He §2.2; sim S9 |
| 93 | l4 | s2 wrong | 0.0442 (1/fan-in), 0.0039 (variance) | correct | arithmetic |
| 94 | l4 | s3 | Inverted dropout p = 0.2: kept units × 1/0.8 = 1.25 in training, nothing at test | correct | Sri §4; sim S11 |
| 95 | l4 | s4 | Batch norm uses running averages at test time; layer norm stores nothing | correct | IS §3.1; Ba §3 |
| 96 | l4 | s5 | Dropout is off at test time; × 0.8 at test is the old non-inverted form; a fresh mask per example is an uncertainty method | correct | Sri §4; Gal and Ghahramani (2016) |
| 97 | l4 | s6 | Batch norm with a batch of one in a fully connected layer outputs β; ε prevents nan; no gradient reaches the input | correct | derivation; sim S10 |
| 98 | l4 | s7 | Correct reasons: loss ln V; √d; He doubles the variance. Wrong: layer norm needs running statistics; dropout scales by 1 - p at test | correct | rows 88 to 96 |
| 99 | l4 | s8 | First loss 9.7 for 65 classes: output weights too large (confidently wrong); not the learning rate (step 0 precedes any update); a leak cannot act before the first update | correct | derivation |
| 100 | l4 | s9 | Loss 0.03 on training and validation alike: a label leak, a missing causal mask, or a wrong reduction; a leak or missing mask needs some updates, a wrong reduction shows from step 0 | correct | derivation: 2.0/65 = 0.03 |
| 101 | l4 | s10 solution, tests | `sanity_checks`: ln V, stable mean cross-entropy, two-sided flag | correct | grade-all --code |
| 102 | l4 | summary, q0 to q3 | ln 27 = 3.2958; factor 2 at p = 0.5; √(2/128) = 0.125; sd 4 for d = 16 | correct | arithmetic |
| 103 | review-1 | i0 | x = (2, -1): h = (1, -4), ŷ = 3, entry (1,1) = 12 | correct | derivation |
| 104 | review-1 | i1 | tanh unit with a = 0.6 passes 0.64 | correct | 1 - 0.36 |
| 105 | review-1 | i2 | β1 = 0.8, β2 = 0.99: uncorrected first step is 2 times larger | correct | 0.2/√0.01 |
| 106 | review-1 | i3 | AdamW fixes large weights left by L2 inside Adam | correct | LH §2 |
| 107 | review-1 | i4, i5 | Peak at p = n = 250; a small fixed ridge keeps it in place but lower | correct | rows 64, 84 |
| 108 | review-1 | i6, i7 | ln 50,257 = 10.825; He sd for 2,048 inputs = 0.03125 | correct | arithmetic |
| 109 | homework-1 | i0 | `mlp_backward`: softmax minus one-hot over B, tanh gate 1 - h², column sums for biases | correct | grade-all --code; GBC 6.5 |
| 110 | homework-1 | i1 | `adamw_step`: decay lr × wd × param outside the ratio; first step lands 0.001 below L2 inside Adam | correct | LH alg. 2; grade-all --code |
| 111 | homework-1 | i2 | Spoken answer: graph, forward values, local derivatives, chain rule, sums at branches, cost | correct | GBC 6.5 |
| 112 | homework-1 | i3 | Constant gradient: every corrected step is exactly lr | correct | sim S2 |
| 113 | homework-1 | i4 | Log loss, y = 0: entry (2,2) = -0.1517 | correct | σ(-2.5) × (-1) × 2 |
| 114 | homework-1 | i5 model, rubric | Double descent in two minutes: U, peak at p = n with norms 1.17 to 10.1, minimum-norm past it, ridge caveat, signal caveat | correct | rows 64 to 80 |
| 115 | homework-1 | i6 model, rubric | Matrix derivation with tanh: δ2, δ2 a, (δ2 w2) ⊙ (1 - a²), δ1 xᵀ, biases δ2 and δ1 | correct | GBC alg. 6.4 |
| 116 | problems-1 | i0 p0 to p2 | Log loss 1.1369; ∂L/∂ŷ = 0.6792; entry 3.056 | correct | derivation |
| 117 | problems-1 | i0 p3, p4 | Adam: 0.49 after step 1; 0.4859 after step 2 (m̂2 = 0.9213, √v̂2 = 2.2732) | correct | derivation |
| 118 | problems-1 | i1 p0 to p2 | d_h = 36, sd 6; lower key gets σ(-6) = 0.002473 unscaled and σ(-1) = 0.2689 scaled | correct | derivation |
| 119 | problems-1 | i1 p3 | Gradient to the raw score is p(1 - p)/√d_h with the scale: ratio 13.3 | correct | 0.03277/0.002467 |
| 120 | problems-1 | i1 p4 | The scale keeps scores at unit sd so the softmax starts soft and passes gradient; not overflow, not cost, not variance 1/d_h | correct | Vas §3.2.1 |
| 121 | problems-1 | i2 p0 to p2 | Minimum-norm fit (1.2, 1.6), norm 2; two-day fit (-14/3, 6), norm 7.60; prediction -10.67 from noise 0.25 | correct | derivation |
| 122 | problems-1 | i2 p3 | Adam from zero does not head for the minimum-norm fit (first step (0.01, 0.01)); gradient descent does | correct | sim S5; Wilson §3 |
| 123 | l5 | s0 | exp(1000) overflows to inf; inf/inf is nan; e¹⁰⁰⁰ has 435 digits; float64 max about 1.8 × 10³⁰⁸ | correct | IEEE; 1000/ln 10 = 434.3 |
| 124 | l5 | s1, s7 | Softmax is unchanged by a constant shift; the row maximum is the safe shift; top entry 0.6652 | correct | Bishop 4.3.4; derivation |
| 125 | l5 | s2 | (1000, 1001, 1002): first entry 0.0900 | correct | e⁻²/1.5032 |
| 126 | l5 | s3 | log-sum-exp = m + log Σ e^(z - m) = 1002.4076; a smooth maximum | correct | GBC 4.1 |
| 127 | l5 | s4 | Cross-entropy = log-sum-exp minus target logit = 2.4076; never negative | correct | derivation |
| 128 | l5 | s5 | -log(softmax(z)[t]) on (0, 800) returns inf: e⁻⁸⁰⁰ is about 10⁻³⁴⁸, below the smallest float64 5 × 10⁻³²⁴; log-sum-exp gives 800 | correct | IEEE; sim S13 |
| 129 | l5 | s6 | Max-shift softmax: masked entry in a row with a finite maximum is exactly 0; an all -inf row is nan and needs a guard | correct | IEEE: -inf - (-inf) = nan |
| 130 | l5 | s7 opts, ex | Mean shift can overflow; batch maximum underflows low rows; with the row maximum the sum is at least 1 | correct | derivation |
| 131 | l5 | s8 | log(softmax) turns nan as logits grow: a probability underflows to 0, its log is -inf with slope 1/p infinite, and the backward pass multiplies 0 by infinity | correct | IEEE; sim S13 |
| 132 | l5 | s9, s10 code | `max_shift`, `log_sum_exp_rows` with each row's own maximum | correct | grade-all --code |
| 133 | l5 | s11 | float16 max 65,504; e^z overflows above ln 65,504 = 11.09; libraries run softmax in float32 under mixed precision | correct | IEEE binary16; PyTorch autocast op list |
| 134 | l5 | summary, q0 to q2 | log(2e⁻¹⁰⁰⁰) = -999.3069; (3, 1, 1) target 2: 2.2395; row not batch maximum | correct | arithmetic |
| 135 | l6 | s0 | Shapes: Q is T × d, scores T × T, output T × d | correct | Vas §3.2 |
| 136 | l6 | s1 | Order: project, split heads, scores over √d_h, mask above the diagonal, softmax, weights times V and merge, output projection | correct | Vas §3.2.2 |
| 137 | l6 | s1 canvas, s2 | Scores [[0.7071, 0], [0.7071, 1.4142]]; second row softmax (0.3302, 0.6698) | correct | derivation |
| 138 | l6 | s1 opt:ax, s5 key | Masking after the softmax leaves rows that do not sum to 1 and lets the future set the normaliser | correct | derivation |
| 139 | l6 | s3 | Mask where j > i: the strict upper triangle, six of sixteen; the diagonal stays so no row is fully masked | correct | derivation |
| 140 | l6 | s4 | Each head divides by √d_h: √8 = 2.8284 for d = 64, 8 heads; √64 would flatten the weights | correct | Vas §3.2.2 |
| 141 | l6 | s5 ex | Renormalising after zeroing "would also work, but masking first is the norm: it avoids exponentiating scores that are thrown away" | imprecise | equal in exact arithmetic, but not in floats: a large future score underflows the kept weights and the renormalisation is 0/0. sim S14. Finding 6 |
| 142 | l6 | s6 | T = 1: the weight is 1 whatever the score | correct | e^s/e^s |
| 143 | l6 | s7 | Attention costs O(T²d) time and O(T²) memory per head; doubling T multiplies the score cost by 4 | correct | Vas table 1 |
| 144 | l6 | s8 | KV cache: project only the new token, append key and value; step t costs O(t d), not O(t² d) | correct | derivation |
| 145 | l6 | s9, s10 code | `mi_split_heads` by reshape (T, h, d_h) then transpose; `mi_causal_mask` with -inf strictly above the diagonal | correct | grade-all --code |
| 146 | l6 | s11 | Batched scores are (B, h, T, T) with one (T, T) mask broadcast; a (BT, BT) matrix needs a block mask and B times the work | correct | derivation |
| 147 | l6 | q0 to q2 | 2/4 = 0.5; 45 masked entries for T = 10; √(512/8) = 8 | correct | arithmetic |
| 148 | l7 | s0 | Assignment to (0,0) and (0,1): labels 0, 1, 0, 1, 1, 1 | correct | squared distances |
| 149 | l7 | s1 | Assign, update, stop when no label changes: three passes, two updates | correct | Lloyd (1982); derivation |
| 150 | l7 | s2 widget | New centre of cluster 1 has y = 17/4 = 4.25; centre (4, 4.25) | correct | derivation |
| 151 | l7 | s2 ex | "The centre is (20/4, 17/4) = (4, 4.25)" | wrong | x-coordinates 0 + 5 + 5 + 6 = 16, and 20/4 = 5. sim S17. Finding 3 |
| 152 | l7 | s3 | Final centres (1/3, 1/3), (16/3, 16/3); inertia 8/3 | correct | derivation |
| 153 | l7 | s4 | Stop on unchanged labels, an exact fixed point; inertia never rises with exact means and nearest assignment | correct | Bishop 9.1; sim S15 |
| 154 | l7 | s5 | Empty cluster keeps its old centre; the run ends at (5, 5) and (0, 0) | correct | derivation |
| 155 | l7 | s6 | k-means++ picks each new centre with probability proportional to D(x)²; expected inertia within a log factor of the best; not the global minimum | correct | AV thm 1.1 |
| 156 | l7 | s6 opt:faster, ex | k-means++ needs fewer passes and lands lower; it spreads the starts | correct | AV §6 (empirical); sim S16 |
| 157 | l7 | s7 | For series standardised with the sd over T, squared distance is 2T(1 - ρ) = 200; k-means then groups by correlation | correct | sim S18; within-cluster sum of squares equals the pairwise sum over 2|C| |
| 158 | l7 | s8, s9 code | `assign_nearest` (argmin, ties low), `update_centres` (copy, empty keeps old) | correct | grade-all --code |
| 159 | l7 | s10 | The broadcast difference array holds n k d numbers; expanding the square needs only n × k | correct | derivation |
| 160 | l7 | q0 to q2 | Mean y = 4; ties go low; unchanged labels mean the centres never change again, a local fixed point | correct | Bishop 9.1 |
| 161 | l8 | s0 | Gradients have the shape of their arrays: 2 × 3, 2 × 2, 1 × 3 | correct | GBC 6.5 |
| 162 | l8 | s1 | dW = Xᵀ dZ; dX = dZ Wᵀ; db = column sums | correct | GBC 6.5.6 |
| 163 | l8 | s2 | dX = [[-1, 2], [-1, -1]]; dW = [[-2, 3, 2], [3, -1, 4]]; db = (0, 1, 2) | correct | derivation |
| 164 | l8 | s3 | With the ReLU and gradient 0 at Z = 0: dZ = [[1,0,0],[-1,0,0]], dX = [[1,2],[-1,-2]], dW = [[-2,0,0],[3,0,0]], db = 0 | correct | derivation |
| 165 | l8 | s4, q1 | At a kink the central difference averages the one-sided slopes: -1.5, against -2 or -1 by convention, for every step | correct | sim S20 |
| 166 | l8 | s5 | `dZ @ X.T` fails for (2 × 3)(2 × 2); when it runs it is B × B; silently wrong when batch equals both widths | correct | shape algebra |
| 167 | l8 | s6 | Layer-norm backward: dβ, dγ, dx̂ = dy ⊙ γ, dx = (1/σ)(dx̂ - mean(dx̂) - x̂ ⊙ mean(dx̂ ⊙ x̂)); each row of dx sums to 0 | correct | derivation; sim S19 |
| 168 | l8 | s7, s8 code | `relu_gate` strict; `mi_grad_check` central, on a float copy | correct | grade-all --code |
| 169 | l8 | s8 ex, how | Central difference error is of order ε², one-sided of order ε; e^(5x) at ε = 10⁻⁴ is off by 1 part in 4,000 one-sided | correct | Taylor: (ε/2) f''/f' = 2.5 × 10⁻⁴ |
| 170 | l8 | s9 | Test in float64, away from kinks, central differences, relative error below about 10⁻⁶; float32 with step 10⁻⁸ is noise | correct | float32 has about 7 digits |
| 171 | l8 | s10 | SiLU: dy/dx = σ(x)(1 + x(1 - σ(x))) = 1.0908 at x = 2 | correct | product rule |
| 172 | l8 | s11 | Plan: 20 minutes each, 20 to test | correct | advice, no claim to test |
| 173 | l8 | q0, q2 | db = 3; a layer-norm dx row summing to 0.5 is a bug whatever γ is | correct | row 167 |
| 174 | review-2 | i0 to i7 | 0.75; ln 4; √16 = 4; 4 masked entries; y = 3; label test with a guard; dW entry 3; rerun in float64 | correct | arithmetic; rows 153, 162, 170 |
| 175 | homework-2 | i0, i1 code | `mlp_train_step`, `top_k_attention_weights` | correct | grade-all --code |
| 176 | homework-2 | i2 | Plan: shapes, edge cases, forward code, hand case, edge cases, cost | correct | advice |
| 177 | homework-2 | i3 | Layer norm of (1, 2, 4) with the variance over N: entry 4 normalises to 1.3363 | correct | Ba eq. 3; (5/3)/√(14/9) |
| 178 | homework-2 | i4 | 2048² × 1024 = 4.29 billion multiply-adds | correct | arithmetic |
| 179 | homework-2 | i5 model | Session note | correct | advice |
| 180 | problems-2 | i0 p0 to p2 | Weights (0.70538, 0.03512, 0.25950); output 1.4136; ∂o/∂s3 = w3(v3 - o)/2 = 0.2058 | correct | softmax Jacobian |
| 181 | problems-2 | i0 p3, p4 | Relative error 0.50 means a factor of 2: the dropped 1/√d_h; dropping -o would give 0.47 | correct | arithmetic |
| 182 | problems-2 | i1 p0 to p2 | 1-D k-means: centre 16.6; 4 passes; inertia 56/3 | correct | derivation |
| 183 | problems-2 | i1 p3, p4 | exp(-1681) and exp(-2272) underflow (below about e⁻⁷⁴⁵), 0/0 is nan; shifted, ln r0 = -591.11 | correct | IEEE; smallest subnormal 4.9 × 10⁻³²⁴ = e^(-744.4) |
| 184 | problems-2 | i2 p0 to p3 | Loss 0.9486; ∂L/∂Z entry -0.375; dW entry -1.400; db 0.35 | correct | derivation |
| 185 | problems-2 | i2 p4 | No gradient reaches the logits through the max shift: the path carries -Σ(p - y) = 0 | correct | shift invariance |
| 186 | drills | mi-row-softmax, mi-cross-entropy-logits | Definitions, notes and planted slips | correct | planted-check: 0 failures |
| 187 | drills | mi-kmeans-fixed-start | First k points start; ties low; empty keeps centre; stop on unchanged labels; inertia to returned centres | correct | planted-check |
| 188 | drills | mi-layernorm-backward | dx formula with variance over N; row sums 0 | correct | sim S19; planted-check |
| 189 | drills | mi-linear-relu-backward | dZ = dout ⊙ 1[Z > 0]; dx, dW, db | correct | planted-check |
| 190 | drills | mi-causal-attention | Heads as consecutive column blocks; scale √d_h; additive -inf mask; merge; Wo | correct | planted-check |
| 191 | l9 | s0 | Ask first: target and loss, data size, the current score against a baseline, how the two are compared | correct | research practice; no claim to test |
| 192 | l9 | s1 prose | Grinsztajn et al. (2022): on medium-sized tabular data trees usually win | correct | Grin abstract (about 10,000 samples) |
| 193 | l9 | s1 | Boosting 0.0386 is 0.94 of the oracle 0.0411; no model beats the oracle on average | correct | num; the oracle is the conditional mean |
| 194 | l9 | s2 | Frame: target and out-of-sample R², baselines, paired test on the same split, condition; not training R² | correct | DM |
| 195 | l9 | s3 | Trees add 0.0155 over ridge; the network 0.0051 | correct | arithmetic |
| 196 | l9 | s4 | Pre-state the bar: paired test over days, |t| > 2, two seeds | correct | CB 8.3 (pre-specified test) |
| 197 | l9 | s5 | Universal approximation says the function exists, not that training finds it; trees win on irregular targets with uninformative features | correct | Hornik (1991); Grin §5 |
| 198 | l9 | s6 | 20 × 200 panel: boosting -0.029, network 0.0236, ridge 0.0222; below 10,000 rows scikit-learn's boosting runs all 200 rounds, on the main panel early stopping halts sooner | correct | sim S33 (200 rounds on 2,800 rows; 54 to 110 on 35,000); scikit-learn `early_stopping='auto'` |
| 199 | l9 | s6 opts | Negative out-of-sample R² means worse than the test mean, not a bug; ridge does as well as the network | correct | definition |
| 200 | l9 | s7 | A smooth signal along a combination of all features favours the network; a jump on one feature or many noise features favour trees | correct | Grin §5.2 to 5.4 |
| 201 | l9 | s8 | After twenty variants on the test period, insist on a fresh period with rules written down first | correct | White (2000), data snooping |
| 202 | l9 | s9 code, ex | R² = 1 - SSE/SST about the test mean; day sums give the same ratio because every day has 100 stocks; papers often use 0 or the training mean | correct | Gu, Kelly and Xiu (2020) eq. 19; Campbell and Thompson (2008); grade-all --code |
| 203 | l9 | s10 | Yes needs a paired win on fresh data and two seeds, an interval clear of 0, and a gain after costs | correct | DM |
| 204 | l9 | q0 to q2 | R² = -0.05; uninformative features favour trees; gain left 0.0027 | correct | Grin §5.3 |
| 205 | l10 | s0 | Two numbers cannot say; both models share most of the noise, and daily differences cancel it | correct | CB 8.3; sim S23 |
| 206 | l10 | s1 | Boosting has the lower error on 104 of 150 days (0.69) | correct | sim S22 |
| 207 | l10 | s2 | SE = 0.0964/√150 = 0.0079; days are independent in this generator, so the plain SE is right; with an h-day target use Newey-West with at least h - 1 lags | correct | DM §1; NW; sim S25 |
| 208 | l10 | s3, s4 | t = 5.26 and 5.53; positive means the network's errors are larger | correct | sim S21 block; num |
| 209 | l10 | s4 prose | A second seed redraws the whole panel, a new market real data never offers | correct | by construction of `panel` |
| 210 | l10 | s5 key | Unequal budgets (50 against 5) and pooled rows both flatter the network | correct | sim S24 |
| 211 | l10 | s5 ex | "15,000 rows hold about 150 independent pieces of evidence" | imprecise | effective size is N/(1 + (m - 1)ρ): between 150 and 15,000. sim S24. Finding 9 |
| 212 | l10 | s5 ex | This generator draws each stock-day separately, so a pooled test would be valid here | correct | `panel`: noise is independent across stocks and days |
| 213 | l10 | s6 | The gap 0.0104 is a quarter of the oracle's R² | correct | arithmetic |
| 214 | l10 | s7 | 95% interval 0.04139 ± 1.976 × 0.00787 = (0.0258, 0.0569); clear of 0 settles the sign, not that it pays or holds every day | correct | CB 9.2; t(0.975, 149) = 1.976 |
| 215 | l10 | s8 | Two signals on the same days: pair by day; a two-sample test loses power; Newey-West if autocorrelated | correct | sim S23 |
| 216 | l10 | s9 code | `paired_day_test` with ddof = 1 | correct | grade-all --code |
| 217 | l10 | s10 | Purged split: an h-day label needs h - 1 purged days; the one-day target needs none | correct | LdP 7.4.1; derivation: train label at t overlaps test labels from t = n - n_test - (h - 1) |
| 218 | l10 | s11 | After costs: rerun the paired test on daily net P&L | correct | practice |
| 219 | l10 | q0 to q2 | t = 2; days are the independent unit in real data; 346 training days | correct | rows 207, 217 |
| 220 | l10 | q3 | Overlapping 5-day forecasts: Newey-West with at least 4 lags; the plain SE is too small; on world B seed 1 five lags move t from -1.91 to -2.43 | correct | sim S21, S25 |
| 221 | l11 | s0 key | World B (smooth, oblique) favours the network; a threshold on one feature is a tree split | correct | Grin §5.4 (rotation); 12-seed run: network above boosting on 11 |
| 222 | l11 | s0 ex | "World A is two thresholds on two of eight features" | imprecise | `panel` uses three thresholds (0.8 on feature 1; -0.8 and 0.5 on feature 2) and four signal levels. sim S34. Finding 8 |
| 223 | l11 | s1, s2 | World B: network leads by 0.0055 and 0.0027; t = -3.45 on seed 0 | correct | num; sim S21 block |
| 224 | l11 | s3, s4 | Seed 1 t = -1.91: same direction, not significant alone; one seed is not a rule | correct | CB 8.3 |
| 225 | l11 | s5, q2 | Ridge beats the trees by 0.0023 on seed 1: much of the signal is near linear in u | correct | num (an edge case: ridge wins on 2 of 12 seeds in my run) |
| 226 | l11 | s6 | Networks: smooth oblique signals, shared structure, text. Trees: thresholds, useless features, heavy-tailed or oddly scaled features, since a tree uses only the order of a feature | correct | Grin §5; trees are invariant to monotone feature transforms (Hastie, Tibshirani and Friedman, ESL 10.7) |
| 227 | l11 | s7 | Try the network on the headlines with one shared model; trees need hand-made text features | correct | practice |
| 228 | l11 | s8 code, ex | `small_panel_compare`; MLP early stopping holds out a shuffled tenth, as boosting does above 10,000 rows | correct | scikit-learn docs (`validation_fraction=0.1`); grade-all --code |
| 229 | l11 | s9 opt:rot | Rotated features help the trees on world B | correct | sim S31 (+0.0013, 7 of 8 seeds) |
| 230 | l11 | s9 opt:depth (keyed correct), hints, ex | "Allow deeper trees or more rounds, with early stopping" makes the trees catch up; "more depth gives finer steps" | wrong | sim S30: 63 leaves lower test R² on 7 of 8 seeds; extra rounds change nothing because early stopping already halts before 200. Contradicts problems-3 i1 p4 opt:deeper. Finding 1 |
| 231 | l11 | s9 opt:lin (keyed correct) | "Start boosting from a linear model, or add one as a base learner" | imprecise | sim S32: boosting a ridge fit's residuals gives no gain (+0.0004, 4 of 8); the ridge prediction as a feature gives +0.0043 on 8 of 8. Finding 11 |
| 232 | l11 | s9 opt:drop, fewer | Dropping half the features removes signal; fewer, shallower trees make the staircase coarser | correct | 12-seed run: -0.0057 for 50 rounds of 4 leaves |
| 233 | l11 | summary, q0, q1 | A decile step suits trees; one of two seeds clears |t| > 2 | correct | rows 221, 224 |
| 234 | l12 | s0, s5, s7, s9 | Frame first; conclusion after evidence; the structure fits any A or B; lead the note with the recommendation | correct | practice |
| 235 | l12 | s1 | |t| > 2 in 3 of 4 runs | correct | 5.26, 5.53, -3.45, -1.91 |
| 236 | l12 | s2 | A regime found after looking is a forking path: pre-state it and test on fresh days | correct | Gelman and Loken (2013) |
| 237 | l12 | s3 widget | k ≥ (2 × 0.004/0.003)² = 7.11, so 8 seeds; the bar with 8 seeds is 2.36 | correct | arithmetic; t(0.975, 7) = 2.365 |
| 238 | l12 | s3 ex, summary.formula | The rule k ≥ (2s/ḡ)² as the answer to "how many seeds would you run" | imprecise | it plans for an expected t at the bar: about 50% power. sim S28. Finding 10 |
| 239 | l12 | s3 ex | Training seeds measure only the model's own randomness on one period; holding up needs fresh periods | correct | Bouthillier et al. (2021) |
| 240 | l12 | s4, s6 | Shadow, live paired comparison, small capital with a stop rule, scale with a fallback; a tie keeps the incumbent | correct | practice |
| 241 | l12 | s8 prose | Chip Huyen's *Introduction to Machine Learning Interviews* is free online | unverified | site not reachable from the sandbox; for a networked session |
| 242 | l12 | s8 | Linear factor model as incumbent, ridge baseline, paired test over days on a purged split; Newey-West for a multi-day horizon | correct | rows 207, 217 |
| 243 | l12 | q0 to q2 | Comparison design follows the candidate; 9 seeds for mean 0.002, sd 0.003; t = -0.7 keeps the trees | correct | arithmetic |
| 244 | review-3 | i0 to i7 | R² = -0.03; 0.2 of the oracle; t = 1.5; no change; 290 training days; smooth oblique suits a network or ridge; equal budgets; shadow first | correct | rows 199, 207, 217 |
| 245 | homework-3 | i0 code | `case_report`: verdicts boosting, boosting, network, no change | correct | grade-all --code |
| 246 | homework-3 | i1 p0 | Test 1 stops at 2 seeds with t = 11; the 5% bar for 2 seeds is 12.7 | correct | t(0.975, 1) = 12.706 |
| 247 | homework-3 | i1 p1 | Stopping at the first |t| ≥ 2 decides in about 44% of runs of up to 8 seeds with no gap; per-k quantiles about 18%; fix k in advance | correct | sim S27 (0.439, 0.178); Armitage, McPherson and Rowe (1969) |
| 248 | homework-3 | i1 p1 opt:more | With no true gap an unlimited run crosses 2 sooner or later | correct | law of the iterated logarithm |
| 249 | homework-3 | i2 | Case order with a number at each step; tuning on the test period destroys the test | correct | practice |
| 250 | homework-3 | i3 | Upper end -0.0233 + 1.976 × 0.0068 = -0.0099; interval (-0.0367, -0.0099) | correct | arithmetic |
| 251 | homework-3 | i4 | 0.0259/0.0314 = 0.82 | correct | arithmetic |
| 252 | homework-3 | i5 model | Note: keep the trees, shadow the network, evidence from both worlds, condition, next step | correct | consistent with rows 208, 223 |
| 253 | problems-3 | i0 p0, p1 | 741 training days; plain t = -2.57 | correct | arithmetic |
| 254 | problems-3 | i0 p2, p3 | Bartlett-weighted factor 6.7 on the variance, 2.59 on the SE; Newey-West t = -0.99 | correct | NW eq. 5; sim S26 |
| 255 | problems-3 | i0 p4 | Keep boosting; at least h - 1 = 9 lags; the full factor for these autocorrelations is √h = 3.2 | correct | 1 + 2 Σ(1 - k/10) = 10; sim S26 |
| 256 | problems-3 | i1 p0 to p2 | Oracle R² 0.0506; stump 0.0380; share 0.75 | correct | Var(U[-1,1]) = 1/3 |
| 257 | problems-3 | i1 p3 | m equal leaves keep 1 - 1/m² of a line's variance; 10 leaves for 99% | correct | sim S29 |
| 258 | problems-3 | i1 p4 | Ridge is the baseline to beat on a near-linear signal; deep trees fit noise first on a noisy panel | correct | sim S30 (the same fact l11 s9 contradicts) |
| 259 | problems-3 | i2 p0 to p2 | sd 0.00165; t = 1.90; 6 seeds by the rule | correct | arithmetic |
| 260 | problems-3 | i2 p3 | With the bar t(0.975, k - 1), the smallest k is 8 | correct | 2.447 × 1.1786 squared is 8.32; 2.365 × 1.1786 squared is 7.77 |
| 261 | problems-3 | i2 p4 | Eight training seeds show the gap beats seed noise on this period; fresh periods test whether it holds | correct | Bouthillier et al. (2021) |

## Counts

261 rows: 249 correct, 3 wrong (rows 37, 151, 230), 8 imprecise (rows 61, 74, 91, 141, 211, 222, 231, 238), 0 misleading, 1 unverified (row 241, a web claim; site not reachable).

A row bundles a screen's hints and feedback lines with its key where they restate the same step; a line that states a rule or reasoning of its own has its own row (for example rows 16, 37, 74, 141, 211). Arithmetic on screen is covered by the three number scripts, which pass strict; rows marked `num` were rechecked by hand or by the sim named.
