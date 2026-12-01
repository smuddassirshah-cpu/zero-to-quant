# Claim ledger: interp L1 to L4 (concept audit, blind, round 1)

Scope: `app/content/courses/interp/` l1 to l16, review-1 to review-4, homework-1 to homework-4, problems-1 to problems-4, `course.json`, and the data files `app/content/data/ai/interp-induction-2l.json`, `interp-toy-sparsity.json`, `interp-sae-pentagon.json` and `interp_ops_l1.py` to `interp_ops_l4.py` (with `gpt_ops_l2.py` and the `gpt-w2-*.json` weights they read), at commit 5a69570. Stage 3 (topic 3.6), so the full ledger: one row per definition, result, method step, convention, always/never/every/only claim, interpretation of a statistic, causal claim, code-behaviour claim, and the reasoning in each explain, why, hint and feedback line. Lines on one screen that state the same step share a row. Verdicts: correct, wrong, imprecise, misleading, unverified.

Paths are JSON paths inside the named file; `s3` is `screens[3]`, `q1` `quiz[1]`, `i4` `items[4]`, `p2` `parts[2]`, `o` `widget.options`, `w` `widget.wrong`, `fb` `feedback`, `ex` `explain`, `h` `hints`, `mut` `widget.mutants`, `sum` `summary`. `sim: <name>` points at a check in `docs/reports/interp-concepts.py` (46 checks, 7 notes, exit 0). `grade` means `node tools/grade-all.mjs --file <file> --code --strict-feedback --jobs 1 --local-cdn <pkgs>` (solution passes every hidden test, starter fails, every mutant fails at the test its feedback line names): 37 code widgets in 20 files, 0 failures. `num` means the level's number script, run strict through the runner (4 of 4 pass). `F<n>` is finding n of `docs/reviews/audit-interp-1-4.md`.

Sources: GBC = Goodfellow, Bengio and Courville, *Deep Learning*; PRML = Bishop, *Pattern Recognition and Machine Learning*; BB = Bishop and Bishop, *Deep Learning*; Murphy = *Probabilistic Machine Learning: An Introduction*; C&T = Cover and Thomas; Ba16 = Ba, Kiros and Hinton (2016), layer normalisation; V17 = Vaswani et al. (2017); E21 = Elhage et al. (2021), *A Mathematical Framework for Transformer Circuits*; O22 = Olsson et al. (2022), *In-context Learning and Induction Heads*; E22 = Elhage et al. (2022), *Toy Models of Superposition*; B23 = Bricken et al. (2023), *Towards Monosemanticity*; T24 = Templeton et al. (2024), *Scaling Monosemanticity*; A25 = Ameisen et al. (2025), *Circuit Tracing*; L25 = Lindsey et al. (2025), *On the Biology of a Large Language Model*; Bel23 = Belrose et al. (2023), tuned lens; W22 = Wang et al. (2022), IOI; M22 = Meng et al. (2022), ROME; HN24 = Heimersheim and Nanda (2024), *How to use and interpret activation patching*. "Paper not reachable" marks a claim that rests on a paper's own wording or figure: the sandbox reaches neither arXiv nor transformer-circuits.pub, so the row is `unverified`, never a pass; where the auditor's recollection of the paper agrees, the row says "recollection agrees".

