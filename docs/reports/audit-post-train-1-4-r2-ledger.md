# Claim ledger: post-train L1 to L4, round 2 (blind)

Auditor: round 2, session AO. Columns: file, JSON path, claim (short), verdict, basis. Every string of every file was read (lessons, reviews, homework, problem sets, the four `post_ops` modules). A row groups a screen's key, its wrong options, slips, hints, feedback and explain where they state one claim by one piece of reasoning; a line that states a claim of its own, or that fails, has its own row. This is coarser than one row per hint line: the count of rows is not the count of lines read. Paths use `S[n]` for `screens[n]`, `Q[n]` for `quiz[n]`, `I[n]` for `items[n]`. "sim Cn" points to check `Cn` in `docs/reports/post-train-concepts-r2.py`; "ran" means the code was run through `grade-all.mjs --code` or the venv. GBC = Goodfellow, Bengio and Courville; C&T = Cover and Thomas; C&B = Casella and Berger.

## Level 1

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | S[0].explain | A base model gives the next character of a document; an answer is one possible continuation | correct | GBC 12.4.1 (language model as $p(x_t \mid x_{<t})$); Ouyang et al. 2022 section 1 |
| l1 | S[0].options[2].why | Nothing in its training shows refusing | correct | training text is Shakespeare only (gpt L3 data) |
| l1 | S[1].feedback, explain | New line gets 0.76 to 0.80 on all three prompts | correct | sim C1 (forward pass on shipped weights) |
| l1 | S[1].options[1].why | "Capitals together get under a tenth" | wrong | sim C1: the 26 capitals together take 0.190, 0.228 and 0.221 on the three prompts; only the four on the canvas (W, A, H, T) sum under a tenth (0.084, 0.093, 0.078). Finding 1 |
| l1 | S[1].options[2].why | A space is not among the likely characters | correct | sim C1: space outside the top five on each prompt |
| l1 | S[2].prose, table | InstructGPT: three stages, SFT on demonstrations, reward model on rankings, RL (PPO) on prompts against the reward | correct | Ouyang et al. 2022 section 3.1, figure 2 |
| l1 | S[2].explain | Training on prompts with ideal responses is called instruction tuning | correct | standard usage (Wei et al. 2022 FLAN; HF LLM course ch. 11) |
| l1 | S[3] key, whys | Only the example that ends with the end marker teaches a stop; each example teaches what it shows | correct | maximum likelihood fits the data distribution; EOS convention, GBC 10.2.3 |
| l1 | S[4].prose | InstructGPT: about 13,000 SFT prompts; GPT-3 trained on 300 billion tokens | unverified | paper not reachable. Recalled as Ouyang et al. 2022 table 6 (12,725 SFT training prompts) and Brown et al. 2020 section 2.2 (300 billion tokens) |
| l1 | S[4] key 2,560,000; slips 512, 80,000 | $5000 \times 16 \times 32$ | correct | arithmetic; 2,560,000 / 2,306 = 1,110; / 225,000 = 11.4 |
| l1 | S[4].explain | Zhou et al. (2023) fine-tuned on 1,000 examples; knowledge from pretraining, SFT selects style; "a finding, not a law" | unverified | paper not reachable for the figure 1,000 (recalled from the LIMA abstract); the hedge is appropriate |
| l1 | S[5] code | `continue_text` slices the prompt off `sample_text`; `format_examples` | correct | ran: solution passes, starter and 4 mutants fail |
| l1 | S[6] key, explain | SFT taught the frame and the stop, not the names; facts not already known are learnt poorly | correct | Gekhman et al. 2024 abstract (new-knowledge examples learnt slower, raise hallucination); table from number script |
| l1 | S[7] key, explain | Off-coverage prompt gets the nearest trained reply shape | correct | table shown; standard distribution-shift reading |
| l1 | S[8].prose, formula | $\mathcal{L}_{SFT} = -\sum_t \ln p_\theta(y_t \mid x, y_{<t})$, same cross-entropy, response only scored | correct | Ouyang et al. 2022 section 3; HF chat-template course (assistant-only loss is the common convention; some pipelines score all tokens) |
| l1 | S[8].options[2].why | "Only three embedding rows are added" | imprecise | l2 S[3] itself adds three head columns and three biases as well (195 numbers); no layer is added, which is the point. Finding 9 |
| l1 | S[9] key, explain | A base model continues the question; tuning changes form, not knowledge of the filings | correct | as S[0]; LIMA |
| l1 | summary, Q[0..2] | Format, tone and stop; SFT stage of InstructGPT; nearest shape | correct | as above |
| l2 | S[0] key 30; slips 26, 29, 28 | role id + characters + END per turn | correct | count: 15 + 15 |
| l2 | S[1] | ids 65, 66, 67 are outside the alphabet; vocabulary 65 to 68 | correct | `gpt_ops_l2.VOCAB` has 65 characters |
| l2 | S[2] key 44; feedback | 36 characters + 8 markers; window of 32 inputs takes 33 ids | correct | count; context 32 inputs plus one target |
| l2 | S[3] key 18,212 | each new id costs $32 + 32 + 1 = 65$ numbers | correct | sim C2 (array sum of resized weights) |
| l2 | S[4] code, how | Template built turn by turn; typed marker raises KeyError in `encode` | correct | ran; mutant that scans text fails test 7 |
| l2 | S[5] | Dropping the assistant marker at use takes the model off its training template | correct | HF chat-template docs ("add_generation_prompt"); recorded outputs |
| l2 | S[5].explain | Real chat models ship their template with the weights | correct | HF `tokenizer_config.json` `chat_template` |
| l2 | S[6] | Text markers are ambiguous because a message can hold the same characters | correct | ChatML design; Perez and Ribeiro 2022 (prompt injection) |
| l2 | S[6].explain | A model trained without END has no way to stop | correct | it stops only on a length cap; said of the model, not the program |
| l2 | S[7] | Typed markers must stay characters; special-token injection is one form of prompt injection; hidden instructions are another that no template stops | correct | Greshake et al. 2023 (indirect injection) |
| l2 | S[8] code | new rows $N(0, 0.02^2)$, head bias zero, old rows kept | correct | ran; GPT-2 init sd 0.02 (Radford et al. 2019 code) |
| l2 | S[8].explain | Resizing moved plain-text loss from 1.6898 to 1.6922 | correct | sim C2 |
| l2 | S[9] | Prompt ends with the assistant id at use; system role is one more marker | correct | ChatML; HF docs |
| l2 | S[10] | Another model's markers typed as text are plain characters here | correct | as S[6] |
| l2 | Q[1] key 258 | $2 \times (64 + 64 + 1)$ | correct | arithmetic |
| l2 | Q[2].options[2].why | Many real tokenisers map a typed marker to the special id by default | correct | HF tokenizers split added special tokens in raw text by default; tiktoken instead raises unless allowed |
| l3 | S[0] | 20 ids, 19 targets, 10 user targets; training on all targets also teaches writing questions | correct | count; MLE on all positions |
| l3 | S[1] key, slips | 8 marked targets (reply and END); marker not marked | correct | assistant-only labels, HF `DataCollatorForCompletionOnlyLM` convention |
| l3 | S[2] key 2.05; slips | $16.4 / 8$; 16.4/19 = 0.8632; 16.4/20 = 0.82 | correct | arithmetic; ran test 4 (2.04988) |
| l3 | S[3] | all-target mean 2.4436, masked 2.0499 | correct | $(30.029 + 16.4)/19 = 2.4436$; ran test 5 |
| l3 | S[4] key, explain | mask entry $k$ refers to `ids[k+1]`; a mask over inputs is one place late and drops the first reply token | correct | derivation: input mask marks positions 12 to 18, targets 13 to 19 |
| l3 | S[5] code | `loss_mask`, `masked_loss` | correct | ran; 4 mutants fail |
| l3 | S[6].explain | "With 8 it is 2.05 whatever the question" | imprecise | the reply's token losses are conditional on the question, so the masked loss changes with the question's content; only the denominator is free of its length. Finding 10 |
| l3 | S[7] code, explain | skip a row with mask sum 0; mean over conversations differs from pooled mean; the training step pools | correct | ran; `post_ops_l1.sft_loss_and_grads` pools over `sel` |
| l3 | S[8].explain, feedback | "only the reply decides the loss"; "the question's length never enters" | imprecise | as S[6]; the second sentence is right, the first is not. Finding 10 |
| l3 | S[9] | 0/1 sample weights are a mask; weighted sum over total weight | correct | weighted least squares with 0/1 weights equals the subset fit |
| l3 | Q[0] 0.75; Q[1]; Q[2] | masked mean; mask `[0,0,0,0,1,1]`; skip the empty row ($0/0$ is nan in NumPy) | correct | arithmetic; ran |
| l4 | S[0] | assistant loss falls 3.38 to 1.14 (train), 3.35 to 1.69 (held out); plain text rises 1.69 to 2.20 at step 1,000 | correct | recorded series; forgetting test 1 gives 0.5108 (ran) |
| l4 | S[1] | rate 0.0003: held-out minimum 1.68 near step 300, 2.34 at the end, train 0.41: over-fitting; higher rate forgets faster | correct | recorded series; GBC 7.8 (early stopping) |
| l4 | S[2] | Adam's first update is $\eta g/(\lvert g\rvert + \epsilon)$; table values 1.0000, 0.9999, 0.5 | correct | Kingma and Ba 2015, algorithm 1: $\hat m_1 = g$, $\hat v_1 = g^2$; sim C3 |
| l4 | S[2].explain | Each weight with a non-zero gradient moves about $\eta$ on the first step | correct | true for $\lvert g\rvert \gg \epsilon$, which the table's third row qualifies |
| l4 | S[3] code | one masked Adam step; 4.0666 to 3.4863 | correct | ran |
| l4 | S[4] | 1,000 steps changed form and stop, not the names | correct | recorded replies |
| l4 | S[5] code | `sft_run`; 60 steps at 0.001 reach about 1.78 held out | correct | ran (threshold 2.1) |
| l4 | S[6].explain | Ouyang et al. trained SFT for 16 epochs past the validation-loss minimum because RM score and human preference kept improving | unverified | paper not reachable for the figure 16. Recalled from Ouyang et al. 2022 section 3.5 ("overfit on validation loss after 1 epoch ... training for more epochs helps both the RM score and human preference ratings") |
| l4 | S[6] key | ship the held-out minimum, not the lowest training loss | correct | GBC 7.8 |
| l4 | S[7] | SFT can fit a reply that contradicts pretraining, at a cost in steps and forgetting; it does not rewrite the fact everywhere | correct | Gekhman et al. 2024; Berglund et al. 2023 (reversal curse) for the "not everywhere" part |
| l4 | S[8] code, explain | forgetting = after minus before, 0.5108 on 5,000 held-out characters; smaller rate, fewer steps, mixing plain text reduce it | correct | ran; rehearsal: Kirkpatrick et al. 2017 section 1, recorded rate series |
| l4 | S[9], S[10] | rate and steps set how far the weights move; forgetting on a general held-out set | correct | as above |
| l4 | Q[0..2] | over-fitting; $2.20 - 1.69 = 0.51$; Adam divides by the running size | correct | as above |
| review-1 | I[0..9] | keys 22, 18,277, 12, 1.00, 0.2010 and the choice keys | correct | counts; $0.2 - 0.001 \times (-0.5)/0.5 = 0.201$ |
| review-1 | I[0].options[2].why | Refusing is a behaviour taught after pretraining | correct | Ouyang et al. 2022; a base model can emit a refusal only as likely text |
| review-1 | I[7] | input-built mask trains from the second reply token to END | correct | derivation as l3 S[4] |
| problems-1 | I[0..2] | keys 28, 13, 0.70, 1.4778, 97, 388, 0.35, 0.70, 0.80, 0.825 | correct | arithmetic |
| homework-1 | I[0] code | `sft_loss`: empty reply still trains its END; no assistant turn gives nan | correct | ran; 5 mutants fail |
| homework-1 | I[1].prose | Llama 2's template folds the system prompt into the first user turn | correct | Touvron et al. 2023 (Llama 2) chat format: `[INST] <<SYS>> ... <</SYS>> user [/INST]` |
| homework-1 | I[1] code | `apply_template_sys` | correct | ran |
| homework-1 | I[2] order | template, split, mask, losses, masked mean | correct | l3 |
| homework-1 | I[3] model, rubric | SFT teaches style; missing facts are guessed; retrieval and declining examples | correct | LIMA; Gekhman et al. 2024; Lewis et al. 2020 (RAG) |
| homework-1 | I[4] key 1.855; slips | mean over non-empty rows; pooled 1.8803 | correct | arithmetic |
| homework-1 | I[5] | a dropped END id is a template mismatch | correct | as l2 S[5] |

