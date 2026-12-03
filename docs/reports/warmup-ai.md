# AI figures warm-up content: `app/content/warmup-ai.json` (PLAN 8 A12, engine 1438)

Eight entries, all eight engine kinds, `seconds: 120`, `demoSeconds: 10`. The first entry is tied to `info/l1-surprise-in-bits`, the earliest host (backprop L4 and gpt L1 both require info; sequence L2 and rl L2 sit later in the strand), so the locked line names it. Every template was written after reading its host lesson's screens; the quoted screen is below (screen numbers count from 1).

## Kinds

| id | kind | host lesson | weight | ranges | largest answer | problems |
|---|---|---|---|---|---|---|
| log2 | log2 | info/l1-surprise-in-bits | 1 | k 3 to 20 | 20 | 18 |
| surprise | surprisal | info/l1-surprise-in-bits | 1 | k 1 to 12 | 12 | 12 |
| pow2 | pow2 | info/l1-surprise-in-bits | 1 | k 3 to 20 | 1,048,576 | 18 |
| softmax | softmax2 | backprop/l15-softmax-cross-entropy | 1.5 | 20 pairs, a + b in {2, 4, 5, 10, 20, 25} | 90 | 20 |
| scale | scale | sequence/l8-scaled-dot-product | 2 | d in {4, 9, ..., 100}, s 2 to 12 | 12 | 99 |
| backup | bellman | rl/l7-value-iteration | 2 | r 0 to 9, gamma {0.5, 0.8, 0.9, 0.95}, v 10 to 100 | 104 | 800 |
| linear | dense | gpt/l13-counting-parameters | 2 | nin 4 to 32, nout 2 to 16, bias on | 528 | 435 |
| weights-gb | bytes | gpt/l19-what-fits | 1.5 | n {3, 7, 8, 13, 20, 34, 70}, bf16 2, float32 4, 8-bit 1 | 280 | 21 |

Weights favour variety: the three kinds with 99 to 670 problems take 2 each (half the round between them); softmax and bytes (about 20 each) 1.5; the three info kinds (12 to 18 each, and one lesson) 1 each. Weight total 12.

**log2.** Screen 3: "Eight equal chances needed $\log_2 8 = 3$ questions." Template `\log_2 {N}`. k to 20, as the brief allows; `\log_2 1048576` fits at 375 px (259 of 335 px).

**surprise.** Screen 9: "An outcome has chance $\tfrac1{32}$. What is its surprise?", answered "$2^5 = 32$, so $-\log_2 \tfrac1{32} = 5$ bits." Template `-\log_2 \tfrac{1}{ {N} }`. k 1 to 12 keeps the fraction's denominator to four digits, so it reads in two seconds; 1 is the lesson's fair coin.

**pow2.** Screen 1 explanation: "That is three questions, and $2^3 = 8$"; screen 9: "Five yes or no questions pick one of 32 equal chances." Template `2^{ {k} }`, k 3 to 20.

**softmax.** Screen 1: "To turn scores into chances, exponentiate each and divide by the total: $p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$", logits $\mathbf{z} = (2, 1, 0.1)$, then "What is $p_0$?". The lesson never writes a logit as $\ln a$, so the prompt gives the exponentials, `e^{\mathbf z} = ({a}, {b})` over `p_0 \text{ in } \%`: only the lesson's divide-by-the-total step is left. Pairs sum to 2, 4, 5, 10, 20 or 25, so every share is whole and mental (12 of 25 is 48).

**scale.** Screen 6: "At $d = 64$ a raw score of 16 is two standard deviations high. What does that score become after scaling?", answered "$16/\sqrt{64} = 2$". Template `{score}/\sqrt{ {d} }`, the lesson's slash form. d covers the lesson's 4, 16, 64 and 100 and the squares between; scores stay at most 120.