## Level 1: the residual stream and the logit lens

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | s0 key, h, fb, ex | Each part adds its write; after the head (1, 1, 0), after the MLP (0, 1, -1); no step overwrites | correct | deriv: vector sums; BB 12.1 (residual connections) |
| l1 | s0 w replaced | Writing the MLP's own -1 in c0 treats the write as a replacement | correct | deriv |
| l1 | s1 prose, o, ex | Bars are write norms of the 14 parts; the MLPs write the longest vectors in all three views | correct | num; sim: L1:stream-sum (the 14 parts) |
| l1 | s2 prose | Residual stream is the running sum x_L = x_0 + sum of block writes; nothing is overwritten, so the final stream is the embedding plus every write | correct | E21 "residual stream"; deriv from the pre-norm block of gpt_ops_l2; sim: L1:stream-sum |
| l1 | s2 key, w, ex | 2 + 2 x 6 = 14 terms with token and position apart, 4 heads, an output bias and an MLP per block | correct | deriv; sim: L1:stream-sum |
| l1 | s3 prose, key, ex | z W_O splits exactly into one write per head: head h's slice of z times its rows of W_O | correct | deriv: block matrix product (rows convention x @ W); E21 "attention heads are independent and additive" |
| l1 | s3 w col | Multiplying by a column of W_O is the slip | correct | deriv |
| l1 | s4 code, mut, fb | split_head_writes: slice of the last axis, same rows of W_O; sum equals z @ W_O to 1e-9; three mutants | correct | grade |
| l1 | s5 code, mut, fb, ex | stream_parts lists tok, pos, then per block 4 heads, bias, MLP; the 14 add to h1.post exactly | correct | grade; sim: L1:stream-sum |
| l1 | s6 key, o, fb, ex | A block adds to the stream and never replaces it; heads write too | correct | deriv; BB 12.1 |
| l1 | s7 prose | A layer norm subtracts the mean and divides by the standard deviation (population sd over the vector's entries) | correct | Ba16 eq. 3; gpt_ops_l2._ln |
| l1 | s7 key, o, h, fb | LN of (1, 2, 0) is (0, 1.225, -1.225); the parts' norms add to (0.707, 0.707, -1.414) | correct | sim: L1:ln-not-additive |
| l1 | s7 ex; q3; sum2 | Centring is linear, the divisor depends on the whole stream, so a layer norm cannot be pushed through the sum unless the divisor is frozen | correct | sim: L1:ln-never-additive-random (0 of 20,000) |
| l1 | s8 prose, o, ex | A part whose write is near zero adds nothing to the stream at that position; L1H3 writes 0.033 there against a mean 0.233 | correct | num |
| l1 | s8 o L1bias | The bias adds the same vector at every position | correct | deriv: proj_b is a constant vector |
| l1 | s9 prose | Every part reads every earlier write; E21 call this the residual stream view and then expand it into paths | unverified | paper not reachable (E21); recollection agrees |
| l1 | s9 key, w, fb, ex | Block 1's MLP can read 13 of the 14 terms: 2 + 6 + 5 | correct | deriv from the pre-norm block: the MLP reads the stream after its block's attention write |
| l1 | s10 key, o, fb, ex | Print each part's write norm at the failing position first; a weight's size is not a write; an average hides one position | correct | method claim, hedged by "later lessons ask what each write says"; consistent with l3 |
| l1 | q0 to q2 | (2, -1); 14 terms for 3 blocks of 2 heads; head 2 writes (0, -3) | correct | deriv |
| l1 | q3 o b, c, d | The gain is a fixed vector applied after; a layer norm keeps the width; signs do not matter | correct | Ba16 |
| l2 | s0 key, h, fb, ex | Logits are the stream times W_U; a token's logit uses its column; (2, 1, 0) then (-1, 2, 1) | correct | deriv |
| l2 | s1 prose, key, o, ex | Lens after each stage on the tiny GPT; block 0's MLP adds most on the mean (0.109 to 0.282); one position can mislead | correct | num; sim: L1:lens-curve |
| l2 | s2 prose | Reading the stream after any stage with the model's own final norm and head is the logit lens (nostalgebraist, 2020) | unverified | paper not reachable (a 2020 forum post); recollection agrees |
| l2 | s2 key, w, ex | Softmax of (-1, 2, 1) gives B 0.7054; 0.1142, 0.2447, 0.7054 across stages | correct | deriv: 1/(1 + e^-3 + e^-1); GBC 6.2.2.3 |
| l2 | s3 key, o, ex | Lens first puts N on top after block 1's MLP | correct | num |
| l2 | s4 code, mut, fb, ex | lens_logits: LN with eps 1e-5 inside the root, gain, bias, head and head bias; on the final residual it is the model's logits | correct | grade; sim: L1:lens-last-is-model |
| l2 | s5 code, mut, fb, ex | lens_curve gives 0.1027, 0.2815, 0.355; the last entry is the model's own mean chance | correct | grade; sim: L1:lens-curve |
| l2 | s6 prose, key, o, fb | Without the final norm a short early stream gives nearly flat chances; lengths 1.24, 3.68, 6.20; 0.103 falls to 0.023 | correct | sim: L1:no-norm-lens |
| l2 | s6 h2 | Small logits give chances near 1/65 for every character | correct | sim note L1:no-norm-flatness: perplexity 60.9 of 65 |
| l2 | s6 ex; q2; sum2 | The head alone turns length into confidence; the head is trained on normed streams only, so the lens must include the norm | correct | deriv: logits scale with the residual's length when the divisor is dropped; gpt_ops_l2 forward pass |
| l2 | s7 prose | With a tied head (W_U = W_E^T) a stream that is mostly one token's embedding scores that token highest | correct | deriv: e_i . e_i = norm squared; sim note L1:tied-head (0.954 of tokens on this embedding), hedged "mostly" |
| l2 | s7 key, o, fb, ex | After the embedding the untied lens reads a bigram-like guess: 0.1027, 6.7 times uniform, the input itself 3.3% of the time | correct | num; deriv: the stream holds only the current character and position |
| l2 | s8 prose, key, ex | Early streams are not built to be read by the final head; the tuned lens (Bel23) trains one affine map per layer, then the model's own norm and head | unverified | paper not reachable (Bel23); recollection agrees |
| l2 | s8 o patch | The tuned lens is still a reading, not an intervention | correct | definition: no activation is changed |
| l2 | s9 key, o, fb, ex | A flat lens curve says the readable prediction forms late; it cannot say early layers are idle or what caused the answer | correct | method claim; consistent with l3 s7 (direct against total effect) |
| l2 | q0, q1, q3 | (0, 2); 1/(2e + 1) = 0.155; 0.1027 x 65 = 6.68 | correct | deriv |
| l2 | q2 o b, c, d | Softmax makes chances add to 1 with or without the norm; the norm removes nothing by name | correct | deriv |
| l3 | s0 key, fb, ex | B's logit is a sum of one dot product per write: 0, 1, 1, total 2 | correct | deriv: linearity of the dot product |
| l3 | s1 key, o, ex | After BUCKINGHA block 1's MLP gives 2.58 to M minus S, L0H3 1.75, block 0's MLP -1.41; parts push either way | correct | num; sim: L1:dla-exact |
| l3 | s2 prose, key, ex; q2; sum0 | DLA freezes the final norm's divisor at this run's value and centres each part; the parts then add exactly to the logit difference less a bias term from beta and b_U; 2.8341 - 0.0697 = 2.7644 | correct | deriv; sim: L1:dla-exact (to 1e-9) |
| l3 | s3 key, w, ex | B minus A direction (-2, 1, -2): -2, 1, 4, total 3 | correct | deriv |
| l3 | s4 code, mut, fb, ex | direct_attribution; per-part divisors break the sum | correct | grade; sim: L1:dla-per-part-breaks |
| l3 | s5 key, o, fb, ex; q3; sum1 | Adding the same amount to every logit changes no chance, so only differences carry evidence; L0H0 lifts M by 1.45 and S by 2.32, net -0.87 | correct | sim: L1:softmax-shift; num |
| l3 | s6 code, mut, fb, ex | top_writers ranks by signed value, ties by name | correct | grade |
| l3 | s7 key, o, fb | L0H2's direct -0.21 against a fall of 2.05 when zeroed: its effect flows through later parts that direct attribution does not count; the split itself is exact | correct | sim: L1:direct-is-not-total |
| l3 | s7 ex | "L1H0 shows the reverse: direct -0.82, but zeroing it moves the difference by only -0.06" | imprecise | sim: L1:l1h0-reverse: zeroing L1H0 raises M minus S by 0.06 (the table's fall is -0.06); as written the sign reads as a fall. F6 |
| l3 | s7 ex | Removing a write also changes block 1's MLP and the final norm's divisor, which direct attribution holds fixed | correct | deriv; sim: L1:frozen-divisor-problem |
| l3 | s8 prose, key, o, ex; sum2 | DLA counts each part's path straight to the head and nothing through later parts; the biases are kept as a separate term | correct | E21 "direct path"; deriv |
| l3 | s9 key, o, fb | A share that adds up is a direct push on one day, not a removal effect, a frequency or a ranking of other features | correct | method claim, same as s7 |
| l3 | s9 ex | "Circuit papers open with a direct attribution bar chart" | unverified | a generalisation over papers; not reachable (W22 does use direct attribution early) |
| l3 | q0, q1 | -4; 5.2 - 3.9 - 0.3 = 1.0 | correct | deriv |
| l4 | s0 key, o, ex | Lens guesses n, R, M; chance of M 0.0029, 0.1402, 0.8534 | correct | num |
| l4 | s1 key, o, ex | Lens after block 0 shows the final guess at 0.523 of 1,984 positions, 0.2 on BUCKINGHAM; ten letters are not the average | correct | num |
| l4 | s2 prose, key, w, ex | First agreeing layer; 858 / 1,984 = 0.432 wait for block 1; 0.568 agree earlier | correct | num; deriv |
| l4 | s3 key, ex | 8 of the ten BUCKINGHAM letters first agree only after block 1 | correct | num |
| l4 | s4 code, mut, fb, ex | first_layer_agreeing; np.argmax returns the first True; the last reading always agrees | correct | grade |
| l4 | s5 prose, key, ex | Mean direct attribution of true minus runner-up; block 0's MLP 0.118, block 1's MLP -0.082; wrong guesses count with a negative difference | correct | num |
| l4 | s6 key, o, fb | One position is not the rule: mean near zero, sd 1.38, sign follows whether the model is right | correct | num |
| l4 | s6 ex | The runner-up comes from the final logits, which this MLP helped set, so the mean is 0.382 where right and -0.503 where wrong; against a rival fixed after block 0 it is 0.989 | correct | num; deriv: conditioning on the outcome selects the sign |
| l4 | s7 code, mut, fb, ex | mean_attribution_table; the 14 means add to the mean frozen difference 0.1251; where the model is right the runner-up is its second guess, where wrong its top guess | correct | grade; deriv |
| l4 | s8 key, o, ex | After "As i" f led after block 0 and block 1 replaced it with n; 83 of 1,040 wrong positions had the right letter after block 0 | correct | num |
| l4 | s9 prose, key, o, ex; sum2 | Lens and attribution are readings of one run; a removal question needs a rerun; one tiny model on one page of text | correct | Pearl-style distinction between observation and intervention; consistent with level 4 |
| l4 | s10 key, o, fb, ex | A note quotes averages and says no causal test was run | correct | method claim |
| l4 | q0, q2 | First agreeing reading 1; report the mean and its spread | correct | deriv |
| l4 | q1 question, key | "What share of positions is readable after block 0, counting those already readable after the embedding?" keyed (60 + 240)/500 = 0.6 | imprecise | 0.6 is the share that have first agreed by reading 1; the share whose lens agrees after block 0 can be smaller (l4 s1: 0.523 against 0.568), as the item's own explain says. F9 |
| review-1 | i0 to i3, i5 | (2, 1, 2); rows 2 and 3; 12 terms; 0.844; -2 | correct | deriv |
| review-1 | i4 key, o, ex | The norm rescales every stream to the same spread; without it the shortest stream gives the flattest chances | correct | sim: L1:no-norm-lens |
| review-1 | i6 key, o, ex | Zeroing removes every path, direct attribution counts one | correct | sim: L1:direct-is-not-total |
| review-1 | i7 key, o | Large pushes both ways, the sign of the mean follows the outcome; above zero at 0.448 of positions | correct | num |
| homework-1 | i0 code, mut, fb, ex | layer_report: the last row is the model itself, agreement 1 | correct | grade |
| homework-1 | i1 code, mut, fb, ex | attribute_pair: 14 parts plus a bias term add exactly; swapping the pair negates every value | correct | grade; sim: L1:dla-exact |
| homework-1 | i2 order, d1, ex | Cache, freeze, centre, scale, dot, add and check; freezing and centring in either order; per-part divisors break linearity | correct | deriv |
| homework-1 | i3 key, w, ex | Centred p2 = (1, -1, 0); 1/0.8 = 1.25; p1 gives -1.25 | correct | deriv |
| homework-1 | i4 key, o, ex | Agreement with the final guess is decodability, not accuracy or cause | correct | definition of the measure |
| homework-1 | i5 model, rubric | Lens after the last block is the model by construction; the step before (0.1313 to 0.8534) is the reading; readings are not causes; ablate and patch next | correct | num; sim: L1:lens-last-is-model, L1:direct-is-not-total |
| problems-1 | i0 p0 to p3 | Stream (1.5, 2.5); flat 0.6984; up 0.8741; first agreeing reading 0 though the lens changed its mind | correct | deriv |
| problems-1 | i1 p0 to p3 | s = 0.8165 (population sd); head -4.899; total 2.6995; with the head zeroed 3.9242 | correct | sim: L1:frozen-divisor-problem |
| problems-1 | i1 p4 key, o, ex | Zeroing the head doubles the divisor, which halves what the other writes add; nothing but the final norm reads the stream after the head | correct | sim: L1:frozen-divisor-problem (ratio exactly 2) |
| problems-1 | i2 p0 to p3 | Block 3 adds most (0.12); factor 1.75; largest factor 2.00 in block 1; half first agree by reading 4 | correct | deriv from the table |
| problems-1 | i2 p4 key, o, ex | The lens shows when an answer is readable, not which blocks it needed; the final norm belongs in every reading | correct | method claim, as l2 s9 |
| interp_ops_l1.py | whole file | stream_parts, final_scale, lens_logits, lens_curve, direct_attribution do what their docstrings say | correct | sim: L1:stream-sum, L1:lens-last-is-model, L1:dla-exact |

## Level 2: induction heads

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l5 | s0 prose, key, o, ex | Row i is the query, column j the key; in the second half the earlier copy of row i's token sits at i - 8 and the token after it at i - 7; R looks 7 back | correct | deriv from the sequence layout; V17 3.2 |
| l5 | s1 key, o, ex | Previous-token score is the mean of the band below the diagonal; L0H0 0.9972 on this sequence | correct | num |
| l5 | s2 key, w, ex | (0.5 + 0.6 + 0.7 + 0.4 + 0.2 + 0.1)/6 = 0.4167; row 0 left out | correct | deriv |
| l5 | s3 key, w, ex | Induction 0.0667, same token 0.4667, BOS 0.1833 on the planted pattern | correct | deriv |
| l5 | s4 code, mut, fb, ex | rule_scores; averaging over 200 sequences removes the luck of one | correct | grade |
| l5 | s5 key, o, ex; sum1 | L1H0 is the induction head at 0.8605; L0H0 the previous-token head at 0.9968; decoys low | correct | sim: L2:rule-scores |
| l5 | s6 key, o, fb | A pattern says where a head looks, not whether its output matters; L0H1's BOS score 0.1525 equals its previous-token score | correct | definition; deriv: uniform rows give 1/(i + 1) to every key |
| l5 | s6 ex | Level 4 shows L0H1's removal even lowers the loss a little | correct | sim: L4:ablation-table (0.0046 against 0.0104) |
| l5 | s7 key, o, ex; sum2 | Under the causal mask row 0 has one key, weight 1 in every head, so it is left out | correct | deriv: softmax over one unmasked score |
| l5 | s8 prose, key, o, ex | A rule score establishes a habit of attention only; what a head writes is its OV circuit; effect needs an intervention | correct | E21 (QK and OV are separate); definition |
| l5 | s9 key, o, fb | A weekly look-back habit, effect untested | correct | as s8 |
| l5 | s9 ex | "Circuit papers open with tables like this" | unverified | a generalisation over papers; not reachable |
| l5 | q0 to q2 | 0.85; position 6; a uniform head still writes an average of the values it reads | correct | deriv |
| l6 | s0 prose, key, ex | L0H0's positional scores W_pos W_Q W_K^T W_pos^T / sqrt(17) have a band near 8 one place back | correct | num; V17 eq. 1 (division by the root of the key width) |
| l6 | s1 key, o, ex | The token part of L0H0's scores stays under 0.05 in size, so it decides from positions alone | correct | num; sim: L2:positional-pattern |
| l6 | s2 prose, key, w, ex | QK circuit W_Q W_K^T says where a head looks; c^2 / sqrt(17) = 8; e^8 is about 2981 times a score of 0 | correct | E21 (QK circuit, here in the rows convention); deriv |
| l6 | s3 code, mut, fb, ex | positional_qk; rows are query positions, columns key positions | correct | grade |
| l6 | s4 prose, key, o, ex | OV circuit W_V W_O says what a head moves; W_E W_V W_O on the previous-token slot is near the identity (diagonal mean 1.002) | correct | E21 (OV circuit); num |
| l6 | s5 code, mut, fb, ex | ov_matrix; starting from W_E makes the rows tokens | correct | grade |
| l6 | s6 key, o, fb, ex | The pattern barely changes with the tokens (largest gap 0.0035 on two sequences): QK reads positions; copying is OV | correct | sim: L2:positional-pattern (0.0077 over 20) |
| l6 | s7 prose, key, o, ex | At position 1 L0H0 puts BOS in the previous-token slot; L1H0's key leaves out the slot's BOS entry by design | correct | data: norm of W_K row 38 of L1H0 is 0.09 against 16.3 for the slot |
| l6 | s8 prose | E21 read QK and OV each as a matrix on the stream | unverified | paper not reachable (E21); recollection agrees |
| l6 | s8 key, o, ex; sum2 | QK decides the weights, OV what the weighted values write | correct | deriv: attention output = A (x W_V) W_O with A from x W_Q W_K^T x^T |
| l6 | s9 key, o, ex | A positional QK with a copying OV is a lag-one feature for later parts; it moves information without choosing by content | correct | as s8 |
| l6 | q0 to q2 | 18/sqrt(9) = 6; QK decides where; a fixed pattern points to a positional QK; W_E W_U is the direct path | correct | deriv; E21 |
| l7 | s0 prose | Guessing among 10 tokens costs ln 10 = 2.3026 nats | correct | C&T 2.1: uniform over 10 |
| l7 | s0 key, fb, ex | The loss first falls below 1 at position 9 (2.4155 to 0.0049) and stays under 0.02 | correct | num |
| l7 | s0 fb eight | Position 8 "predicts the first token of the repeat, which nothing reveals" | imprecise | sim: L2:position-8-is-predictable: in these fixed-length sequences position 9 always repeats position 1. F1 |
| l7 | s1 key, o, ex | Row 12 holds token 9, whose earlier copy is at 4; the head reads position 5 with weight 0.944 | correct | num |
| l7 | s2 prose | An induction head finds the earlier copy of the current token, attends to the token after it and copies it | correct | E21 and O22 definition; recollection agrees |
| l7 | s2 prose | O22 measure the effect with the in-context learning score: the loss on a late token minus the loss on an early one; below zero for a model that learns in context | unverified | paper not reachable (O22; recollection: token 500 minus token 50) |
| l7 | s2 key, w, ex | 0.0104 - 2.4448 = -2.434 nats, using the mean loss of each half | correct | sim: L2:icl-score |
| l7 | s3 key, w, ex | After the earlier 0 came 6 | correct | deriv |
| l7 | s4 code, mut, fb, ex | position_losses; 17 positions give 16 losses; bits divide by ln 2 | correct | grade |
| l7 | s5 prose | "200 new ones from another seed, which the model has never seen" | imprecise | The weights were built by hand (l6 s2, l7 s8), so the model saw no sequence at all; the memorisation test is framed as if it were trained. F5 |
| l7 | s5 key, o, fb, ex | New sequences cost the same (0.0104), so the weights hold a copying rule; 10!/2! = 1,814,400 orderings against 11,900 numbers | correct | sim: L2:icl-score, L2:param-count |
| l7 | s6 question, key, o, h, fb, ex | "Why can no head lower the loss at position 8?" keyed "nothing yet shows the repeat has begun, so any of the 10 tokens could come next"; "the next token is unknowable" | wrong | sim: L2:position-8-is-predictable: one added positional head (query position 8, key position 1, copy) takes the loss at 8 from 2.4155 to 0.0038. False for the sequences the screen states (fixed length, so position 9 always repeats position 1); true only for repeats of unknown length. F1 |
| l7 | s6 ex | 2.4155 is a little above ln 10 "from confident misses" | correct | num; deriv: a non-uniform guess that is not better than chance costs more than ln 10 (C&T 2.6, cross-entropy against uniform truth) |
| l7 | s7 code, mut, fb, ex | induction_score; the planted head scores 0.9 | correct | grade |
| l7 | s8 prose | "Olsson et al. (2022) found induction heads in trained transformers" | imprecise | E21 first reported induction heads, in two-layer attention-only models; O22 studied their formation and role. Paper not reachable; recollection. F7 |
| l7 | s8 prose | They form in a sudden phase change early in training, seen as a bump in the training loss, at the same point as a sharp fall in the in-context learning score; O22 argue induction heads cause much of in-context learning | unverified | paper not reachable (O22); recollection agrees |
| l7 | s8 key, o, ex | The score is a loss difference within one context, negative for a gain | correct | definition as stated in s2 |
| l7 | s9 key, o, fb | An induction-style copy is the direct route for a repeated key in a few-shot prompt; a previous-token head alone cannot find the earlier copy | correct | deriv from the mechanism |
| l7 | s9 ex | O22 show the same heads also do fuzzier, more abstract copying | unverified | paper not reachable (O22); recollection agrees |
| l7 | q0, q1, q2 | 5; -1.9; copying from the context needs no stored sequence | correct | deriv |
| l7 | q2 o c | "Fresh random sequences are not in any training set" | imprecise | as s5: this model has no training set. F5 |
| l8 | s0 prose, key, o, ex | L1H0's key reads the previous-token slot that L0H0 writes; heads in one layer read the stream before any of them writes | correct | data: slot norms of W_K and of W_E W_V W_O; interp_ops_l2.run_model |
| l8 | s1 prose, key, o, ex | K-, Q- and V-composition: an earlier head feeds a later head's key, query or value; L0H0 into L1H0 scores 0.2678 for K, 0.0177 for Q, 0.0291 for V | correct | E21 (three kinds of composition); sim: L2:k-composition |
| l8 | s2 prose | Composition score of A with B is the Frobenius norm of AB over the product of the norms (E21); for K-composition B is the later QK transposed | correct | deriv in the rows convention, sim: L2:k-comp-algebra; E21 formula from recollection |
| l8 | s2 key, w, ex | 2/sqrt(5) = 0.894; the score ignores scale | correct | deriv |
| l8 | s3 prose, key, ex; review-2 i5 | Two random n by n Gaussian matrices score 1/sqrt(n) on average: 0.1414 at 50, 0.2 at 25 | correct | sim: L2:random-baseline-50, L2:random-baseline-25; note L2:low-rank-baseline (0.140 for this model's ranks) |
| l8 | s4 code, mut, fb, ex | composition_score; identities give 1/sqrt(n); dividing by the norms makes it blind to scale | correct | grade; sim: L2:slot-map-score |
| l8 | s5 key, o, fb | A weight score says which heads could talk, not which do; L0H1 writes the token slot every layer-1 query reads | correct | data: L0H1's OV lands in the token slot (norm 1.06 against 0.2 to 0.3 elsewhere) |
| l8 | s5 ex | Any head that maps one 11-wide slot cleanly into another scores near 1/sqrt(11) = 0.30 | correct | sim: L2:slot-map-score |
| l8 | s5 ex | Level 4 removes L0H1 and the loss even falls a little | correct | sim: L4:ablation-table |
| l8 | s6 code, mut, fb, ex | k_composition_table; the largest entry is the decoy pair | correct | grade |
| l8 | s7 prose, key, o, ex | L1H1 writes a slot nothing later reads; its OV meets the unembedding at 0.1329 against 0.3134 for L1H0; a head can score above baseline on its inputs and change nothing downstream | correct | num; sim: L4:ablation-table (0.0101) |
| l8 | s8 prose | "Olsson et al. (2022) found this two-head circuit in trained models; there it is noisier and spread over more heads" | imprecise | The previous-token head, induction head and K-composition circuit is E21's finding. F7 |
| l8 | s8 prose | "ARENA trains one with PyTorch on a GPU" | unverified | source not reachable; recollection: the ARENA induction exercises load a pretrained two-layer attention-only model |
| l8 | s8 key, o, ex | A trained two-layer model shows the same circuit less cleanly | unverified | paper not reachable (E21, O22); recollection agrees |
| l8 | s9 key, o, ex | Rank pairs by score against the baseline, then test the best by intervention; 6 x 10 x 10 = 600 earlier-to-later pairs | correct | deriv: C(4, 2) layer pairs of 100 |
| l8 | q0, q1, q2 | 1/3; K-composition changes which keys match; a high score is a candidate, not a confirmed circuit | correct | deriv; E21 |
| review-2 | i0, i1, i7 | 0.4; position 5; token 4 from position 4 | correct | deriv |
| review-2 | i2, i3 | A positional QK gives the same pattern on every sequence; an identity OV on a slot copies the attended token | correct | as l6 |
| review-2 | i4 | Early minus late, 2.38 - 0.95 = 1.43 nats per token helped by the context | correct | deriv (the question asks for the help, so the sign is positive) |
| review-2 | i6 | L0H1 aligns with every layer-1 head because it writes the token slot | correct | as l8 s5 |
| homework-2 | i0 code, mut, fb, ex | W_Q = c I and W_K = c times the shifted identity with c^2 = beta sqrt(T) give beta one back and 0 elsewhere | correct | grade; deriv |
| homework-2 | i1 code, mut, fb | in_context_score: losses 9 to 15 minus losses 0 to 7 | correct | grade |
| homework-2 | i1 ex, mut1 symptom | "nothing in the context predicts the first token of the repeat"; position 8's "next token cannot be predicted" | imprecise | F1 |
| homework-2 | i2 order, d1, ex | Slot written, query carries the token, key reads the slot, attention lands after the earlier copy, OV copies, unembedding reads; nothing is stored | correct | data: slot structure of the four heads |
| homework-2 | i3 key, w, ex | e^8 / (e^8 + e^4 + 7) = 0.9798; with no match BOS at 4 takes most of the weight and writes nothing | correct | sim: L2:bos-sink; data: L1H0's OV on the BOS row has norm 0.08 |
| homework-2 | i4 key, o, ex | The OV circuit tells what a head writes | correct | as l6 |
| homework-2 | i5 model, rubric | Score shows alignment, not use; L1H1 writes a slot nothing reads; ablate and patch to decide | correct | sim: L4:ablation-table, L4:patching-table |
| problems-2 | i0 p0 to p3 | 0.7112; 0.6960; 0.7394; c^2 = 14.21 | correct | deriv |
| problems-2 | i1 p0 key, fb, ex | 4 of 10 predictions can be made by an induction head; "position 5 predicts the first token of the repeat, which nothing earlier gives away" | imprecise | The count 4 is right for an induction head; the reason given for position 5 is F1's |
| problems-2 | i1 p1 to p3 | 0.90; 0.1063 (mean of losses, not loss of the mean); 0.1063 - ln 20 = -2.889 with the stated uniform early guess | correct | deriv; Jensen for the mean of logs |
| problems-2 | i2 p0 to p3 | 1.6; norm 3; 0.7071; 0.5657 | correct | deriv |
| problems-2 | i2 p4 key, o, ex | Both scores say the earlier head could feed both keys; only an intervention shows use | correct | as l8 s5 |
| interp_ops_l2.py, interp-induction-2l.json | whole | Hand-built two-layer attention-only model in four slots; run_model with a head hook; 11,900 weights | correct | sim: L2:param-count, L2:icl-score |

## Level 3: superposition and sparse autoencoders

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l9 | s0 key, w, fb, ex | Three unit arrows 120 degrees apart have dot products -0.5; reading one signal by a dot product picks up the others by their dot products (interference) | correct | deriv: cos 120; linear readout |
| l9 | s0 ex; s1 ex | Three arrows cannot all be perpendicular in a plane; a plane fits two perpendicular features and every extra one adds interference | correct | Axler 6.B: at most n orthogonal non-zero vectors in n dimensions |
| l9 | s1 prose, key, o | "The worst interference, the most negative dot product": 0, then -0.5, then -0.809 | misleading | sim: L3:relu-zeroes-negative-leaks, L3:antipodal-pair-costs-only-on-collisions: in the ReLU model this level studies, a negative leak is zeroed for free and the positive 0.309 is the costly one; l10 s9 and l11 s1 say so. F2 |
| l9 | s2 key, w, ex | cos 144 = -0.809, cos 72 = 0.309; five features in two numbers is the pentagon | correct | deriv; sim: L3:pentagon-geometry |
| l9 | s3 code, mut, fb, ex | interference(W): unit columns, n by n dot products, zero diagonal | correct | grade |
| l9 | s4 key, o, fb, ex; sum trap | "2 dimensions hold at most 2 features" holds for dense features; sparse features are rarely on together, so sharing pays | correct | E22 (recollection); sim: L3:counts-by-sparsity (2 at S = 0, 5 at S = 0.9) |
| l9 | s5 key, w, ex; q1 | Independent features off with probability S collide with probability (1 - S)^2: 0.01 at 0.9, 0.04 at 0.8 | correct | deriv |
| l9 | s6 key, w, ex; q2 | ReLU(0.309 - 0.35) = 0: a negative bias and a ReLU filter small positive leaks; the trained pentagon's biases near -0.21 filter most of the leak, not all | correct | deriv; sim: L3:relu-zeroes-negative-leaks (0.13 to 0.19 left on the 72-degree features) |
| l9 | s7 key, o "cancel", ex | Two features on one line in opposite directions cancel when both are on at 1; features that co-occur need directions of their own | correct | deriv; sim: L3:antipodal-pair-costs-only-on-collisions |
| l9 | s7 o fine why | "Their dot product is -1, the worst possible" | misleading | as s1: l11 s1 shows the trained model choosing exactly such pairs because the ReLU zeroes the negative leak. F2 |
| l9 | s8 prose, key, o, ex | Superposition hypothesis (E22): sparse features stored as nearly orthogonal directions, more features than dimensions, which would make neurons polysemantic | unverified | paper not reachable (E22); recollection agrees |
| l9 | s9 key, o, ex | A unit loading on three rarely co-moving groups may carry several rare themes; a sparse dictionary can pull them apart | correct | consistent with l12; hedged "may" |
| l9 | q0 key, fb, ex | Four arrows 90 degrees apart: "worst dot product" -1 | misleading | F2 (the arithmetic is right; "worst" is the issue) |
| l10 | s0 key, h, ex | h = W x, x' = ReLU(W^T h + b): h = (0.5, 0.5), x' = (0.5, 0.5, 0) | correct | deriv; interp_ops_l3.toy_forward; E22 model form (recollection agrees) |
| l10 | s1 code | Explore run: 1,000 Adam steps, n 5, m 2, S 0.9, importance 0.9^i | correct | sim: L3:train-toy |
| l10 | s2 prose, key, w, ex; q0 | Loss is the importance-weighted squared error, mean over the batch: 0.6775; important features cost more to get wrong | correct | deriv; E22 loss (recollection agrees) |
| l10 | s3 order, d1, ex; q1; sum1 | dz = 2/B I e [z > 0]; db sums dz over rows; dM = x^T dz; dW = W (dM + dM^T) because W appears twice in M = W^T W | correct | deriv: dL = tr(dM^T (dW^T W + W^T dW)); grade (central differences to 1.2e-10 in l10 s5) |
| l10 | s4 code, mut, fb, ex | toy_forward; no ReLU on h | correct | grade |
| l10 | s5 code, mut, fb, ex | toy_loss_grad agrees with central differences (h = 1e-6) to a relative 1.2e-10 | correct | grade; num |
| l10 | s6 key, o, fb, ex | The one-copy gradient W dM is wrong by 0.53 relative; the two terms differ unless dM is symmetric | correct | num; deriv |
| l10 | s7 code, mut, fb, ex | train_toy with Adam on fresh batches reaches 0.0215 with 5 features stored (seed 4) | correct | grade; sim: L3:train-toy |
| l10 | s8 key, o, ex | With z_3 negative on every row b_3 gets zero gradient; Adam's running mean still moves it a little and the move decays | correct | deriv: indicator in dz; Kingma and Ba (2015) Algorithm 1 (m decays by 0.9 per step with g = 0) |
| l10 | s9 prose, key, o, ex | Without the ReLU a linear autoencoder can keep only the top 2 principal directions; with a negative bias the ReLU zeroes small positive leaks and all negative ones, so more than m sparse features can be stored | correct | PRML 12.4.2 (Baldi and Hornik); sim: L3:linear-keeps-two, L3:relu-zeroes-negative-leaks |
| l10 | s10 key, o, ex | A toy with planted features lets a tool be scored against a known answer; results do not transfer exactly | correct | method claim; l12 s5 does it |
| l10 | q2 key, o | A largest relative error of 3e-11 is rounding; a missing term gives errors near 1; a large h gives errors near h^2 | correct | Nocedal and Wright 8.1 (central differences are O(h^2)) |
| l11 | s0 key, o, ex; sum0 | As S rises the 2-dimensional model stores 2, 4, 5, 5, 5 features (best of four seeds) | correct | sim: L3:counts-by-sparsity |
| l11 | s1 prose, key, o | W^T W: diagonal is squared length, off-diagonal interference; at S 0.7 two antipodal pairs, f4 dropped | correct | sim: L3:pairs-then-pentagon |
| l11 | s1 ex | Opposite arrows interfere at -1 but the ReLU zeroes a negative leak, so a pair costs little; stored biases near 0; pairs give each feature half a dimension | correct | sim: L3:antipodal-pair-costs-only-on-collisions; data (biases 0.012 to 0.023) |
| l11 | s2 key, ex | Stored when the column length is above 0.5; 4 at S 0.7 | correct | sim: L3:counts-by-sparsity |
| l11 | s3 prose | E22 measure dimensions per feature by D_i = squared length over the sum over j, i included, of squared dot products of the unit column with every column | unverified | paper not reachable (E22); recollection agrees |
| l11 | s3 key, w, ex; s4 ex; q1; review-3 i4 | D = 1 alone, 1/2 for an antipodal pair, 2/5 in a regular pentagon; the trained S 0.9 model gives 0.388 to 0.407 | correct | sim: L3:pentagon-geometry, L3:dimensionality-sums-to-m, L3:pairs-then-pentagon |
| l11 | s4 code, mut, fb | feature_dimensionality | correct | grade |
| l11 | s5 code, mut, fb, ex | count_represented; the threshold 0.5 sits in the gap between stored and dropped | correct | grade; data |
| l11 | s6 key, o, fb; q2; review-3 i5 | Report the lowest-loss seed's count and list all four; an average count describes no model; choosing by the answer is cherry-picking | correct | method claim; num (0.10628 against 0.13712) |
| l11 | s6 h2, ex | Training is non-convex, so seeds can end in different arrangements | correct | num (3 or 4 features at S 0.7); GBC 8.2 |
| l11 | s6 h2, ex | "The paper keeps the best of several seeds by loss" | unverified | paper not reachable (E22) |
| l11 | s7 key, w, fb, ex | The best constant under squared error is the mean, 0.5; cost 1/12 against 1/3 for guessing 0 or 1; (0.81 + 0.729 + 0.6561)/12 = 0.1829 against the trained 0.1833 | correct | sim: L3:best-constant-is-mean, L3:dense-loss; Casella and Berger 2.2 (mean minimises expected squared error) |
| l11 | s8 table, key, o, ex | Replication against the paper's figure of W^T W and the bias as sparsity rises: counts, pairs and the pentagon matched; which feature was dropped did not; larger n not tried | unverified | paper not reachable (E22): the paper's side of the table, and its own sparsities, which the content does not name (recollection: panels at 0%, 80% and 90% sparsity) |
| l11 | s8 ours column | S 0.7 drops f4 and keeps f5; gaps 71.0 to 73.3 degrees; D 0.39 to 0.41 | correct | num; sim: L3:pairs-then-pentagon |
| l11 | s9 prose, key, ex | E22 call the jumps phase changes and map them in a phase diagram over sparsity and relative importance; D jumps between such fractions | unverified | paper not reachable (E22); recollection agrees |
| l11 | s9 o zero | D is at most 1 for a stored feature | correct | deriv: the denominator includes the feature's own squared length |
| l11 | s10 key, o, ex | Write the target, the tolerance and the fixed choices before running | correct | method claim |
| l11 | q0 | Lengths 1.02, 0.98, 0.51 exceed 0.5: 3 stored | correct | deriv |
| l12 | s0 key, w, ex | Hidden vectors fall along 5 spokes; principal components give at most two directions in two dimensions | correct | PRML 12.1; data |
| l12 | s1 prose | Sparse autoencoder: f = ReLU((h - b_dec) W_enc^T + b_enc), h_hat = f W_dec^T + b_dec, with a penalty on the sum of f; more directions than dimensions | correct | interp_ops_l3; B23 form (recollection agrees) |
| l12 | s1 key, o, ex | The supplied decoder columns line up with the true directions (mean best cosine 0.9959); with a sparsity penalty the cheapest code is one latent along a spoke | correct | sim: L3:supplied-sae |
| l12 | s2 key, w, ex | f_1 = 0.796 x 0.640 + 0.745 x 0.604 - 0.258 = 0.701; the other four latents are 0 | correct | grade (l12 s4 test 1) |
| l12 | s3 key, w, ex | 5 x 0.1 = 0.5 features on per input against 0.524 active latents | correct | deriv; sim: L3:supplied-sae |
| l12 | s4 code, mut, fb, ex | sae_encode and sae_loss; both terms are means over rows | correct | grade |
| l12 | s5 prose, code, mut, fb, ex | Mean maximum cosine: for each true direction the best signed cosine with any decoder column, averaged; 1 only if every true direction is matched exactly | correct | grade; deriv; Sharkey et al. (2022) measure (recollection) |
| l12 | s6 key, o, fb, ex; sum2; review-3 i7 | Lambda 0.03 reconstructs about a hundred times better but finds the features worse (cosine 0.90 to 0.94, denser code); reconstruction alone rewards codes that mix features | correct | sim: L3:penalty-trade-off |
| l12 | s7 key, o, fb, ex | Keep the seed with the lowest held-out loss (seed 1); seed 0 has the worst loss and cosine 0.9056; choosing by the true directions would be cheating | correct | sim: L3:penalty-trade-off (cosines 0.9056, 0.9959, 0.9949, 0.9919); num |
| l12 | s8 prose, code, mut, fb, ex; q1 | Rescaling decoder columns to length 1 after every step stops the model dodging the penalty: doubling a column and halving its latent keeps h_hat and halves the penalty | correct | grade; sim: L3:scale-dodge; B23 (recollection agrees) |
| l12 | s9 key, o, ex; review-3 i6 key | A dead latent never fires on held-out data; in large autoencoders many die and studies report how many | correct | definition; B23, T24 (recollection agrees) |
| l12 | s10 prose | B23 and T24 train this object on a real model's activations with many more latents than dimensions; T24 weights each latent's penalty by its decoder column's length instead of fixing the length; they report features that read as single concepts, and dead latents | unverified | paper not reachable (B23, T24); recollection agrees |
| l12 | s10 key, o, ex | Only the toy can score latents against planted features; real studies judge by interpretability and interventions | correct | definition: MMCS needs the truth; reconstruction, dead counts and L0 need activations only |
| l12 | s11 key, o, ex | A dictionary names candidate features to search for and then test; a latent firing on names is not proof of use, and no suspicious latent is weak evidence | correct | method claim; consistent with level 4 |
| l12 | q0, q2 | 0.2; 0.98 | correct | deriv |
| l12 | q1 o c, d | Unit length does not make columns orthogonal; encoder and decoder are trained separately after the first step | correct | deriv; interp_ops_l3.train_sae |
| review-3 | i0 | "Worst interference (most negative dot product)" -1 | misleading | F2 |
| review-3 | i1, i2 | 0.00725; x' = (1, 1, 2) | correct | deriv |
| review-3 | i3 key, o | Only dW failing with db passing points to the step from dM to dW | correct | deriv: db shares dz with dW |
| review-3 | i6 o c | Dead latents usually come with strong penalties, not weak ones | correct | sim: L3:dead-with-strong-penalty (0 to 1, 3 to 4, 11 to 12 dead of 20 at lambda 0.03, 0.3, 10) |
| homework-3 | i0 code, mut, fb, ex | sparsity_sweep: same evaluation batch for every seed, keep the lowest loss | correct | grade |
| homework-3 | i1 code, mut, fb, ex | dead_latents and l0_mean need no true features | correct | grade |
| homework-3 | i2 order, d1, ex | Target, setup, keep rule, train, measure, compare, write up; the keep rule must not look at the result | correct | method claim |
| homework-3 | i3 key, w, ex | Zero model's loss 0.1 x 4.0951 / 3 = 0.1365; the pentagon at 0.0214 explains about 84% of it | correct | sim: L3:do-nothing-baseline |
| homework-3 | i4 key, o, ex | A neuron firing on two unrelated things may carry several sparse features in superposition; directions from a dictionary are better candidates | correct | hedged reading of E22 and B23; consistent with l9, l12 |
| homework-3 | i5 model, rubric | Ask how lambda was chosen, how many seeds and the keep rule, and for interventions; a different dictionary size gives a different set | correct | sim: L3:penalty-trade-off; B23 feature splitting (recollection) |
| problems-3 | i0 p0 to p3 | 0.28; ReLU(0.28 - 0.2) = 0.08; loss 0.0371; largest filtering bias -0.28 | correct | deriv |
| problems-3 | i1 p0 to p4 | -0.5; D = 1/3; the seven add to 2; best constant 0.05; cost 0.0154 | correct | sim: L3:dimensionality-sums-to-m, L3:sparse-constant |
| problems-3 | i2 p0 to p4 | f_3 = 0.38; error 0.0296; loss 0.1436; mean maximum cosine 0.920 with signed cosines; error 0.37 | correct | deriv |
| interp_ops_l3.py, interp-toy-sparsity.json, interp-sae-pentagon.json | whole | Toy model, Adam, SAE and loaders as documented; best of seeds 0 to 3 | correct | sim: L3:counts-by-sparsity, L3:supplied-sae, L3:train-toy |
| course.json | levels[2].requires | A sparse autoencoder extends the autoencoder of representations level 2, which only spans principal components | correct | PRML 12.4.2 |

## Level 4: ablation and activation patching

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l13 | s0 key, o, ex | Zeroing L0H0 gives 2.4034 and L1H0 2.3530, both above ln 10; the decoys leave the loss near 0.0104 | correct | sim: L4:ablation-table |
| l13 | s1 prose | Zero ablation sets a head's output to 0 at every position; mean ablation replaces it by its average over the 200 sequences and every position | correct | interp_ops_l4.ablation_hook, head_means; W22 mean ablation (recollection) |
| l13 | s1 key, o, ex | Both modes rank L0H0 first, then L1H0; the modes differ by about 0.01 nats for each | correct | sim: L4:ablation-table |
| l13 | s2 prose, key, w, ex | Protected loss is the ablated loss minus the full model's: 2.3930 | correct | deriv; definition of the lesson |
| l13 | s3 code, mut, fb, ex | run_with_ablation; mean mode uses one (50,) vector | correct | grade |
| l13 | s4 key, o, ex | Zeroing L0H0 raises the loss at positions 9 to 15 only; first-half mean 2.4448 to 2.4213 | correct | num |
| l13 | s4 o eight | Position 8 "predicts a token from the second half that it cannot know" | imprecise | F1 |
| l13 | s5 key, o, fb, ex; q3 | Zeroing L0H1 lowers the loss to 0.0046: a negative protected loss, the head hurts the task; nothing random changed between the runs | correct | sim: L4:ablation-table |
| l13 | s5 ex | L0H1 averages the tokens into the token slot, which blurs what every layer-1 query reads | correct | data: L0H1's OV lands in the token slot and L1H0's query reads it (slot norms) |
| l13 | s6 prose, key, o | Zero ablation deletes the head's average write as well as what it moves, so later heads read a stream they never saw; mean ablation keeps the stream in its usual range and still rests on an assumption | correct | HN24 section on ablation baselines (recollection); deriv |
| l13 | s6 ex | Resample ablation gives 5.67 against 2.40 and 2.39: an ablation's size depends on its baseline | correct | sim: L4:baseline-matters |
| l13 | s7 code, mut, fb, ex | rank_by_protection keeps the sign | correct | grade |
| l13 | s8 prose, key, o, ex; sum2 | An ablation tests whether a part is necessary, never whether it is sufficient; backup heads can hide a head's use in trained models | correct | HN24 (recollection); W22 backup name movers (recollection); logic |
| l13 | s9 key, o, fb, ex | 0.951 - 0.612 = 0.339 zeroed against 0.006 at the mean: most of the zero-ablation damage was the average write | correct | deriv, given the lesson's reading of the two baselines |
| l13 | q0, q1, q2 | 2.3542; one average vector over data and positions; a tiny ablation effect can hide compensation | correct | deriv; as s8 |
| l14 | s0 prose, key, o, ex | Pasting L1H0's clean output gives back 0; pasting L0H0 sends the induction head to position 8, where the corrupted run holds 9 | correct | sim: L4:half-is-not-half-important; trace of pair A in the table |
| l14 | s1 prose, key, o, ex | Activation patching: run clean, run corrupted, rerun the corrupted prompt with one head's clean output pasted in at every position; L1H0 restores 1 in every frame | correct | interp_ops_l4.patch_head; sim: L4:patching-table |
| l14 | s2 prose, key, w, ex | Share recovered = (LD patched - LD corrupt)/(LD clean - LD corrupt): 0.4694 on pair A; 0 means nothing, 1 the clean difference | correct | deriv; HN24 normalised metric (recollection) |
| l14 | s3 code, mut, fb, ex | share_recovered raises on equal differences, keeps the sign of the denominator, does not clip; a share above 1 is a real overshoot | correct | grade |
| l14 | s4 key, w, ex | Halfway is -7.0393 + 0.5 x 13.8846 = -0.0970 | correct | deriv |
| l14 | s5 code, mut, fb, ex | patch_head; L0H0's clean write matters at the earlier positions, where the keys are | correct | grade |
| l14 | s6 key, o, fb, ex; sum1 | L0H0's 0.5083 is not half the importance: the induction head looks in the clean place and copies the corrupted token; 67 pairs near a half, 16 near 1, 17 near 0; shares of two heads need not add to 1 | correct | sim: L4:half-is-not-half-important |
| l14 | s7 prose, key, o, ex | A pair whose two runs point to the same token has a share of 0 over 0: skip it and report the count (14 and 17 of 131 draws) | correct | deriv; num |
| l14 | s8 prose, key, o, ex; q1; sum2 | Clean into corrupted asks whether the clean output is enough (sufficiency); corrupted into clean asks whether the clean answer needs it (necessity); L1H0's reverse patch gives -7.0397 | correct | HN24, denoising against noising (recollection); sim: L4:reverse-patch |
| l14 | s9 key, w, ex | (1.4 + 1.6)/(2.4 + 1.6) = 0.75 | correct | deriv |
| l14 | s9 ex | W22 measure logit differences like this on GPT-2 small; M22 restore states into a run whose subject was blurred with noise | unverified | papers not reachable (W22, M22); recollection agrees |
| l14 | q0, q2 | 0.7; keep a share of 1.15 and report it | correct | deriv |
| l15 | s0 key, o, ex | A good corrupted prompt changes one behaviour and keeps the length; "my lor" gives d 0.9725, "my for" a space 0.6918 | correct | num; HN24 on choosing the corrupted prompt (recollection) |
| l15 | s1 prose, key, o, ex | Residual patching at one stage and one position; after block 0 restoring position 29 gives 0.0036 and position 31 gives 0.9985 | correct | sim: L4:sweep-exact-cells |
| l15 | s2 key, w, ex | (9.5939 + 7.0698)/(9.6188 + 7.0698) = 0.9985 | correct | deriv |
| l15 | s3 key, o, ex; q0; review-4 i6 | The first stage at the changed position and the last stage at the last position recover exactly 1; every position before the change is exactly 0 at every stage because of the causal mask | correct | sim: L4:sweep-exact-cells; deriv |
| l15 | s4 code, mut, fb, ex | residual_patch_grid; 96 runs | correct | grade |
| l15 | s5 key, o, fb, ex | With prompts of different lengths position p no longer holds the same text; patching copies a stream into the same position of the other run | correct | deriv |
| l15 | s6 key, w, ex | Block 0's heads recover 0.0658, 0.7294, 0.0455, 0.0014, sum 0.8421, against 0.9982 together; heads act through the later norm and MLP, so shares need not add | correct | sim: L4:head-shares-need-not-add |
| l15 | s7 key, o, fb, ex; q1 | Solo shares 0.4428, 0.1642, 0.4466, 0.2154 add to 1.2691 while all four give 1.0004: overlapping heads each restore part of the same signal | correct | num; logic of a redundant, saturating read-out |
| l15 | s8 prose, key, o, ex; q2; review-4 i7 | Stream sweep first (3 x 32 = 96), then heads in the block that matters (12 more) against 256; 7 x 20 = 140; 5 x 16 = 80; both kinds of patch are exact runs | correct | deriv |
| l15 | s9 key, o, fb, ex | A sweep on one pair is a first finding; together is not each; name the method | correct | method claim |
| l16 | s0 prose, key, o, ex | After "Fact: the capital of the state containing Dallas is" a model says Austin; a graph after L25 reads as two hops, Dallas to Texas to its capital, with a second route from "capital" | unverified | paper not reachable (L25); recollection agrees; the drawn weights are marked illustrative |
| l16 | s1 prose, key, ex; q1 | Replacement model: cross-layer transcoders trained to mimic the model's MLPs with sparse features; an error node carries what the replacement does not reconstruct | unverified | paper not reachable (A25); recollection agrees |
| l16 | s2 prose, key, o, ex | A25 build each graph from one prompt and freeze the attention patterns and layer-norm scales, so every path between features is linear; an edge is a direct effect on this prompt, not a co-occurrence count, a loss gradient or a total effect | unverified | paper not reachable (A25); recollection agrees |
| l16 | s2 ex; s9 ex | The same move as level 1's frozen-scale attribution: freeze what is not linear, then split a sum | correct | deriv; sim: L1:dla-exact |
| l16 | s3 prose, key, w, ex; q0 | With inputs scaled to shares, the product of shares along a path is one rough ranking: 0.3024 against 0.072 | correct | deriv; effects along a linear chain multiply |
| l16 | s4 key, w, ex | 0.6 / 1.15 = 0.5217 of say Austin's input; only an intervention on the real model can confirm the prediction | correct | deriv |
| l16 | s5 prose, key, o, ex; q2 | L25 report interventions on the real model: inhibiting the Texas features lowers Austin, and swapping in California features gives Sacramento | unverified | paper not reachable (L25); recollection agrees on the swap; whether "on the real model" matches the paper's wording needs the paper |
| l16 | s5 o graph, memorised | An intervention tests the direction of a path, not each weight; a memorised pair would ignore the state | correct | logic |
| l16 | s6 key, o, fb, ex; sum1 | A graph shows a replacement model on one prompt, after pruning, not the model; it is a hypothesis until interventions test it | correct | follows from s1 and s2 as stated; A25 limitations section (recollection) |
| l16 | s7 key, w, ex; review-4 i9 | 0.15 / 1.15 = 0.1304; 0.3 / 1.2 = 0.25; a node that is mostly error explains little | correct | deriv |
| l16 | s8 order, d1, ex | Lens, direct attribution, ablation and patching, then graphs tested by intervention | correct | course structure |
| l16 | s9 prose, formula | The edge from s to t is the source's activation times the weight of the frozen linear path: A = a_s w | unverified | paper not reachable (A25); recollection agrees |
| l16 | s9 key, o | With the attention patterns frozen the path is linear; the softmax makes attention non-linear | correct | deriv: attention output is bilinear in pattern and values |
| l16 | s9 h1, h2 | "Which parts of a transformer are not linear? The softmax in attention and the norm's divisor. Freeze them and the rest is matrix products." | imprecise | The MLPs are non-linear too; the rest is matrix products only in the replacement model, where transcoder features stand in for them (l16 s1). F3 |
| l16 | s9 ex; review-4 i8 | The graph is exact for the frozen replacement on this prompt, which is why it must be checked on the real model | correct | follows from s1, s2 |
| l16 | s10 prose | Anthropic's open-source circuit-tracer library builds such graphs; ARENA teaches the PyTorch and hooks it builds on | unverified | sources not reachable; recollection agrees |
| l16 | s10 key, o | Suppress or swap the path's features on many headlines before trading on the graph | correct | method claim |
| l16 | s10 ex | "Our tiny models cannot show this: graphs need transcoders trained on a large model" | imprecise | Graphs need trained transcoders, of any model size; the course trains none. F8 |
| review-4 | i0, i3 | 2.3832; 0.5428 | correct | deriv |
| review-4 | i1, i2 | Zero ablation also removes the average write; a loss that falls on removal is a negative protected loss | correct | as l13 |
| review-4 | i4 key, o, ex | L1H0 writes the answer; L0H0 only sets where L1H0 looks | correct | sim: L4:half-is-not-half-important |
| review-4 | i5 | Same token in both runs: 0 over 0, skip and count | correct | deriv |
| homework-4 | i0 code, mut, fb, ex | find_circuit keeps heads passing both rules, signs kept, mean of per-pair shares | correct | grade |
| homework-4 | i1 code, mut, fb, ex | patch_into_clean: corrupting L1H0 turns 6.5840 into -6.7056 | correct | grade |
| homework-4 | i2 order, x1, ex | Behaviour, pair, alignment, runs, layers, heads, report; attention weight is a reading | correct | method claim |
| homework-4 | i3 key, w, ex | Reverse patch removes (5.1 + 2.4)/9.0 = 0.8333 | correct | deriv |
| homework-4 | i4 key, o, ex | A head can be needed (2.1 nats when zeroed) yet carry nothing the two prompts differ in (share 0.05) | correct | logic; HN24 (recollection) |
| homework-4 | i5 model, rubric | Methods note: ablations, patching, what each shows, limits (hand-built weights, one task, skipped pairs) | correct | sim: L4:ablation-table, L4:patching-table, L4:reverse-patch |
| problems-4 | i0 p0 to p2 | 0.830; 0.038; (0.560 - 0.038)/0.560 = 0.932 of the zero-ablation damage is the average write | correct | deriv, with the lesson's reading of the two baselines |
| problems-4 | i0 p3, p4 question, key, ex | "What share of their sum does H1 hold?" 0.599, then "by how much does the patch share exceed 0.599", 0.171, "the ablation share" | misleading | Single-head protected losses are not parts of a whole (one is negative; l15 s6 and s7 show effects do not add), and the two shares have different denominators. F4 |
| problems-4 | i1 p0 to p3 | 28 runs; 0.90; 0.95 - 0.85 = 0.10; -2.4 + 0.42 x 8 = 0.96 | correct | deriv |
| problems-4 | i2 p0 to p2 | 0.1667; 0.4444; product 0.2550 as a rough ranking | correct | deriv |
| problems-4 | i2 p3, p4 | Against 0 the suppression removes 0.45; against the corrupted run 2.7/8.4 = 0.32: a share means little until its baseline is stated | correct | deriv |
| interp_ops_l4.py | whole | Ablation hooks, patching pairs, share, residual stages and finish, head patch on the tiny GPT | correct | sim: L4 checks |