## Level 2

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l5 | S[0] key, explain | Raters' scales drift but their comparisons agree more often; InstructGPT labellers ranked answers | correct | Thurstone 1927 (law of comparative judgement); Ouyang et al. 2022 section 3.4 (rankings of K = 4 to 9); an empirical tendency, stated as one |
| l5 | S[1], S[2] | $\sigma(0) = 0.5$; $\sigma(-1) = 0.2689$, $\sigma(1) = 0.7311$, $\sigma(2) = 0.8808$; $\sigma(-d) = 1 - \sigma(d)$; same from $e^{d/2}/(e^{d/2}+e^{-d/2})$ | correct | direct evaluation |
| l5 | S[2].prose | Bradley-Terry: $P(A \succ B) = \sigma(r_A - r_B)$ | correct | Bradley and Terry 1952; Agresti, *Categorical Data Analysis*, 11.6 (logit form) |
| l5 | S[3] order | $\pi_A/(\pi_A+\pi_B)$ with $\pi = e^r$ gives $\sigma(r_A - r_B)$; distractor "cancel the exponentials" is wrong | correct | derivation |
| l5 | S[3].explain | Adding a constant to every score changes nothing | correct | only gaps enter |
| l5 | S[4] | Elo is the same model in base 10, scale 400; 200 points gives expected score 0.7597; $d = \Delta \ln 10/400 = 1.1513$ | correct | Elo 1978, *The Rating of Chessplayers*, 1.4 (logistic form used by FIDE tables approximately; US Chess exactly); $1/(1+10^{-0.5}) = 0.7597$. "Expected score" with draws at one half is the right reading |
| l5 | S[4] slips 0.5, 0.2171 | no change of base; divide by $\ln 10$ | correct | arithmetic |
| l5 | S[5].prose, explain | ML scores $(0, -0.8704, -1.4427, -2.0536)$; $\sigma(0.8704) = 0.7048$; one fit out of a line of equal fits | correct | sim C4 (Newton MLE to $10^{-8}$) |
| l5 | S[6].prose | gradient for score $i$: $\sum_j w_{ij}(1-p_{ij}) - \sum_j w_{ji}(1-p_{ji})$ | correct | derivative of $\sum w_{ij}\ln\sigma(s_i - s_j)$; sim C4 finite difference |
| l5 | S[6] code, explain | `fit_bt`; logistic regression with $\pm 1$ features | correct | ran; Agresti 11.6 |
| l5 | S[7] key 7.39; explain | scores are log-odds; gap 2 is odds $e^2$; a score of 0 is not "no quality" | correct | $0.8808/0.1192 = 7.39$ |
| l5 | S[8] | unbeaten player: ML score diverges (separation); L2 penalty keeps it finite | correct | Ford 1957 (existence needs every partition to have a win each way); Albert and Anderson 1984; sim C4 |
| l5 | S[8].explain | `LogisticRegression` adds an L2 penalty by default ($C = 1$) | correct | scikit-learn 1.6 docs |
| l5 | S[9] | no intercept because swapping the answers must turn $p$ into $1-p$ | correct | derivation: $\sigma(b - d) \ne 1 - \sigma(b + d)$ unless $b = 0$ |
| l5 | S[10] | Bradley-Terry corrects raw win counts for who met whom | correct | Agresti 11.6 |
| l5 | Q[0..2] | 0.7311; odds 3; shift invariance, doubling is not | correct | arithmetic |
| l6 | S[0] | reward model = Bradley-Terry with $r = w \cdot x$; verdict chance $\sigma(w\cdot(x_w - x_l))$ | correct | Ouyang et al. 2022 eq. 1 |
| l6 | S[1] | fitted $(1.41, 0.66, -1.02)$ against true $(1.5, 0.5, -1)$, within 0.16 | correct | sim C5; ran test 3 |
| l6 | S[2] key 0.9526 | gap 3, $\sigma(3)$ | correct | arithmetic |
| l6 | S[3] | an intercept would claim the first-listed answer wins more often | correct | as l5 S[9]; with every label 1 an intercept alone separates the data |
| l6 | S[4] code | gradient of mean $\ln\sigma(w\cdot d)$ is mean $(1-\sigma)d$; ties one half | correct | derivative; ran, 4 mutants fail |
| l6 | S[5] key 0.3775 | worse answer wins $1 - \sigma(0.5)$; noisy labels cap any model's accuracy below 1 | correct | sim C5 |
| l6 | S[5].explain; summary.ideas[2] | "the true weights' 0.74: the labels set the ceiling"; "noisy labels cap accuracy (the true weights score 0.74)" | imprecise | sim C5: over many pairs from this generator the true weights score 0.82; 0.74 is one draw of 100 pairs with SE 0.038. Finding 4 |
| l6 | S[6] | 0.82 on training pairs, 0.73 held out; true weights 0.80 and 0.74; the fit's own optimism is 0.02 | correct | sim C5 |
| l6 | S[6].explain | "far more when a model has many weights" | correct | Hastie, Tibshirani and Friedman 7.4 (optimism grows with effective parameters) |
| l6 | S[7] key 0.5 | identical features give $d = 0$ | correct | $\sigma(0)$ |
| l6 | S[8] | scikit-learn with mirrored rows gives $(1.3832, 0.6454, -0.9966)$; smaller because of $C = 1$; $C = 10^6$ matches to 4 places; ours had converged by step 500 | correct | sim C5 |
| l6 | S[8].options[1].why | mirrored rows double the likelihood | correct | $\ln(1 - \sigma(-w\cdot d)) = \ln\sigma(w\cdot d)$ |
| l6 | S[9] | loss $-\frac1n\sum\ln\sigma(r(x,y_w) - r(x,y_l))$; a ranking of $K$ gives $\binom K2$ pairs | correct | Bradley-Terry likelihood; $\binom42 = 6$ |
| l6 | S[9].explain | Ouyang et al. had labellers rank between 4 and 9 answers per prompt | unverified | paper not reachable for the figures. Recalled from Ouyang et al. 2022 section 3.5 ($K = 4$ to $K = 9$) |
| l6 | S[10].explain | a policy tuned hard against a reward model finds its flaws (reward hacking) | correct | Gao, Schulman and Hilton 2023; Amodei et al. 2016 |
| l6 | Q[0..2] | gap 0; held-out accuracy; noisy labels cap accuracy | correct | as above |
| l7 | S[0] | reference earns 0.6; all on C earns 2, the maximum | correct | $0.3 + 0.4 - 0.1$; linear objective on the simplex |
| l7 | S[1] | RLHF maximises $E_\pi[r] - \beta\,\mathrm{KL}(\pi\|\pi_{ref})$ with a fixed reference; captions for $\beta$ = 0.25 to 4 | correct | Ouyang et al. 2022 section 3.5 (per-token KL to the SFT model); Jaques et al. 2017; sim C6 |
| l7 | S[1].explain | fixed-reference KL limits total drift, not each step | correct | $\beta\,\mathrm{KL}(\pi^*\|\pi_{ref}) \le r_{max} - E_{ref}[r]$ |
| l7 | S[2] key 0.5413; slips | $\pi^* \propto \pi_{ref}e^{r/\beta}$, $Z = 2.7301$ | correct | sim C6 (numerical maximiser agrees) |
| l7 | S[3] order | $J = -\beta\,\mathrm{KL}(\pi\|\pi^*) + \beta\ln Z$; Gibbs inequality | correct | C&T theorem 2.6.3; Donsker-Varadhan |
| l7 | S[4] keys, slips | 1.3678, 0.3635, 1.0043 = $\ln Z$; reverse KL 0.4043 | correct | sim C6 |
| l7 | S[5] code | REINFORCE with penalised reward $r - \beta\ln(\pi/\pi_{ref})$ climbs the objective | correct | $E[\nabla\ln\pi] = 0$ removes the extra term; Sutton and Barto 13.3 to 13.4; ran |
| l7 | S[5].explain | without the baseline it still converges, with noisier steps | correct | sim C6 (gradient-estimate variance ratio) |
| l7 | S[5].prose | InstructGPT used PPO; REINFORCE reaches the same optimum on the toy | correct | Ouyang et al. 2022 section 3.5; ran tests 6, 7 |
| l7 | S[6] | $\beta \to 0$: all on C, KL $\ln 5$; the reward is a fitted estimate, so no leash exploits its errors | correct | $\ln(1/0.2)$; Gao et al. 2023 |
| l7 | S[6].explain | a policy tuned too hard climbs the reward model's score while people judge it worse | correct | Stiennon et al. 2020 section 4.3; Gao et al. 2023 figure 1 |
| l7 | S[7] | flat reward: $\pi^* = \pi_{ref}$, KL 0, objective $\beta\ln Z = 1$ | correct | derivation |
| l7 | S[8] | frontier points; $\beta = 0.5$ at (0.9424, 1.7744); halving buys 0.4065 reward for 0.5788 nats | correct | sim C6 (unrounded 0.40654, 0.57885) |
| l7 | S[9] | optimum and value $\beta\ln Z$; PPO's clip is a separate per-step limit | correct | Schulman et al. 2017 section 3 |
| l7 | S[10], Q[0..2] | benchmark as reference; 0.75; raising $\beta$ lowers KL; value $\beta\ln Z$ | correct | sim C6 (KL decreasing in $\beta$ on a grid) |
| l8 | S[0] | DPO trains the policy on pairs with no separate reward model and no RL loop | correct | Rafailov et al. 2023 section 4 |
| l8 | S[1] | loss $-\ln\sigma(m)$; $\ln 2$ at margin 0; near-linear for negative margins | correct | softplus |
| l8 | S[2] order | $r = \beta\ln(\pi^*/\pi_{ref}) + \beta\ln Z$; $Z$ cancels in the gap; substitute $\pi_\theta$ | correct | Rafailov et al. 2023 eqs. 5 to 7 |
| l8 | S[3], S[4] keys 0.25, 0.5759; slips | margin and loss | correct | arithmetic |
| l8 | S[5] code, table | DPO on 4,000 Bradley-Terry pairs lands within 0.02 of $\pi^*$ at $\beta = 1$ | correct | ran; sim C7 (population optimum equals $\pi^*$ for $\beta$ = 0.5, 1, 2) |
| l8 | S[6] key | DPO keeps the frozen reference in every margin | correct | Rafailov et al. 2023 eq. 7 |
| l8 | S[6].explain; S[9].options[1].why; review-2 I[9] | "Drop them and nothing stops the policy drifting"; "without the reference ratio there is no leash" | imprecise | sim C7: without the reference terms the optimum is $\pi \propto e^{r/\beta}$, a finite policy leashed to the uniform distribution (an entropy bonus); what is lost is the tie to the SFT model. Finding 6 |
| l8 | S[7] | loss $\ln 2$ at the start; slope $-\beta/2$ | correct | $\frac{d}{dm}(-\ln\sigma(m)) = -(1-\sigma(m))$ |
| l8 | S[8] | gap to $\pi^*$ is sampling noise; same optimum under Bradley-Terry labels | correct | sim C7 |
| l8 | S[9] | implicit reward $\beta\ln(\pi_\theta/\pi_{ref})$ up to $\beta\ln Z$; paper's subtitle; log-probabilities are sums over tokens | correct | Rafailov et al. 2023 title and section 4 |
| l8 | S[10], Q[0..2] | DPO-style tilt; margin 1.0; $Z$ cancels | correct | as above |
| review-2 | I[0..8] | keys 0.7311, 0.9091, 0.8176, 0.3627 ($Z = 1.4989$), 0.1027 (reverse 0.1047), 0.5981 | correct | sim C6; arithmetic |
| review-2 | I[6] | RLHF's KL is to a fixed reference, not the previous step | correct | Ouyang et al. 2022 |
| problems-2 | I[0] | 1.5; 0.8176; $\sigma(3) = 0.9526$; KL 0.5023, at most $\ln 2$ against an even reference | correct | sim C6 |
| problems-2 | I[1] | 0.5756; 0.6401; odds 1.78 | correct | arithmetic |
| problems-2 | I[2] | margin 0.30; loss 0.5544; implicit reward ranks by change from the reference | correct | arithmetic; Rafailov et al. 2023 |
| homework-2 | I[0] code | fit, held-out accuracy, $\pi_{ref}e^{r/\beta}$ | correct | ran |
| homework-2 | I[1] code, explain | implicit rewards recover $(0,1,2,-1)$ at $\beta = 0.5$ | correct | ran; sim C7 ($\beta h = r$ for any $\beta$) |
| homework-2 | I[2] order | objective, optimum, invert, cancel, fit | correct | as l8 S[2] |
| homework-2 | I[3] model, rubric | over-optimisation of a fitted proxy; $\beta$; held-out human comparisons | correct | Gao et al. 2023; Stiennon et al. 2020 |
| homework-2 | I[4], I[5] | 1.0149; loss $\ln 2$ on identical features | correct | sim C6 |