**backup.** Screen 3: "$V(s) \leftarrow \max_a \sum_{s'} p(s' \mid s, a)\,[\,r + \gamma V(s')\,]$"; screen 1 scores a move "by reward plus $0.9 \times$ the value of the cell it lands in". Template: `r + \gamma V(s')` over `{r} + {gamma} \times {v}` (one deterministic move). Gammas are the rl course's: 0.9 (screen 1 here), 0.8 (l6), 0.5 (l5 to l7), 0.95 (rl l6, "It discounts by $\\gamma = 0.95$."; also l8 and l11). 0.95 and v up to 100 are back since engine 1439 widened the ready screen's example cell (session AQ had dropped them for `9 + 0.95 × 100`). 0.95 draws only v that are multiples of 20 (20, 40, 60, 80, 100); the script counts 800 problems and the largest answer is 104 (r 9, gamma 0.95, v 100). Answers 0 to 104.

**linear.** The course counts biases. Screen 4: "every linear layer and layer norm has its biases"; screen 6: "an untied head adds $dV + V$"; shapes are input by output, screen 1: "`fc` ($d \times 4d$)". Template `{nin} \times {nout}` over `\text{+ biases}`, answer nin·nout + nout. Ranges keep it two digits by two digits at most, (nin + 1)·nout up to 33 × 16.

**weights-gb.** Screen 1: "A model with 7 billion parameters is stored in bf16, 2 bytes per parameter. A GB here is $10^9$ bytes. How many GB do the weights take?" Template `\text{GB for } {n}\text{B}` over `\text{in {dtype}}`. The dtype names are the lesson's: bf16, float32 (screen 8: "Even all in float32 the weights are 28 GB") and 8-bit (its table: "8-bit, 1, 70"). Sizes are those the gpt course quotes (3B, 7B, 8B, 13B, 20B, 34B, 70B).

Nothing was dropped: all six candidate hosts fit, and pow2 joins log2 and surprise on info l1.

## Checks

- `node tools/validate.mjs`: 0 errors; manifest lists `warmup-ai.json` (committed).
- Voice scan (`docs/reviews/voice-scan.py 35`, the file in its own `VOICE_BASE` folder): 0 over 35 words, 0 explanations over three sentences; no exclamation marks or em-dashes.
- `node tools/test-figures.mjs`: 79 of 79.
- `docs/reports/warmup-ai-numbers.py` (venv, through `run-number-scripts.mjs --only warmup-ai`): passes, 1,600 draws, 0 failures. It recomputes every answer from the fields in fractions (bytes from its own dtype table, the bias flag from the file), refills both templates, checks every numeral in `plain` is a field, checks mental ranges, the notation tokens in each host lesson file, and counts each entry's problems by enumeration (the table's last column). A mutant without the bias fails it.
- `playthrough.mjs --routes-only --local-cdn <pkgs>`: all passed, desktop and `--mobile` (its figures check uses the fixture). `test-screen-states.mjs --only warmup`: 0 failed.
- Render (`<scratchpad>/aq-figures-content/render.mjs`, real app, the file as served): the widest draw of every entry in the round at 375 and 1280 px and in the ready screen's example cell; no KaTeX error, no raw brace, nothing wider than its column, no sideways scroll. Screenshots looked at.

## Engine limitations (not added to the inbox: this task allowed no other file edits)

- The warm-up problem is 40 px on a phone with no question line, so a prompt must carry its question in about 14 characters a line; two-line prompts use `gathered`.
- The ready screen's example cell is 104 px and `nowrap`: an AI prompt wider than about 116 px at 17 px overlaps the words beside it.
- Field values printed without digit grouping in session AQ (`1048576`); engine 1440 now groups them in `tex`.

## Session AR

Restored gamma 0.95 and v to 100 on `backup` (engine 1439 to 1441). Engine 1440 groups whole numbers of five or more digits in `tex` (`1{,}048{,}576`), so the log2 and pow2 figures above, such as `\log_2 1048576`, print grouped in `tex` and bare in `plain`. The number script now groups in its own tex fill (written without figures.js); a deliberately broken grouping made it fail with 74 failures, then it was restored to 0.
