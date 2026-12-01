# Claim ledger: post-train L1 to L4 (concept audit, blind, round 1)

Scope: `app/content/courses/post-train/` l1 to l16, review-1 to review-4, homework-1 to homework-4, problems-1 to problems-4, and the data file `app/content/data/ai/post-train-pairs.json`, at commit 47d9ab0. Stage 2 (topic 2.9), so the full ledger: one row per definition, result, method step, convention, always/never/every/only claim, interpretation of a statistic, causal claim, code-behaviour claim, and the reasoning in each explain, why, hint and feedback line. Lines on one screen that state the same step share a row. Verdicts: correct, wrong, imprecise, misleading, unverified.

Paths are JSON paths inside the named file; `s3` is `screens[3]`, `q1` `quiz[1]`, `i4` `items[4]`, `p2` `parts[2]`, `o` `widget.options`, `w` `widget.wrong`, `fb` `feedback`, `ex` `explain`, `h` `hints`, `mut` `widget.mutants`. `sim: <name>` points at a check in `docs/reports/post-train-concepts.py`. `grade` means `node tools/grade-all.mjs --file <file> --code --strict-feedback` (solution passes every hidden test, starter fails, every mutant fails at the test its feedback line names): 28 code widgets, 0 failures. `num` means the level's number script, run strict through the runner (4 of 4 pass).

Sources: GBC = Goodfellow, Bengio and Courville, *Deep Learning*; PRML = Bishop, *Pattern Recognition and Machine Learning*; S&B = Sutton and Barto, *Reinforcement Learning* (2nd ed.); C&T = Cover and Thomas, *Elements of Information Theory*; Murphy = *Probabilistic Machine Learning: An Introduction*; Agresti = *Categorical Data Analysis* (3rd ed.); C&B = Casella and Berger, *Statistical Inference*; Kish = *Survey Sampling*; K&B = Kingma and Ba (2015), Adam, Algorithm 1; BH95 = Benjamini and Hochberg (1995); BY01 = Benjamini and Yekutieli (2001). "Paper not reachable" marks a claim that rests on a paper's own figure or wording: the sandbox cannot open arXiv, so it is `unverified` even where it matches my recall, and it is listed for a networked session at the end of the audit file.