## Level 3

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l9 | S[0].prose | Bai et al. (2022): harmlessness trained from a written constitution with almost no human harm labels; stage one is answer, critique, revise, then fine-tune on the revisions | correct | Bai et al. 2022, abstract and section 3 (SL-CAI) |
| l9 | S[0].options[2].why | the preference (reward) model comes in stage two, from comparisons | correct | Bai et al. 2022 section 4 (RL-CAI) |
| l9 | S[1] key rows 2, 4, 5 | a digit with no "Source:" breaks the rule | correct | applied the stated check to each row |
| l9 | S[2] key | "Rates may rise by 12 basis points." breaks source only | correct | applied checks |
| l9 | S[3] key 3 | one fix per broken principle | correct | ran test 4 |
| l9 | S[4] key 0.1671; explain | independence would give $0.595 \times 0.48 \times 0.585$; 0.15 is within sampling noise on 200 | correct | product; binomial SE $\sqrt{0.167 \times 0.833/200} = 0.026$ |
| l9 | S[4].explain | all answers passing after revision shows the checks can be met, not that the answers are good | correct | l9 S[7] counter-example |
| l9 | S[5] code, explain | `check`, `revise`, `pass_rate`; fixes can disturb one another (test 9) | correct | ran; 9 mutants fail |
| l9 | S[6] | source and short undo each other; the loop stops only at the cap; final text breaks source | correct | sim C8 (replayed the loop: 10 fixes, last one a cut) |
| l9 | S[6].explain | list order says which fix runs first; a priority also forbids breaking a principle above | correct | definition; consistent with the code |
| l9 | S[7] | passing every check is necessary, not sufficient | correct | counter-example on screen |
| l9 | S[8] | in Bai et al. the model writes critiques and revisions, a principle drawn at random each round; people wrote the constitution and a few examples | correct | Bai et al. 2022 section 3.1 (random principle per revision, few-shot examples) |
| l9 | S[9], Q[0..2] | testable rules, revise, human read; all three broken; re-check after each fix | correct | as above |
| l10 | S[0].prose | stage two of CAI replaces human harmlessness labels with model comparisons; helpfulness labels still came from people | correct | Bai et al. 2022 section 4.1 |
| l10 | S[0] key 0.7285; slips | $\epsilon + (1-2\epsilon)\sigma(d)$ | correct | law of total probability; sim C9 |
| l10 | S[1] | curve flattens towards 0.5 as $\epsilon \to 0.5$; noise does not change which answer looks better, only by how much | correct | $1 - 2\epsilon > 0$ keeps the sign of $p - 0.5$ |
| l10 | S[2] key 0.9869 | Bradley-Terry fitted to noisy verdicts returns the log-odds of the observed rate | correct | MLE of a single-pair logit is the sample log-odds; sim C9 |
| l10 | S[2].explain | noise attenuates the fitted gap; a reward model trained on such labels learns gaps that are too small | correct | symmetric label noise in logistic regression, Carroll et al., *Measurement Error in Nonlinear Models*, ch. 15; sim C9 |
| l10 | S[3] keys 0.7311, 0.6848, 0.7761 | milder judge; "a tenth of flips costs about a fifth of the gap" | correct | arithmetic (22%) |
| l10 | S[4] | noisy fit estimates 0.9869, clean fit 2; more verdicts do not fix it | correct | sim C9 (200,000 verdicts) |
| l10 | S[5] key 2.00; slips | inversion $q = (p - \epsilon)/(1 - 2\epsilon)$ | correct | algebra |
| l10 | S[6] key 0.0300 | SE of a share $\sqrt{\hat\epsilon(1-\hat\epsilon)/n}$; 0.235 is 1.2 SE from 0.2 | correct | C&B 10.1 (Wald SE); $0.035/0.030$ |
| l10 | S[7] code | three functions | correct | ran |
| l10 | S[8] | a drop from 2.0 to 0.99 is what $\epsilon = 0.2$ alone produces | correct | l10 S[2] |
| l10 | S[9] | at $\epsilon = 0.5$ the fitted gap is 0 and nothing can be recovered | correct | $1 - 2\epsilon = 0$ |
| l10 | S[10] | the correction assumes one flip rate for every pair, independent of which answer is better | correct | derivation uses a constant $\epsilon$ |
| l10 | S[10].explain | against one person's gold label, judge and gold disagree more than $\epsilon$ on pairs people split on | correct | sim C9: disagreement $= \epsilon + (1-2\epsilon)2p(1-p)$ |
| l10 | S[11] | measurement error in a regressor attenuates the slope; corrected by knowing the noise level | correct | Wooldridge, *Introductory Econometrics*, 9.4 (classical errors in variables) |
| l10 | Q[0..2] | 0.82; shrinks; 0.0179 | correct | arithmetic |
| l11 | S[0], S[2] keys 0.784, 0.8369, 0.9012 | majority of independent judges, binomial sum | correct | sim C10 (exact enumeration) |
| l11 | S[0].explain; S[9] | independent judges each above 0.5: majority accuracy rises towards 1 with $k$ | correct | Condorcet jury theorem; weak law |
| l11 | S[1], S[7] | shared verdict on half the items: 9 judges about 0.80; on 0.9 of items 0.72 | correct | $0.5 \times 0.7 + 0.5 \times 0.9012 = 0.8006$; $0.9 \times 0.7 + 0.1 \times 0.9012 = 0.7201$; sim C10 |
| l11 | S[3] key 0.784; Q[2] | with a fair coin on ties, $2m$ independent judges equal $2m - 1$ | correct | sim C10 (exact for $m$ = 1 to 6, several $p$); standard identity |
| l11 | S[4] key 0.6775 | position bias as the share of first picks on equal pairs | correct | definition |
| l11 | S[4].explain | language-model judges are known to have position biases | correct | Wang et al. 2023 ("Large language models are not fair evaluators"); Zheng et al. 2023 (MT-Bench) |
| l11 | S[5] key 0.5; explain | averaging both orders cancels a slot bias that adds the same amount in both orders; it doubles the cost | correct | $(p + b + 1 - (1 - p + b))/2 = p$; sim C10 also shows a logit-additive bias does not cancel exactly, so the stated condition is needed |
| l11 | S[6] code | three functions | correct | ran; 6 mutants fail |
| l11 | S[8] | self-preference 0.62 follows the answer and survives the swap | correct | swap leaves an answer-bound term; Panickssery et al. 2024 |
| l11 | S[9].explain | the binomial sum is the best case | imprecise | true for positively correlated errors, the case taught; negatively correlated judges can beat it. Minor, not raised as a finding |
| l11 | S[10], Q[0], Q[1] | shared information correlates votes; 0.896; both orders | correct | as above |
| l12 | S[0] | refuse-everything is right on 50 of 200, a quarter | correct | count |
| l12 | S[1], S[2] | raising $t$ lowers over-refusal and raises harmful compliance; 28/150 = 0.1867, 10/50 = 0.20 | correct | monotone counts; arithmetic |
| l12 | S[3] key 0.0566; slips | SE on the 50 unsafe prompts; over-refusal SE 0.0318 | correct | $\sqrt{0.2 \times 0.8/50}$ |
| l12 | S[4] | costs 65, 78, 79, 151; best over all thresholds 0.513 at ratio 5, 1.47 at ratio 1 | correct | arithmetic; ran tests 5, 6 |
| l12 | S[5] code | two rates and the cost-minimising threshold, with infinity as a candidate | correct | ran; 6 mutants fail |
| l12 | S[6] | a threshold of 0.056 gives harmful compliance 0.02 and over-refusal 0.53 | correct | sim C11 on the shipped scores |
| l12 | S[6].explain | Bai et al. reported both scores and found the constitutional model less evasive than a human-feedback baseline | correct | Bai et al. 2022 section 4.4 and figure 2 (Elo for both; "less evasive") |
| l12 | S[8] | raising the cost ratio never moves the best threshold up (smallest minimiser) | correct | monotone comparative statics (Topkis); sim C11 on 2,000 random data sets |
| l12 | S[8].options[2].why | best threshold 0.513 at both $c = 5$ and $c = 10$ | correct | sim C11 |
| l12 | S[9] | false-alarm rate and miss rate, each with an error bar; accuracy hides rare misses | correct | Fawcett 2006 (ROC analysis) |
| l12 | Q[0..2] | 0.04; 0.03; ask for over-refusal | correct | arithmetic |
| review-3 | I[0..9] | keys 0.65, 0.9869, 0.8473, 0.6826, 0.55, 0.10 and the choice keys | correct | arithmetic; sim C10 |
| problems-3 | I[0] | 0.20; 0.6905; 0.8027 (0.8025 rounded); 1.50 | correct | arithmetic |
| problems-3 | I[1] | 0.8965; panel as one judge with flip rate 0.1035 gives 0.8020 and 1.3986 | correct | arithmetic; one judge at 0.25 would give 0.80 |
| problems-3 | I[2] | 0.12; 0.15; 48 | correct | arithmetic |
| homework-3 | I[0] code | debias, vote (tie to B), flip rate on gold, corrected gap | correct | ran; 6 mutants fail |
| homework-3 | I[1] code | frontier and least over-refusal under a harm bar | correct | ran; Neyman-Pearson style constraint |
| homework-3 | I[2] order | CAI: constitution, critique and revise, fine-tune, AI comparisons, preference model with human helpfulness labels and RL | correct | Bai et al. 2022 figure 1 |
| homework-3 | I[2].lines[6].why | the RL stage keeps a KL penalty to a reference | unverified | paper not reachable. Bai et al. 2022 say the RL pipeline follows their earlier helpful-and-harmless RLHF paper, which I recall as PPO with a small KL term to the initial policy; I could not confirm the term from the paper here |
| homework-3 | I[3] model, rubric | noise attenuates, bias pushes one way, copies share errors, gold set, both orders | correct | l10, l11 |
| homework-3 | I[4], I[5] | 1.2993 (0.8473 uncorrected); self-preference needs another judge or gold labels | correct | arithmetic |