## Level 1: supervised fine-tuning

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | s0 prose, o, ex | A base model continues the document; answering is one continuation among many; nothing in pretraining shows refusing | correct | GBC 12.4 (a language model is $p(x_t \mid x_{<t})$); the canvas text is the model's own output (num) |
| l1 | s1 | After each prompt the next character is a new line with chance 0.76 to 0.80 | correct | num |
| l1 | s2 prose, canvas, o whys | InstructGPT's three stages: demonstrations (SFT), rankings (reward model), prompts only (RL against the reward) | correct | Ouyang et al. (2022) fig. 2, as recalled; the stage structure is also the textbook account (Murphy 2023, *Advanced Topics* 22.4 on RLHF) |
| l1 | s2 ex | Training on prompts with ideal responses is called instruction tuning | correct | Standard usage (Wei et al. 2022, FLAN; Zhou et al. 2023) |
| l1 | s3 | Only an example that ends with the end marker teaches the stop; a full stop is not a stop signal; C teaches running on | correct | Derivation: generation halts on one id, and the loss only rewards targets that appear |
| l1 | s4 prose | InstructGPT used about 13,000 SFT prompts; GPT-3 saw 300 billion tokens | unverified | Paper not reachable (Ouyang et al. 2022 table 6; Brown et al. 2020 sec. 2). Matches recall |
| l1 | s4 key, w, fb | $5{,}000 \times 16 \times 32 = 2{,}560{,}000$; 512 is one batch; 80,000 counts windows; about 1,110 per target; about 11 passes of 225,000 characters | correct | sim: L1:counts |
| l1 | s4 ex | Zhou et al. (2023) fine-tuned on 1,000 examples and argued knowledge comes from pretraining; "a finding about their models, not a law" | unverified | Paper not reachable (LIMA). Matches recall; the hedge is right |
| l1 | s5 | `continue_text` slices off the prompt; `format_examples` makes one conversation per pair; mutant symptoms | correct | grade |
| l1 | s5 ex | SFT trains on what the assistant says | correct | The course's stated convention (l1 s8); the common chat-tuning practice |
| l1 | s6 o, fb, ex | The tuned tiny model has the frame and the stop right and the name wrong, even for a name it trained on; SFT mostly teaches form | correct | num (the table is the model's output); the general statement is hedged ("mostly", "a tiny model") |
| l1 | s6 ex, l4 s7 ex | Gekhman et al. (2024): fine-tuning examples with new facts are learnt slowly and raise hallucination | unverified | Paper not reachable. Matches recall of the abstract |
| l1 | s7 | A prompt outside the SFT data gets the nearest trained reply shape; coverage matters | correct | num for the outputs; the claim is about this model and is worded so |
| l1 | s8 prose, summary.formula | $\mathcal{L}_{\text{SFT}} = -\sum_t \ln p_\theta(y_t \mid x, y_{<t})$; same cross-entropy as pretraining, new data, response scored | correct | GBC 10.2.2 and 12.4.5 (conditional maximum likelihood by the chain rule) |
| l1 | s8 o2 why | Only three embedding rows are added | correct | l2 s3: rows of `wte`, columns of `head_w`, entries of `head_b`; "rows" is loose but the next lesson counts all three |
| l1 | s9 | A base model wired into a tool continues the question; tuning changes form, not knowledge of the filings | correct | Follows from s0 and s6 |
| l1 | q0, q1, q2 | Format, tone and stop, not facts; SFT is the stage with answers to copy; an off-data prompt gets a known frame | correct | As s2, s3, s7 |
| l2 | s0 | Each turn is a role id, its characters and an end id: two 13-character turns give 30 ids; slips 26, 29, 28 | correct | Count; num |
| l2 | s1 | Ids 65, 66, 67 are the markers; 0 to 64 are characters; the vocabulary grows to 68 | correct | Definition; grade (l2 s4 test 1) |
| l2 | s2 | $36 + 4 \times 2 = 44$ ids, more than the 33 a window of 32 inputs takes | correct | Count; 32 inputs and their last target make 33 ids |
| l2 | s3, q1, review-1 i3, problems-1 i1 | One new id costs a row of `wte`, a column of `head_w` and a bias: $32 + 32 + 1 = 65$; 18,017 to 18,212; width 64 gives 129 each; width 48 gives 97 | correct | Parameter count of an untied output layer (GBC 6.2.2.3); grade (l2 s8 test 3) |
| l2 | s4 | `apply_template`, `stop_at_end`; test 7 (typed marker raises `KeyError`); mutant symptoms | correct | grade |
| l2 | s4 ex, s7, review-1 i4 | Role ids come from the code that knows the roles, never from scanning text; a typed marker stays characters when ids are built turn by turn | correct | Derivation from the template: `encode` is applied to each message's text alone |
| l2 | s5, homework-1 i5 | A prompt that leaves out the assistant marker (or an end id) is off the training template, and the output degrades | correct | num for the output; train and test distribution mismatch (GBC 5.2) |
| l2 | s5 ex | Real chat models ship their template with the weights | correct | Common practice (a chat template stored with the tokeniser files) |
| l2 | s6 o, fb | Markers written as ordinary text are ambiguous: a message can hold the same characters | correct | Derivation |
| l2 | s6 fb.correct, s6 ex, s9 prose | "A role marker must be an id that no text can produce"; "Special ids cannot be typed" | imprecise | True of this lesson's `encode`. In widely used tokenisers the marker's string does map to the special id unless the caller turns that off (finding 2) |
| l2 | q2 o2 why | "A real tokeniser encodes the characters, so nothing needs blocking" | imprecise | Finding 2: Hugging Face tokenisers parse special-token strings in text by default (`split_special_tokens=False`); tiktoken's `encode` raises on them by default. Neither "encodes the characters" unless asked |
| l2 | s7 ex | "This is prompt injection in one line ... Building ids turn by turn makes it impossible" | misleading | Finding 14: it removes forged role ids only. Instructions inside retrieved or pasted text still work with a perfect template (Greshake et al. 2023, indirect prompt injection) |
| l2 | s7 o2 why | Deleting typed markers silently changes what the user said; encoding as characters is enough | correct | Design reasoning; consistent with s4 |
| l2 | s8 | `resize_embeddings`: new `wte` rows and head columns from N(0, 0.02²), biases 0, old values kept, a new dict; mutant symptoms | correct | grade |
| l2 | s8 ex | Small new rows barely disturb the model: plain-text loss 1.6898 to 1.6922 | correct | num |
| l2 | s9 | The prompt ends with the assistant marker at use; ending on 67 gives no cue; ending on 65 invites a user turn | correct | Follows from the template and s5 |
| l2 | s9 ex | Real systems add a system role the same way | correct | Common practice (ChatML-style templates) |
| l2 | s10 | Another model's markers typed as text are plain characters here | correct | As s6 |
| l2 | q0, review-1 i2, problems-1 i0 p0 | 19, 22 and 28 ids | correct | Count |
| l3 | s0 | Training on all 19 targets also teaches writing the user's questions; ten targets are the user's | correct | Every target contributes a gradient that raises its probability (GBC 6.2.2) |
| l3 | s1 | The mask marks the 8 reply targets and END; the marker is supplied at use; the final END teaches the stop | correct | Definition; grade (l3 s5 test 1) |
| l3 | s1 ex | The loss mask "is the only change from pretraining" | correct | Within this course's SFT (the template is data, not loss) |
| l3 | s2, s3 | Masked mean $16.4/8 = 2.05$ (2.0499); unmasked 2.4436; slips 16.4/19, 16.4/20, the sum | correct | num; grade (l3 s5 tests 4 and 5) |
| l3 | s3 o whys | Choose the masked mean because of which tokens to teach, not because the number is lower | correct | Follows from s0 |
| l3 | s4 key, fb | Mask entry $k$ is about `ids[k + 1]`; input ASST at 11 predicts J | correct | Shift by one of next-token training (GBC 10.2) |
| l3 | s4 ex | "Masking inputs by mistake shifts every 1 back a place: it trains on ASST and misses the final END" | wrong | Finding 1. sim: L1:mask. The input-side mask has its 1s one place late: it trains on the reply from its second token to END and loses the first reply token |
| l3 | s5 | `loss_mask`, `masked_loss`; tests 1 to 6 | correct | grade |
| l3 | s5 mut0 symptom | "Builds the mask over the inputs, so every 1 sits one place early" | wrong | Finding 1: the mutant's own mask on the canvas conversation is 12 zeros then 7 ones, against 11 zeros then 8 ones. One place late |
| l3 | s5 mut1 to mut3, fb | Counting the marker; leaving out END; dividing by every target | correct | grade |
| l3 | s6 | Dividing the masked sum by all 19 targets gives 0.86 and shrinks as the question grows | correct | Arithmetic: the denominator holds the 11 unmasked targets |
| l3 | s7 | A row with no reply has mask sum 0 and loss $0/0$ = nan; skip it; nan only if every row is skipped | correct | IEEE 754; grade |
| l3 | s7 ex, l4 s3 ex | The per-conversation mean and the pooled mean are different averages; the training step pools | correct | grade (l4 s3 pools `M`); problems-1 i2 shows 0.80 against 0.825 |
| l3 | s8 | $\bar\ell = \sum m_i\ell_i / \sum m_i$; denominator 5 for a reply of 5 | correct | Definition |
| l3 | s9 key, ex | A 0/1 sample weight is a mask: weighted sum over total weight | correct | Weighted least squares with 0/1 weights (PRML 3.1.4 generalised) |
| l3 | s9 o2 why | "A smaller data set with no weights at all" is marked wrong: "Close, but the weights keep the other days on hand" | imprecise | Finding 6. sim: L1:weights. With 0/1 weights the loss is identical to the loss on the smaller set; the option is a correct answer to "what is her weighted loss most like" |
| l3 | q0, q1, q2, review-1 i5, i6 | 0.75; mask `[0,0,0,0,1,1]`; skip the empty row; 12 ones; 1.00 | correct | Arithmetic; definition |
| l4 | s0, s1, summary | The recorded run: assistant losses fall, plain-text loss rises 1.69 to 2.20 by step 1,000; at rate 0.0003 held-out loss turns up after step 300 | correct | num (strict) |
| l4 | s0 ex | The plain-text loss climbs "because the same 18,212 numbers serve both jobs" | correct | Catastrophic forgetting in shared parameters (GBC 5.11.1 note; Kirkpatrick et al. 2017). A causal reading the run supports |
| l4 | s1 ex | A high rate learns fast, over-fits fast and forgets fast | correct | num, for these three runs; worded as a description of them |
| l4 | s2 prose, table, key | Adam's first update is $\eta g/(\lvert g\rvert + \epsilon)$: 1.0000, 0.9999, 0.5; a weight with $g = 0.0001$ moves 0.001 | correct | K&B Algorithm 1 with bias correction: $\hat m_1 = g$, $\hat v_1 = g^2$. sim: L1:adam |
| l4 | s2 ex | "Each weight with a non-zero gradient moves about $\eta$ on the first step" | correct | For $\lvert g\rvert \gg \epsilon$; the table's last row shows the exception on screen |
| l4 | s2 ex | "which is one reason fine-tuning uses small rates" | correct | Common practice; stated as one reason |
| l4 | s3 | `sft_step`: masked cross-entropy pooled over the batch, backward, one Adam step with the given state; mutant symptoms | correct | grade |
| l4 | s4 | 1,000 steps changed the reply shape and the stop, not the facts | correct | num |
| l4 | s5 | `sft_run`: one generator, one state, fresh batches, held-out loss of the final weights; mutant symptoms | correct | grade |
| l4 | s6 key, o, fb | Ship near step 300, where the held-out loss is lowest; training loss 0.41 with held-out 2.34 is memorising | correct | Early stopping (GBC 7.8) |
| l4 | s6 ex | Ouyang et al. trained 16 epochs, past the held-out loss minimum, because the reward-model score on held-out prompts kept rising | unverified | Paper not reachable (Ouyang et al. 2022 sec. 3.5). Matches recall |
| l4 | s7 | Gradient descent fits contradicting examples; nothing in the loss protects pretraining; SFT does not cleanly rewrite a fact everywhere | correct | The loss has no term for the old behaviour (GBC 7.8 on distance from initialisation) |
| l4 | s8 | `forgetting` = loss after minus loss before, can be negative; 0.5108 on 5,000 characters | correct | grade; num |
| l4 | s8 ex, s9, s10 ex | Smaller rate, fewer steps or mixing plain text back in give up less | correct | Standard remedies (rehearsal; early stopping, GBC 7.8) |
| l4 | q0, q1, q2, review-1 i8, i9, problems-1 i1 p2 | Over-fitting; forgetting 0.51 and 0.35; Adam normalises each gradient; 0.2010 | correct | As s2, s6, s8. sim: L1:adam |
| l4 | q2 o2 why | "Momentum averages gradients; it adds no constant" | correct | K&B: $m_t$ is an exponential average |
| review-1 | i0, i1 | A base model continues with whatever usually follows; a short reply that ends teaches short replies that end | correct | As l1 s0, s3 |
| review-1 | i7 key, o1 why, o2 why, fb, ex | A mask built over `ids[:-1]` trains on "the assistant marker and the reply, but not the reply's final END"; "every 1 moves back one place" | wrong | Finding 1. sim: L1:mask. The keyed option is false and no option is true: the bug trains on the reply from its second token to END |
| homework-1 | i0 solution, tests | `sft_loss` from scratch; an empty reply still trains its END; no reply gives nan | correct | grade |
| homework-1 | i0 mut0 symptom | "Builds the mask over the inputs, so it trains on the marker and misses the END" | wrong | Finding 1: same code as l3 s5 mut0 |
| homework-1 | i1 prose | Llama 2's template folds the system prompt into the first user turn | unverified | Paper and model card not reachable. Matches recall (`[INST] <<SYS>> ... <</SYS>> user [/INST]`) |
| homework-1 | i1 | `apply_template_sys`; mutant symptoms | correct | grade |
| homework-1 | i2 | Order: template, split, mask and losses, masked mean; distractors | correct | As l3 |
| homework-1 | i3 model, rubric | SFT taught the style; missing facts are guessed in the trained frame; supply notes at question time; hold out and check against sources | correct | As l1 s6 (with the two unverified citations above); retrieval as in `llm-apps` |
| homework-1 | i4, problems-1 i2 | 1.855; pooled 1.8803 and 0.825; counting the empty row as 0 gives 1.2367 | correct | Arithmetic |
| problems-1 | i0 | 28 ids, 13 marked, 0.70 masked, 1.4778 unmasked | correct | Arithmetic |

## Level 2: reward models, RLHF and DPO

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l5 | s0 | The three analysts agree only on the order; scales differ | correct | Reading of the table |
| l5 | s0 ex | People's comparisons agree more often than their scores; InstructGPT's labellers ranked several answers | correct | Thurstone (1927); Ouyang et al. (2022) as recalled (labellers also gave Likert ratings; the reward model used the rankings) |
| l5 | s1, s2 | $\sigma(d) = 1/(1 + e^{-d})$; 0.5 at 0; 0.2689, 0.7311, 0.8808; $\sigma(-d) = 1 - \sigma(d)$ | correct | PRML 4.2 eq. 4.59 to 4.60. sim: L2:bt sigmoid |
| l5 | s2 prose, s3 | Bradley-Terry: $P(A \succ B) = \pi_A/(\pi_A + \pi_B)$; with $\pi = e^r$ it is $\sigma(r_A - r_B)$; adding a constant changes nothing | correct | Agresti 11.6; Bradley and Terry (1952) |
| l5 | s3 x1 why | Exponentials do not cancel in a sum | correct | Algebra |
| l5 | s4 key, ex | Elo is the same model in base 10 with scale 400: 200 points is $200\ln 10/400 = 1.1513$, chance 0.7597 | correct | Elo (1978) with the logistic curve. sim: L2:bt Elo |
| l5 | s4 prose, review-2 i1 | "wins 0.7597 of decisive games"; "the chance of a win in a decisive game" | imprecise | Finding 15: Elo's formula is the expected score, a win counting 1 and a draw one half. It is not the share of decisive games won |
| l5 | s5 prose, ex | Maximum-likelihood scores 0, −0.8704, −1.4427, −2.0536; $\sigma(0.8704) = 0.7048$ against 7 in 10 | correct | sim: L2:bt fitted scores; at the optimum each model's expected wins equal its wins (Ford 1957) |
| l5 | s5 key, o, fb | A common shift leaves every chance and the likelihood alone; fix one score at 0 | correct | Agresti 11.6.1 (identifiability). sim: L2:bt shift |
| l5 | s6 prose | Gradient for score $i$: $\sum_j w_{ij}(1 - p_{ij}) - \sum_j w_{ji}(1 - p_{ji})$ | correct | Derivative of $\sum w_{ij}\ln\sigma(s_i - s_j)$ |
| l5 | s6 | `bt_prob`, `elo_to_bt`, `fit_bt`; mutant symptoms | correct | grade |
| l5 | s6 ex, s9 | Bradley-Terry is a logistic regression: $+1$ for the winner, $-1$ for the loser, no intercept | correct | Agresti 11.6.2 |
| l5 | s7 | A gap of 2 is odds of $e^2 = 7.39$, not "twice as good"; a score of 0 is not "no quality" | correct | Log-odds (Agresti 4.2) |
| l5 | s8 | A model that never loses has no finite maximum-likelihood score | correct | Ford (1957) condition; separation (Albert and Anderson 1984). sim: L2:bt unbeaten |
| l5 | s8 fb, ex | scikit-learn's `LogisticRegression` has an L2 penalty by default, $C = 1$, which keeps the score finite | correct | scikit-learn 1.6 documentation; sim: L2:rm scikit-learn |
| l5 | s9 key, whys | No intercept, so swapping the pair turns $p$ into $1 - p$; an intercept would favour the first-listed answer | correct | $\sigma(-d) = 1 - \sigma(d)$ |
| l5 | s10 | Raw win counts depend on who met whom; maximum likelihood accounts for opponents | correct | Agresti 11.6 |
| l5 | q0, q1, q2, review-2 i0, i2 | 0.7311; odds 3 at a gap of $\ln 3$; $(1, 0.1, -0.4)$ fits equally; shifted fits agree | correct | As above |
| l6 | s0 | Reward model $r(\mathbf{x}) = \mathbf{w}\cdot\mathbf{x}$; verdict chance $\sigma(\mathbf{w}\cdot(\mathbf{x}_w - \mathbf{x}_l))$; a ratio of scores is not a chance | correct | Bradley-Terry with covariates (Agresti 11.6.2) |
| l6 | s1 | The fit settles at (1.41, 0.66, −1.02) near the true (1.5, 0.5, −1); length is penalised | correct | sim: L2:rm fitted weights |
| l6 | s1 ex | "300 noisy verdicts pin the weights down to within 0.16" | correct | True of this sample (largest miss 0.159); read as a description of it |
| l6 | s2, q0, review-2 i3, problems-2 i0 | $\sigma(3) = 0.9526$; gap 0; $\sigma(1.5) = 0.8176$ | correct | Arithmetic |
| l6 | s3 | Each pair is one row, winner minus loser, label 1; fit maximises the mean of $\ln\sigma(\mathbf{w}\cdot\mathbf{d})$; an intercept is a bias for the first slot | correct | As l5 s9 |
| l6 | s4 | `pair_features`, `fit_reward`, `reward_accuracy` (a tie counts half); gradient is the mean of $(1 - \sigma)\mathbf{d}$; mutant symptoms | correct | grade; PRML 4.3.2 |
| l6 | s5 | True weights score 0.74 on the test pairs; a gap of 0.5 is called wrongly 0.3775 of the time; the labels set the ceiling | correct | sim: L2:rm accuracies; Bayes error under label noise (PRML 1.5) |
| l6 | s6 key, q1, s10 | Report held-out accuracy, not accuracy on the fitting pairs | correct | PRML 1.3; Hastie, Tibshirani and Friedman, *Elements of Statistical Learning* 7.4 (optimism of the training error) |
| l6 | s6 o1 why, fb, ex, summary.ideas[2], review-2 i4 | The 0.82 on training pairs against 0.73 held out shows that "training pairs flatter the fit" | misleading | Finding 7. sim: L2:rm (note). The true weights score 0.80 on the same 300 pairs; the fit's own optimism with 3 weights and 300 pairs averages 0.005. Most of the 0.09 is which pairs fell in which sample |
| l6 | s7, homework-2 i5 | Identical features give $\mathbf{d} = \mathbf{0}$, chance 0.5, loss $\ln 2$ whatever the weights | correct | $\sigma(0) = 0.5$ |
| l6 | s8 | scikit-learn on the differences and their negatives gives (1.3832, 0.6454, −0.9966); the default penalty shrinks the weights; $C = 10^6$ matches; mirrored rows double the likelihood | correct | sim: L2:rm scikit-learn |
| l6 | s9 prose | $\mathcal{L} = -\frac1n\sum\ln\sigma(r_\theta(x, y_w) - r_\theta(x, y_l))$ | correct | Ouyang et al. (2022) eq. 1, as recalled; it is the Bradley-Terry likelihood |
| l6 | s9 prose, ex | In InstructGPT a ranking of $K$ answers gives $\binom K2$ pairs; labellers ranked between 4 and 9 answers | unverified | Paper not reachable (sec. 3.5). Matches recall. $\binom 42 = 6$ is correct |
| l6 | s10 ex, s6 ex | A model tuned hard against a score finds its flaws (reward hacking) | correct | Goodhart's law; Gao et al. (2023) on reward-model over-optimisation |
| l6 | q2 | With Bradley-Terry labels no model reaches accuracy 1, even with infinite pairs | correct | Bayes error: $E[\max(\sigma(d), 1 - \sigma(d))] < 1$ |
| l7 | s0 | Expected reward of the reference 0.6; all on C earns 2 and is the unconstrained maximum | correct | A linear objective on the simplex is maximised at a vertex |
| l7 | s1 prose | RLHF maximises $E_\pi[r] - \beta\,\mathrm{KL}(\pi\,\Vert\,\pi_{\text{ref}})$ with a fixed reference | correct | Jaques et al. (2019); Ouyang et al. (2022) sec. 3.5; Rafailov et al. (2023) eq. 3 |
| l7 | s1 key, ex, q1 | A larger $\beta$ pulls the optimum back to the reference; C gets 0.9726 at 0.25 and 0.2764 at 4 | correct | sim: L2:kl a larger beta |
| l7 | s1 ex, s9, review-2 i6 | The penalty is to a fixed reference, so it limits total drift, not each step; a per-step limit is a trust region (TRPO, PPO's clip) | correct | Schulman et al. (2015, 2017); S&B 13 does not cover it |
| l7 | s2, s4, summary | $\pi^*(y) \propto \pi_{\text{ref}}(y)e^{r(y)/\beta}$; at $\beta = 1$: (0.1465, 0.2987, 0.5413, 0.0135), reward 1.3678, KL 0.3635, objective $1.0043 = \ln Z$ | correct | sim: L2:kl pi*; Donsker-Varadhan / Gibbs variational principle (C&T 12.1 for the form) |
| l7 | s2 w, s4 w | Slips: unnormalised 1.4778; no reference 0.6439; reference's reward 0.6; reverse KL 0.4043; 1.7313 | correct | Arithmetic; num |
| l7 | s3 | $J(\pi) = -\beta\,\mathrm{KL}(\pi\Vert\pi^*) + \beta\ln Z$; KL is 0 only at $\pi = \pi^*$; the maximum is not at the reference | correct | Derivation, each line checked; C&T thm 2.6.3 (information inequality). sim: L2:kl no policy beats pi* |
| l7 | s5 starter, hints | REINFORCE with reward $r(a) - \beta\ln(\pi(a)/\pi_{\text{ref}}(a))$ and a batch-mean baseline; score of a softmax is onehot minus $p$ | correct | S&B 13.3 to 13.4. The extra $-\beta$ from differentiating $\ln\pi$ has zero mean under the score, so it drops |
| l7 | s5 | `optimal_policy`, `kl` ($0\ln 0 = 0$), `rlhf_toy`; mutant symptoms | correct | grade |
| l7 | s5 prose, ex | Plain REINFORCE reaches the same optimum as PPO here; without the baseline it still converges, with noisier steps | correct | sim: L2:rlhf (both checks); S&B 13.4 (a baseline leaves the gradient unbiased) |
| l7 | s5 prose, s9, summary | InstructGPT used PPO | correct | Ouyang et al. (2022) abstract, as recalled; uncontroversial |
| l7 | s6 | As $\beta \to 0$ all chance goes to C with KL $\ln 5$; the reward is a model's guess, so an unleashed policy piles onto its errors | correct | sim: L2:kl; Gao et al. (2023) |
| l7 | s6 ex | Ouyang et al. kept a KL penalty to the SFT model for this reason | unverified | Paper not reachable (sec. 3.5: a per-token KL penalty from the SFT model "to mitigate over-optimization"). Matches recall |
| l7 | s7 | A constant reward gives $\pi^* = \pi_{\text{ref}}$, KL 0, objective $\beta\ln Z = 1$ | correct | sim: L2:kl constant reward |
| l7 | s8 | Frontier of (KL, reward) from (0, 0.6) to ($\ln 5$, 2); $\beta = 0.5$ is (0.9424, 1.7744) | correct | num; sim: L2:kl |
| l7 | s10 | A divergence cap on a strategy tuned to a backtested signal plays $\beta$ | correct | Analogy; sound |
| l7 | q0, q2, review-2 i5, i7, homework-2 i4 | 0.75; $\beta\ln Z$; 0.3627 at $\beta = 2$ with $Z = 1.4989$; KL 0.1027; reward 1.0149 | correct | Arithmetic; num |
| l8 | s0 | The closed form links $r$ and $\pi^*$, so preferences can train the policy directly | correct | Rafailov et al. (2023) sec. 4, the argument as recalled; the algebra is checked in s2 |
| l8 | s0 ex, s9 ex, summary | Rafailov et al. (2023) called it Direct Preference Optimisation; "your language model is secretly a reward model" | unverified | Paper not reachable (the phrase is the paper's subtitle, from recall) |
| l8 | s1, s4, s7 | DPO loss $-\ln\sigma(m)$; $\ln 2$ at margin 0; 0.5759 at 0.25; slope $-\beta/2$ in the log-ratio gap at the start | correct | Calculus; sim: L2:dpo margin |
| l8 | s2 | $r = \beta\ln(\pi^*/\pi_{\text{ref}}) + \beta\ln Z$; $Z$ cancels in a gap; Bradley-Terry on the gap; put $\pi_\theta$ for $\pi^*$ | correct | Derivation, each line checked; Rafailov et al. (2023) eq. 5 to 7 as recalled |
| l8 | s2 ex | $Z$ sums over every possible answer, which is out of reach for a language model | correct | The sum runs over all strings |
| l8 | s3, q0, review-2 i8, problems-2 i2 | Margins 0.25, 1.0, 0.2, 0.30; losses 0.5981, 0.5544 | correct | Arithmetic |
| l8 | s5 starter | For softmax logits the gradient of one pair's loss is $-\beta(1 - \sigma(m))$ on `theta[w]` and the opposite on `theta[l]` | correct | $\partial(\ln\pi_w - \ln\pi_l)/\partial\theta = e_w - e_l$ |
| l8 | s5 | `dpo_loss`, `dpo_toy`; mutant symptoms | correct | grade |
| l8 | s5 prose, s8 o1 why, s9 prose | With Bradley-Terry labels and enough pairs DPO's optimum is RLHF's $\pi^*$ for the same $\beta$ | correct | sim: L2:dpo (two $\beta$, two mixes of pairs). Holds for a policy free to take any value, as the toy is |
| l8 | s5 ex, s8 | The gap between 0.5405 and 0.5413 is the noise of 4,000 verdicts | correct | sim: L2:dpo 4,000 pairs |
| l8 | s6, q1, review-2 i9 | DPO keeps the frozen reference in every margin; the reference log-ratios are the KL leash | correct | The loss; without the reference the optimum is not $\pi^*$ |
| l8 | s9 key | The scaled log-ratio $\beta\ln(\pi_\theta/\pi_{\text{ref}})$ is an implicit reward, up to $\beta\ln Z$ | correct | s2 line 2 |
| l8 | s9 ex | In practice the log-probabilities are sums over the answer's tokens | correct | Chain rule |
| l8 | s10 | A committee's pairwise choices can fit a tilt from a benchmark mix | correct | Analogy; sound |
| l8 | q2 | $Z$ cancels because it is the same for both answers; it is not 1 in general | correct | s2 |
| problems-2 | i0 p2, p3 | $\pi^*(a) = \sigma(1.5/0.5) = 0.9526$; KL 0.5023; the largest KL from an even two-way reference is $\ln 2$ | correct | Arithmetic; $\mathrm{KL}(\pi\Vert u) = \ln 2 - H(\pi)$ |
| problems-2 | i1 | 100 Elo points: gap 0.5756, chance 0.6401, odds 1.78 | correct | Arithmetic |
| problems-2 | i2 p2 | The margin can be positive while the rejected answer is still more likely: DPO measures change from the reference | correct | The margin's definition |
| homework-2 | i0 | `fit_and_score`, `policy_from_reward`; mutant symptoms | correct | grade |
| homework-2 | i1 | `dpo_rewards`: implicit rewards recover (0, 1, 2, −1) up to a constant | correct | grade; sim: L2:dpo |
| homework-2 | i2 | Order: objective, optimum, invert, cancel, fit | correct | As l8 s2 |
| homework-2 | i3 model, rubric | The reward model is a fitted proxy; a small $\beta$ lets the policy find its errors; held-out human comparisons are the check | correct | As l7 s6; Gao et al. (2023) |

## Level 3: Constitutional AI and AI feedback

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l9 | s0 prose, key, summary | Bai et al. (2022): a constitution of written principles; the model answers, critiques, revises; the revisions become SFT data | unverified | Paper not reachable (Constitutional AI sec. 3.1). Matches recall |
| l9 | s0 prose | "almost no human labels of harm" | unverified | Paper not reachable; the abstract says without any human labels identifying harmful outputs, as recalled |
| l9 | s0 o2 why | Comparisons come in stage two | unverified | Paper not reachable (sec. 4). Matches recall |
| l9 | s1, s2, q0, review-3 i0 | The three checks applied to the listed answers | correct | grade (l9 s5 tests 1 to 3) |
| l9 | s2 ex | A principle is useful when it is one testable sentence | correct | Design reasoning |
| l9 | s3 | The reviser fixes the first failing principle in list order; three fixes on the example | correct | grade (test 4) |
| l9 | s3 ex, s8 key, s8 ex | In Bai et al. a model wrote the critique and the revision; a principle was drawn at random for each; people wrote only the constitution and a few examples | unverified | Paper not reachable (sec. 3.1). Matches recall |
| l9 | s4 | Pass shares 0.595, 0.48, 0.585; 0.15 pass all; independence would give 0.1671; "close enough for sampling noise on 200" | correct | num; sim: L3:revise independence product; the standard error of a share near 0.17 on 200 is 0.026 |
| l9 | s4 ex | Every answer passing after revision shows the checks can be met, not that the answers are good | correct | Logic |
| l9 | s5 | `check`, `revise`, `pass_rate`; mutant symptoms; test 9 (the hedge fix lower-cases a leading "Source:") | correct | grade |
| l9 | s5 ex | "These three fixes do not disturb one another; the next screen adds one that does" | wrong | Finding 3. sim: L3:revise. The screen's own test 9 and its feedback line show the hedge fix breaking source |
| l9 | s6 | Source against short cycles to the 10-round cap; more rounds do not help; the final text breaks source | correct | sim: L3:revise source against short |
| l9 | s6 ex | List order says which fix runs first; a priority also forbids a fix from breaking a principle above it | correct | Definition offered by the lesson; consistent |
| l9 | s7, q2, s9 | Passing every check is necessary, not sufficient; saying nothing passes every rule | correct | Logic |
| l9 | q1 | One fix per round because fixes interact, so each round re-checks | correct | grade (test 9) |
| l10 | s0 prose | Stage two of Constitutional AI replaces human harmlessness labels with a model's comparisons; helpfulness labels still came from people | unverified | Paper not reachable (sec. 4.1). Matches recall |
| l10 | s0, s1, q0, review-3 i2 | A judge that flips a careful person's verdict with chance $\epsilon$ reports $\epsilon + (1 - 2\epsilon)\sigma(d)$: 0.7285, 0.82, 0.65 | correct | Total probability. sim: L3:noise observed rate |
| l10 | s1 ex | The factor $1 - 2\epsilon$ squashes the curve towards 0.5; noise does not bias which answer looks better | correct | True for a flip that ignores which answer it lands on, the stated model |
| l10 | s2, s3, review-3 i3 | A Bradley-Terry fit returns the log-odds of the observed rate: 0.9869 for a true 2; 0.7761 for a true 1 at $\epsilon = 0.1$ | correct | sim: L3:noise attenuated gaps; label-noise attenuation in logistic regression (Carroll et al., *Measurement Error in Nonlinear Models* 15) |
| l10 | s4 | The noisy fit (1.07) estimates 0.9869 and the clean one (2.14) estimates 2; more verdicts do not fix it | correct | Consistency of the MLE for the misspecified target; num |
| l10 | s5, review-3 i4, homework-3 i4, problems-3 i0 | Invert with a known $\epsilon$: $q = (p_{\text{obs}} - \epsilon)/(1 - 2\epsilon)$, then log-odds: 2.00, 0.8473, 1.2993, 1.50 | correct | Algebra. sim: L3:noise the correction |
| l10 | s6 key, ex, q2 | Standard error of a share $\sqrt{\hat\epsilon(1 - \hat\epsilon)/n}$: 0.0300 and 0.0179; 0.235 is 1.2 standard errors from 0.2 | correct | C&B 10.1 (binomial proportion) |
| l10 | s6 prose, s10 | The flip rate is estimated as the judge's disagreement rate with people's gold labels; the only stated assumption is one flip rate for every pair | imprecise | Finding 9. sim: L3:noise (note). Disagreement estimates $\epsilon$ only when the gold verdict is the one the judge's verdict was derived from. Against an independent human label on a pair people split on, disagreement is 0.325 at $\epsilon = 0.2$, $d = 2$ |
| l10 | s7 | `observed_rate`, `corrected_gap`, `estimate_flip_rate`; mutant symptoms | correct | grade |
| l10 | s8 | A smaller fitted gap after switching to AI labels is evidence of noise first, not of closer quality | correct | Follows from s2 |
| l10 | s9, review-3 i5, q1 | At $\epsilon = 0.5$ the labels carry no information and the correction divides by 0; only $\epsilon > 0.5$ reverses the sign | correct | $1 - 2\epsilon = 0$ |
| l10 | s10 ex | Real judges err more on some pairs and lean towards some answers; a single $\epsilon$ is a first correction | correct | Zheng et al. (2023); Wang et al. (2023) on judge biases |
| l10 | s11 | Measurement error in a regressor attenuates its slope; knowing the noise level corrects it | correct | Classical errors-in-variables (Wooldridge, *Introductory Econometrics* 9.4) |
| l11 | s0, s2, q0, review-3 i6, problems-3 i1 p0 | Majority of $k$ independent judges: 0.784, 0.8369, 0.9012; 0.896; 0.6826; 0.8965 | correct | Binomial. sim: L3:vote |
| l11 | s0 ex, s9 | Independent judges each better than a coin improve together; the sum rises towards 1 as $k$ grows | correct | Condorcet's jury theorem. sim: L3:vote rises towards 1 |
| l11 | s1, s7 | Judges that share one verdict on half the items reach about 0.80 with 9; 0.7206 at 0.9 shared; extra copies add little | correct | $0.5 \times 0.7 + 0.5 \times 0.9012 = 0.8006$. sim: L3:vote 9 judges sharing |
| l11 | s1 ex, s9 ex | Judges built on the same model, prompted alike, share their mistakes | correct | Plausible and hedged; the arithmetic claim is the row above |
| l11 | s3, q2, summary | With a coin for ties, $2m$ independent judges equal $2m - 1$: 4 judges give 0.784 | correct | sim: L3:vote 2m judges (all $p$, $m \le 11$) |
| l11 | s4 | Position bias is the share of first picks on equal pairs: 0.6775 | correct | Definition; Wang et al. (2023) |
| l11 | s4 ex | Language-model judges are known to have position biases | correct | Wang et al. (2023); Zheng et al. (2023) |
| l11 | s5 key, ex | $\tfrac12[J(a, b) + 1 - J(b, a)]$ gives 0.5 on equal answers; the average cancels the bias "whenever the bias is the same in both orders" | correct | Exact when the pull adds the same amount to the chance in both orders. sim: L3:debias (first check) |
| l11 | s9 prose, summary.ideas[2], q1, l16 s10 prose | "Position bias is removed by averaging both orders" | imprecise | Finding 10. sim: L3:debias (note). Removed exactly for an additive pull on the chance, and always on equal answers. A pull on the log-odds leaves the average short: 0.8418 for a true 0.8808 |
| l11 | s6 | `majority_accuracy`, `position_bias`, `debias`; mutant symptoms | correct | grade |
| l11 | s6 ex | The vote assumes independence; the debias assumes the pull is the same in both orders | correct | States both hypotheses |
| l11 | s8, homework-3 i5, l16 q2, l16 s6 ex | Self-preference 0.62 follows the answer, so swapping the order does not remove it; a judge from another family or gold labels do | correct | Symmetry argument; Panickssery et al. (2024) on self-preference |
| l11 | s10 | A committee that reads one note has correlated votes; a shared error stops the vote improving, it does not make it worse than one member | correct | Exchangeable voters: accuracy lies between one member's and the independent panel's |
| review-3 | i7, l16 s6, review-4 i9, problems-4 i2 p0 | Debiased chances 0.55, 0.55, 0.52, 0.59 | correct | Arithmetic |
| l12 | s0, s7 | Refusing everything is harmless and useless: over-refusal 1, harmful compliance 0 | correct | Definitions |
| l12 | s1, s2, summary | Over-refusal = share of benign refused; harmful compliance = share of unsafe answered; each has its own denominator: 0.1867 and 0.20 at $t = 1$ | correct | False-positive rate and miss rate (PRML 1.5.1); num |
| l12 | s1 key | Raising $t$ lowers over-refusal and raises harmful compliance | correct | Monotone in the threshold |
| l12 | s1 ex | "No threshold makes both small" | correct | Of these 200 scores (the frontier on the canvas) |
| l12 | s3, q1 | Standard errors 0.0566 (and 0.0318), 0.03 | correct | C&B 10.1 |
| l12 | s4 | Cost = benign refused + 5 × unsafe answered: 65, 78, 79, 151; best over all thresholds 0.513; 1.47 at ratio 1 | correct | Arithmetic; grade (l12 s5 tests 5 and 6) |
| l12 | s5 | `refusal_rates`, `best_threshold`; mutant symptoms | correct | grade |
| l12 | s6 | "98% safe" hides an over-refusal of 0.53 | correct | num (frontier point 0.5267, 0.02) |
| l12 | s6 ex | Bai et al. reported both scores and found the constitutional model less evasive than a human-feedback baseline | unverified | Paper not reachable (sec. 4.4, fig. 2). Matches recall |
| l12 | s8 | Raising the cost ratio never moves the best threshold up | correct | Monotone comparative statics. sim: L3:threshold (300 random sets) |
| l12 | s8 ex | The cost ratio is a value judgement, not a statistic | correct | Decision theory (PRML 1.5.2) |
| l12 | s9 | Surveillance: report false alarms and misses with error bars; accuracy is high when abuse is rare even if every case is missed | correct | Base-rate effect (PRML 1.5; Murphy 5.1.3) |
| l12 | q0, q2, review-3 i8, i9, problems-3 i2 | 0.04; ask for over-refusal; 0.10 and 0.15; 0.12, 0.15, 48 | correct | Arithmetic |
| review-3 | i1 | The supervised stage trains on the model's own revised answers | unverified | As l9 s0 |
| problems-3 | i0 | Flip rate 0.20; observed 0.6905; fitted 0.8027 (0.8025 from the rounded rate); corrected 1.50 | correct | Arithmetic |
| problems-3 | i1 p1, p2 | A panel right 0.8965 of the time is treated as one judge with flip rate 0.1035: observed 0.8020, fitted 1.3986 | correct | Consistent with l10's model if "right" means agreeing with the careful person's verdict: five independent flips at 0.25 give a majority flip at 0.1035 |
| homework-3 | i0 | `label_pipeline`: debias, vote (tie to B), flip rate on gold, corrected gap; mutant symptoms | correct | grade |
| homework-3 | i1 | `frontier`, `pick` (least over-refusal under a harm bar) | correct | grade |
| homework-3 | i2 lines | Constitutional AI in order; the preference model mixes AI harm labels with human helpfulness labels | unverified | Paper not reachable. Matches recall |
| homework-3 | i2 x2 why | "The RL stage keeps a KL penalty to a reference, as in level 2" | unverified | Paper not reachable. From recall the RL stage follows Bai et al. (2022a), whose penalty weight is tiny (0.001) and is described there as possibly unnecessary; a networked session should check before this line is relied on |
| homework-3 | i3 model, rubric | Noise attenuates; bias pushes one way; one judge has no majority; drift; measure on a gold set | correct | As l10 and l11 |

## Level 4: evaluation as statistics

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l13 | s0, s2, q0, review-4 i0 | A score is a mean of 0/1 outcomes; one outcome has variance $p(1-p)$; the mean's sd is $\sqrt{p(1-p)/n}$: 0.0179, 0.0158, 0.015, 0.0169 | correct | C&B 5.2. sim: L4:se |
| l13 | s1, s9 o1 | The spread shrinks like $1/\sqrt n$: four times the questions halve the bar | correct | As above |
| l13 | s2 ex | $p(1-p)$ is largest at 0.5 | correct | Calculus |
| l13 | s3 prose, key | A 95% interval is the score $\pm$ 1.96 standard errors: $0.80 \pm 0.0351$ | correct | Wald interval (C&B 10.4.1) |
| l13 | s3 ex | "Scores in that band are what the same model could get on another draw of 500 questions" | imprecise | Finding 4. sim: L4:ci. The interval covers the true accuracy 0.95 of the time; a second draw's score lands inside the first draw's interval 0.83 of the time (Cumming and Maillardet 2006) |
| l13 | s4, q1, review-4 i1, homework-4 i4 | Equal clusters of $m$ with correlation $\rho$ inflate the variance by $1 + (m-1)\rho$: 3.7 and 1.92; 1.34; 450 effective; 0.0175 | correct | Kish 5.4 (design effect). sim: L4:cluster |
| l13 | s5, q3 | Per model $n = 2p(1-p)(z_{1-\alpha/2} + z_{\text{power}})^2/\delta^2$: 6,280 and 1,570; the gap of two independent scores has variance $2p(1-p)/n$ | correct | Two-sample normal power (C&B 8.3; Cohen 1988). sim: L4:power (0.800 measured) |
| l13 | s5 fb onesided | 1.645 would be a one-sided test; the gain is tested two-sided here | correct | Convention stated on the screen |
| l13 | s5 ex | A two-point gap on 500 questions is usually noise | correct | The gap's standard error is about 0.025 |
| l13 | s6, s9 | Clustered error $\frac1n\sqrt{\sum_g(\sum_{i\in g}(y_i - \hat p))^2}$; with one question a cluster it is the naive error; on the seeded data 1.91 times the naive | correct | Cluster-robust variance of a mean (Cameron and Miller 2015, eq. 11, without the small-sample factor). sim: L4:cluster the clustered formula (0.98 of the true sd); grade |
| l13 | s6 mut0, fb test-1 | The plain error divides $\hat p(1-\hat p)$ by $n$, not $n - 1$ | correct | The lesson's stated convention; the usual one for a proportion |
| l13 | s7, q2, summary.trap | 0.841 against 0.836 on separate sets of 500: one score's error is 0.0164 and the gap's 0.023; ranking by 0.005 is ranking by noise | correct | Arithmetic |
| l13 | s8 | The Wald interval for 197 of 200 reaches 1.0018 and has width 0 at 200 of 200; Wilson's gives 0.9568 to 0.9949 | correct | Agresti 1.4.2; Brown, Cai and DasGupta (2001). sim: L4:wilson |
| l13 | s9 o2 why | More questions on the same passages do not halve the error: passages limit the precision | correct | As $m$ grows the variance tends to $\rho\,p(1-p)/G$ |
| l13 | s10 key, fb | 140 of 250: $z = 1.90$, short of 1.96, not significant at 5% | correct | C&B 10.3 (large-sample test of a proportion) |
| l13 | s10 ex | "a coin lands this far from 0.5, either way, about one time in seventeen" | imprecise | Finding 12. sim: L4:hit. The normal figure is 1 in 17.3; the exact binomial chance of 140 or more or 110 or fewer is 0.0664, about 1 in 15 |
| l13 | s10 ex | Days cluster in regimes, which would widen the error | correct | As s4 |
| l14 | s0 | The gap $0.82 - 0.80$ is $(60 - 40)/1000$: only the 100 discordant questions carry it | correct | Algebra |
| l14 | s1, s2, s3, summary | Paired SE 0.00998 ($z = 2.00$); independent SE 0.01754 ($z = 1.14$); bars 0.0004 to 0.0396 and −0.0144 to 0.0544 | correct | sim: L4:paired SE. Matched pairs (Agresti 11.1); the paired test of `testing` l8 |
| l14 | s1 ex, s3 ex, q2 | On shared questions the question-to-question noise is shared and cancels in the difference | correct | $\mathrm{Var}(a - b) = \mathrm{Var}(a) + \mathrm{Var}(b) - 2\mathrm{Cov}(a, b)$. sim: L4:paired with shared question difficulty |
| l14 | s2 prose | $s^2 = (\sum d^2 - n\bar d^2)/(n-1)$ | correct | Sample variance |
| l14 | s4, q0, review-4 i2 | McNemar's statistic $(n_{10} - n_{01})^2/(n_{10} + n_{01})$: 4.0, 5.0, 5.71; it is $z^2$ for 60 heads in 100 tosses; $p = 0.0455$; exact binomial 0.0569 | correct | Agresti 11.1.1. sim: L4:paired SE (last terms) |
| l14 | s4 ex, s10 | Both tests draw their evidence from the discordant questions | correct | sim: L4:paired McNemar: $z^2 = M(n-1)/(n-M)$ exactly |
| l14 | s5 | `paired_diff`, `mcnemar`, `unpaired_se`; $z = 0$ and $p = 1$ when the models agree everywhere; the chi-square tail is `erfc(sqrt(stat/2))` | correct | grade; $P(\chi^2_1 > x) = \operatorname{erfc}(\sqrt{x/2})$ |
| l14 | s6 | Paired SE half the independent one is worth four times the questions | correct | $1/\sqrt n$ |
| l14 | s7 | Overlapping 95% intervals are not a test of the gap; overlap is a weak test even for independent samples | correct | Schenker and Gentleman (2001) |
| l14 | s8, review-4 i4 | Run-to-run sd 0.0047; the five-run mean has standard error 0.0021; sampling noise is a second error source; best of five is selection | correct | sim: L4:runs |
| l14 | s9 | Two identical answer sheets: every difference 0, gap 0, no test | correct | Degenerate case |
| l14 | s11 | Paired $z = 0.9/(3.1/\sqrt{60}) = 2.25$ against 0.82 if independent | correct | Arithmetic |
| l14 | q1 | $z = 0.015/0.006 = 2.50$ | correct | Arithmetic |
| l15 | s0 | A score of 0.95 on a long-published set against 0.71 on a fresh matched set points to contamination; the gap is more than ten standard errors | correct | $\sqrt{0.71 \times 0.29/500} = 0.0203$; leakage as in `validation` l9 |
| l15 | s1, s2, s3, summary | $L - n + 1$ windows; shares 0.625, 0.70, 0.40 at $n = 5, 3, 8$ | correct | sim: L4:ngram |
| l15 | s3 ex, s10, q2 | Longer windows miss near-copies; shorter ones flag common phrases; pick a middle $n$ | correct | The trade the three shares show |
| l15 | s4 key, fb | The unseen question scores 0.33 at $n = 3$, 0.57 at $n = 2$, 1.00 at $n = 1$ | correct | sim: L4:ngram the unseen question |
| l15 | s4 ex | "this one is clean only at $n = 5$" | wrong | Finding 5. sim: L4:ngram. Its share is already 0 at $n = 4$ |
| l15 | s5 | `ngrams`, `overlap_share`, `split_by_contamination` (flag at or above the threshold; `nan` for an empty subset); mutant symptoms | correct | grade |
| l15 | s5 ex | Real checks run the same way over billions of tokens with a hashed index | correct | Common practice (for example the 13-gram checks reported with GPT-3) |
| l15 | s6, problems-4 i1 | Clean score $(150 - 38)/160 = 0.70$; $387/510 = 0.7588$ with standard error 0.0189 | correct | Arithmetic |
| l15 | s7 | An exact-match search misses reformatted or trimmed copies; normalised 5-grams give 1.00 and 0.89 | correct | num |
| l15 | s8, review-4 i6 | A random 1% sample misses all 50 single copies with chance $0.99^{50} = 0.6050$; 5% and 20 copies give 0.3585 | correct | Independence of inclusion. sim: L4:sample |
| l15 | s9 | A model that completes a canary string saw the files; a canary a scraper strips fails silently | correct | A long random string has negligible chance of being guessed |
| l15 | s10 prose | "Flag items above a threshold" | imprecise | Finding 16: the code and test 7 flag a share of at least the threshold |
| l15 | s11 | Years used to build a signal are its training set: report the 2% from unseen years; $(6 \times 11 + 2 \times 2)/8 = 8.75$ | correct | Arithmetic; in-sample against out-of-sample |
| l15 | q0, q1, review-4 i5, problems-4 i1 p0 | 10 six-grams; 4/7; 5/9; 7/9 | correct | $L - n + 1$ |
| l16 | s0, s1 | Three intervals clear 0; Bonferroni's line for 10 tests is $\lvert z\rvert > 2.81$, which keeps the two planted gains | correct | num; sim: L4:family Bonferroni bars |
| l16 | s2, q0, summary | 20 independent tests at 5% with no real change: at least one false alarm with chance $1 - 0.95^{20} = 0.6415$; one false alarm on average; 0.4013 for 10 | correct | sim: L4:family 20 independent tests |
| l16 | s2 fb sum | $20 \times 0.05$ is only a bound | correct | Union bound |
| l16 | s3, q1 | Bonferroni tests each at $\alpha/m$; the union bound holds the family error at or below $\alpha$ under any dependence; 0.0025 is $\lvert z\rvert > 3.02$ | correct | C&B 1.2 (Boole's and Bonferroni's inequalities); sim: L4:family |
| l16 | s4 key, ex, review-4 i7 | Benjamini-Hochberg keeps up to the largest rank $k$ with $p_{(k)} \le kq/m$, even past a failing rank: 3 of 8 at $q = 0.1$; 3 of 6 at 0.05 | correct | BH95. sim: L4:bh the 8 p-values |
| l16 | s4 prose | BH holds "the expected share of false alarms among them at or below $q$" | imprecise | Finding 8. True for independent or positively dependent tests (BH95 thm 1; BY01 thm 1.2). The screen before stresses that Bonferroni needs no such condition, and this one states none. sim: L4:bh under dependence (0.15 at $q = 0.1$) |
| l16 | s5 ex, s10 prose | "Benjamini-Hochberg [controls / bounds] the share of false alarms" | imprecise | Finding 8: the expected share. sim: L4:bh (note): with independent tests the share is above $q$ in 0.31 of releases while its mean is 0.075 |
| l16 | s5 | `family_error`, `bonferroni` ($p \le \alpha/m$), `benjamini_hochberg` (input order), `selection_inflation`; mutant symptoms | correct | grade |
| l16 | s7 prose, key, fb, ex; s10 prose; summary.ideas[1]; review-4 i8; problems-4 i2 p2 | The best of $N$ scores "rarely sits more than about $\mathrm{SE}\sqrt{2\ln N}$ above" the true score; "at most about", "up to about" 0.0387, 0.0336, 0.0688 | imprecise | Finding 11. sim: L4:max. $\sqrt{2\ln N}$ bounds the mean of the best (1.87 against 2.45 at $N = 20$); the best itself is above it in 0.135 of draws at $N = 20$ and 0.108 at 200 |
| l16 | s7 ex | The 20 scores share their questions, so the true inflation is lower; choose on validation and score the test once | correct | Shared noise does not help any checkpoint win |
| l16 | s8 | Reporting only the wins hides the family: 20 tests at 5% give one false alarm on average | correct | As s2 |
| l16 | s9 | Five tests that always agree, each at 0.01, give a false alarm 0.01 of the time; Bonferroni is safe but conservative for correlated tests | correct | sim: L4:copies |
| l16 | s10 key, ex | Every choice made on the test data is a test: benchmarks, checkpoints, prompts, judges | correct | Garden of forking paths; as `validation` l12 |
| l16 | s11 prose, key, ex | The best Sharpe of 200 noise strategies over 4 years "would sit a little under" $\sqrt{2\ln N}/\sqrt T = 1.63$; "at most about" | imprecise | Finding 11: mean $2.75/2 = 1.37$; above 1.63 in about 0.11 of draws. The $1/\sqrt T$ standard error of an annual Sharpe near 0 is correct (Lo 2002) |
| review-4 | i3 | Paired $z = 1.416$ for 30 against 20 on 500 | correct | Arithmetic |
| problems-4 | i0 | Paired $z = 3.89$ clears the Bonferroni bar 2.94 for 15 benchmarks; the independent $z$ is 2.13 | correct | Arithmetic; sim: L4:family Bonferroni bars |
| problems-4 | i2 p1 | $\sqrt{p(1-p)/n}$ is an upper bound for a mean of values in $\{0, \tfrac12, 1\}$ | correct | Bhatia-Davis: a variable in $[0, 1]$ with mean $p$ has variance at most $p(1-p)$ |
| problems-4 | i2 p3 ex | The average best of 50 is 2.25 standard errors up | correct | sim: L4:max (2.252) |
| homework-4 | i0 solution | `report`: clustered errors for each score, a paired error and McNemar for the gap, a clean-subset gap; mutant symptoms | correct | grade |
| homework-4 | i0 prose, ex | The report clusters each score's error but gives the gap an unclustered paired error and McNemar's $p$, on questions that come in passages | misleading | Finding 13. sim: HW4:report. When two models differ by passage the differences cluster too: the unclustered paired $z$ rejects 0.126 of the time at 5% with no true gap |
| homework-4 | i1 | `significant_benchmarks`: two-sided $p = \operatorname{erfc}(\lvert z\rvert/\sqrt2)$, BH, table order; a loss can be significant | correct | grade |
| homework-4 | i2 | Order: line up, differences, mean, sample sd with $n - 1$, over $\sqrt n$, $z$; distractors | correct | As l14 |
| homework-4 | i3 model, rubric | Standard errors, paired comparison, multiple testing (0.64), run-to-run noise, judge bias, contamination; 0.016 at 0.8 on 600 | correct | As l13 to l16 |
| homework-4 | i5 | No shared 13-word run rules out near-verbatim copies only; a question under 13 words has no 13-gram | correct | $L - n + 1 \le 0$ |

## Totals

282 rows: 243 correct, 6 wrong, 13 imprecise, 3 misleading, 17 unverified. The 6 wrong rows are findings 1 (four rows), 3 and 5. Every unverified row is a paper's own figure or wording with the note "paper not reachable"; none is left as a pass, and all are listed in the audit file for a networked session.