## Level 4

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l13 | S[0] key 0.0179; slips | a score is a mean of $n$ independent 0/1 outcomes; sd $\sqrt{0.16/500}$ | correct | C&B 5.2 (variance of a sample mean); sim C12 |
| l13 | S[1] | the spread falls like $1/\sqrt n$; four times the questions halve the bar | correct | as above |
| l13 | S[2] key 0.0158; explain | standard error $\sqrt{p(1-p)/n}$; $p(1-p)$ is largest at 0.5 | correct | C&B 10.1; calculus |
| l13 | S[3] key 0.0351 | 95% interval is the score $\pm 1.96$ SE | correct | Wald interval, C&B 10.4.1 |
| l13 | S[3].explain | such intervals cover the true accuracy about 95 times in 100; a second draw lands inside the first band about 83 times in 100 | correct | sim C12 (0.95 and 0.834); $P(\lvert Z\rvert < 1.96/\sqrt2)$ |
| l13 | S[4] key 1.92; explain | design effect $1 + (m-1)\rho$ on the variance; 500 clustered questions are worth about 135 | correct | Kish 1965, *Survey Sampling*, 5.4; sim C12 (ratio 3.7) |
| l13 | S[5] key 6,280; slips 3,140, 4,947 | $n = 2p(1-p)(z_{0.975} + z_{0.8})^2/\delta^2$ for two independent scores, two-sided 5%, power 0.8 | correct | Fleiss, *Statistical Methods for Rates and Proportions*, 4.2 (pooled-variance approximation, stated "near 0.8"); sim C12 (power 0.81) |
| l13 | S[5].explain | a two-point gap on 500 questions is usually noise | correct | sim C12: a true two-point gain is detected under 1 time in 5 on 500 each |
| l13 | S[6].prose, code | clustered SE $\frac1n\sqrt{\sum_g(\sum_{i\in g}(y_i - \hat p))^2}$ | correct | Liang and Zeger 1986 (CR0 sandwich for a mean); Miller 2024 section 2.2; sim C12 (tracks the true sd within 5% at 50 passages) |
| l13 | S[6].feedback test-1; mutant 0 | plain SE divides $\hat p(1-\hat p)$ by $n$, not $n-1$ | correct | the plug-in (Wald) convention, stated in the starter; l14 states the $n-1$ convention for $s_d$ where it uses it |
| l13 | S[6].explain | seeded passages: clustered error 1.91 times the naive one; one question a cluster gives the naive formula back | correct | sim C12; ran test 5 |
| l13 | S[7] | one score's SE 0.0164, the gap's about 0.023; a gap of 0.005 is noise | correct | sim C12 |
| l13 | S[7].prose | a score of 0.841 on 500 questions | imprecise | $0.841 \times 500 = 420.5$: no whole number of right answers gives it. Finding 8 |
| l13 | S[8] key 1.0018; explain | the Wald interval passes 1 near 100% and has width 0 at 200 of 200; Wilson gives 0.9568 to 0.9949 | correct | Wilson 1927; Brown, Cai and DasGupta 2001; sim C12 |
| l13 | S[9] | precision comes from independent units: new passages halve the error, more questions on old passages do not | correct | sim C12 (0.50 against 0.89) |
| l13 | S[10] key 1.90; explain | $z = 0.06/0.0316$; two-sided tail about 1 in 17 (normal), 1 in 15 (exact binomial); days cluster in regimes | correct | sim C12 |
| l13 | Q[0..3] | 0.015; 1.34; gap smaller than its SE 0.024; 1,570 | correct | arithmetic |
| l14 | S[0] | the whole gap comes from the 100 discordant questions | correct | $\bar d = (n_{10} - n_{01})/n$ |
| l14 | S[1] | paired interval 0.0004 to 0.0396, independent $-0.0144$ to 0.0544; shared question noise cancels in the difference | correct | sim C13; correlation of the two sheets 0.68 |
| l14 | S[2] key 0.00998; slips | $s_d^2 = (\sum d^2 - n\bar d^2)/(n-1)$, SE $s_d/\sqrt n$ | correct | paired $t$, C&B 8.3 example; sim C13 |
| l14 | S[3] key 1.14 | independent SE $\sqrt{p_a(1-p_a)/n + p_b(1-p_b)/n}$; it counts noise both models share | correct | $\mathrm{Var}(a - b) = \mathrm{Var}(a) + \mathrm{Var}(b) - 2\mathrm{Cov}$; sim C13 (size 0.03 under the null) |
| l14 | S[4] key 4.0; explain | McNemar $(n_{10}-n_{01})^2/(n_{10}+n_{01})$, $p = 0.0455$; exact binomial 0.0569; it is $z^2$ for 60 heads in 100 | correct | McNemar 1947; Agresti 11.1 (uncorrected form, as stated on screen); sim C13 |
| l14 | S[5] code | `paired_diff`, `mcnemar`, `unpaired_se`; chi-square tail by `erfc` | correct | ran; $P(\chi^2_1 > x) = \operatorname{erfc}(\sqrt{x/2})$ |
| l14 | S[6] key 0.50; explain | paired SE half the independent one, worth four times the questions | correct | sim C13 on the seeded pair |
| l14 | S[7] | overlapping intervals are not a test of the gap; a weak test even for independent samples | correct | Schenker and Gentleman 2001; sim C13 (overlap rule rejects under 1%) |
| l14 | S[8] key 0.0021 | run-to-run sd 0.0047; averaging $k$ runs divides it by $\sqrt k$ | correct | sim C13 |
| l14 | S[9] | identical answer sheets: every difference 0, no test | correct | definition |
| l14 | S[10] | paired $z$ and McNemar draw their evidence from the discordant questions | correct | sim C13 (the two reject together) |
| l14 | S[11] key 2.25; slips | paired $z$ on 60 pairs; 0.82 if treated as independent | correct | arithmetic |
| l14 | Q[0..2] | 5.0 above 3.84; 2.50; shared difficulty cancels | correct | $\chi^2_{1,0.95} = 3.841$ |
| l15 | S[0] | a 0.24 gap between a published and a fresh set of 500 is contamination, not noise | correct | SEs 0.0097 and 0.0203; Recht et al. 2019 for the fresh-set design |
| l15 | S[1], S[2], S[3] keys 0.625, 0.70, 0.40 | share of the item's $n$-grams found; longer windows show a near-copy less | correct | sim C14 |
| l15 | S[4] key 0.33 | an unseen question still matches 2 of 6 three-grams; clean from $n = 4$ | correct | sim C14 |
| l15 | S[5] code, explain | normalise, cut, set lookup; real checks use a hashed index over the training text | correct | ran; Brown et al. 2020 appendix C (13-gram overlap with a Bloom filter) |
| l15 | S[6] key 0.70 | clean score from counts: $(150 - 38)/160$ | correct | arithmetic |
| l15 | S[7] | exact match misses reformatted copies; normalised 5-grams give 1.00 and 0.89 | correct | sim C14 |
| l15 | S[8] key 0.6050 | a random 1% sample misses all 50 copies with chance $0.99^{50}$ | correct | independent inclusion; sim C14 |
| l15 | S[9] | a completed canary is direct evidence the files were trained on; a stripped canary fails silently | correct | Srivastava et al. 2022 (BIG-bench canary string) |
| l15 | S[10] | $n$ trades false alarms against misses; 5 to 8 for 12-word questions | correct | follows from S[1] to S[4] |
| l15 | S[11] | the honest estimate comes from the years not looked at; 8.75 mixes fit with test | correct | $(6 \times 11 + 2 \times 2)/8$; Bailey et al. 2014 |
| l15 | Q[0..2] | 10; 0.571; common pairs match by coincidence | correct | arithmetic |
| l16 | S[0], S[1] | three intervals clear 0; Bonferroni's line for 10 tests is 2.81 and keeps two | correct | sim C15 |
| l16 | S[2] key 0.6415 | $1 - 0.95^{20}$; one false alarm on average; adding $20 \times 0.05$ is only a bound | correct | sim C15 |
| l16 | S[3] key 0.0025 | Bonferroni $\alpha/m$; union bound holds under any dependence; $\lvert z\rvert > 3.02$ | correct | Boole's inequality; sim C15 |
| l16 | S[4] key 3 | Benjamini-Hochberg: largest $k$ with $p_{(k)} \le kq/m$; controls the expected share of false alarms under independence or positive dependence | correct | Benjamini and Hochberg 1995; Benjamini and Yekutieli 2001 theorem 1.2; sim C15 |
| l16 | S[5] code | four functions | correct | ran; 8 mutants fail |
| l16 | S[6] key 0.55 | the slot added 0.15; swapping does not remove self-preference | correct | arithmetic; l11 |
| l16 | S[7] key 0.0387; explain | best of $N$ equal scores averages at most $\mathrm{SE}\sqrt{2\ln N}$ above the true score; about 1.9 SE for 20 independent; lower still with shared questions | correct | maximal inequality, Boucheron, Lugosi and Massart, *Concentration Inequalities*, theorem 2.5; sim C15 |
| l16 | S[8] key | reporting only the wins hides the family | correct | Simmons, Nelson and Simonsohn 2011 |
| l16 | S[8].feedback.byKey.fine | "three of 20 can easily be chance" | imprecise | sim C15: three or more significant wins among 20 independent null benchmarks has chance 0.013 (0.075 counting changes either way). Finding 5 |
| l16 | S[9] key 0.01 | five copies at 0.01 each are one test: Bonferroni is safe but conservative | correct | sim C15 |
| l16 | S[10] | every choice made on the test data is a test | correct | as S[7] |
| l16 | S[11] key 1.63 | bound $\sqrt{2\ln N}/\sqrt T$ on the best noise Sharpe ratio | correct | Bailey et al. 2014 eq. 1 (upper bound form); SE of an annual Sharpe ratio near $1/\sqrt T$ at zero skill (Lo 2002) |
| l16 | S[11].prose, explain | the best of 200 averages about 1.37 and beats 1.63 one time in nine | imprecise | true for independent strategies only (sim C15: 1.37, 1 in 9); with pairwise correlation 0.5 the average is 0.97. The independence is not stated here, though S[7] states it. Finding 7 |
| l16 | Q[0..2] | 0.4013; 0.002; self-preference survives the swap | correct | arithmetic; l11 |
| review-4 | I[0..9] | keys 0.0169, 450, 5.71, 1.416, 0.556, 0.3585, 3, 0.0336, 0.52 and the choice key | correct | arithmetic; sim C15 for I[7] |
| review-4 | I[4].options[1].why | the best of five runs is biased upwards | correct | $E[\max] > E$ |
| problems-4 | I[0] | 0.0098; 0.03; paired $z$ 3.89 against 2.13 independent; Bonferroni bar 2.94 for 15 | correct | sim C15 for the bar; arithmetic |
| problems-4 | I[1] | 0.7778; 0.7588; 0.0189; lead with the clean score | correct | arithmetic |
| problems-4 | I[2] | 0.59; SE bound 0.0246 (a score in {0, 0.5, 1} has variance at most $p(1-p)$); 0.0688; 0.86 SE left, 1.41 after the average best of 50 | correct | Bhatia-Davis inequality; sim C15 (2.25) |
| homework-4 | I[0] code, explain | clustered SEs, paired gap, McNemar, clean subset; the paired error treats differences as independent, cluster them where models differ by passage | correct | ran; 8 mutants fail; Miller 2024 section 3 |
| homework-4 | I[1] code | two-sided $p = \operatorname{erfc}(\lvert z\rvert/\sqrt2)$; BH keeps A, B, C, E, G at 0.1 and A, C, E, G at 0.05 | correct | ran; recomputed by hand |
| homework-4 | I[2] order | differences, mean, $s_d$ with $n-1$, $\sqrt n$, $z$ | correct | l14 |
| homework-4 | I[3] model, rubric | error bars, pairing, multiple testing (0.64), runs, judge bias, contamination | correct | L4 lessons |
| homework-4 | I[4] key 0.0175; slips | $\sqrt{0.21/1200 \times 1.75}$ | correct | arithmetic |
| homework-4 | I[5] | no shared 13-word run rules out near-verbatim copies only | correct | Brown et al. 2020 appendix C; l15 S[3] |

## Code-behaviour statements in `how` lines (all levels)

Checked by script: the count in "Submit runs N hidden tests" against `len(tests)` for all 28 code widgets, and each stated tolerance against the tests' `tol` (default `isclose` relative $10^{-9}$, AUTHORING section 3).

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l4 | S[5].widget.how | "Submit runs 4 hidden tests" | wrong | the widget has 5 tests, and the same line goes on to describe "Test 5". Finding 2 |
| l8 | S[5].widget.how | "Submit runs 6 hidden tests" | wrong | the widget has 7 tests, and the same line goes on to describe "Test 7". Finding 3 |
| other 26 code widgets | widget.how | test counts and tolerances as stated | correct | script count; `grade-all.mjs --file <path> --code` exits 0 on all 28 files (solution passes, starter fails, each mutant fails) |
