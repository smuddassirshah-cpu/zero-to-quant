# post-train (Base model to assistant) L1 and L2: second-reader findings

Scope: the level 1 and 2 files in `app/content/courses/post-train/` at db246a91 (lessons l1 to l8, `review-1`, `-2`, `homework-1`, `-2`, `problems-1`, `-2`), the modules `app/content/data/ai/post_ops_l1.py` and `post_ops_l2.py`, and the data `post-train-chat.json`, `post-train-pairs.json`, `post-train-w-sft-embed.json`, `post-train-w-sft-block0.json`. Level 3 files in the same folder were not read.
Method: gradient-checked every op with a backward by central differences in float64 (the pooled masked SFT loss through `sft_loss_and_grads` on 5 training conversations, 3 random entries of each of the 18 arrays plus the three new `wte` rows, h = 1e-5; the Bradley-Terry log-likelihood behind `fit_bt`; the reward-model log-likelihood behind `fit_reward`; the DPO loss and the `dpo_toy` update through the log-softmax; the REINFORCE-with-KL expected update of `rlhf_toy` against the gradient of $E_\pi[r] - \beta\,\mathrm{KL}(\pi\|\pi_{\text{ref}})$); checked the DPO loss and its partials against Rafailov et al. 2023 (eq. 7), the reward-model loss against Ouyang et al. 2022 (section 3.5), and that the KL penalty is to a fixed reference; compared the frozen modules with their SHA-256 prefixes and the level commits (8a6b5d6c, 8a5a3ff0) with git; ran both number scripts through the CI runner (2 of 2 passed, 61 s) and directly with default threads and `ZQ_NUMBERS_STRICT=1` (310 of 310 and 198 of 198 checks, strict coverage, 12 and 11 marked literals); `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>` on all 14 files, one at a time (0 failures, 16 Python widgets); 35 wrong solutions of my own injected as extra mutants into a scratch copy of the content and graded with `grade-all.mjs --root <copy>` (appendix); `same-course-reuse.mjs --all` (no post-train error lines); `voice-scan.py 35` with `VOICE_BASE` on the course folder; every stated number recomputed (closed forms by hand and in Python, seeded figures with the modules); claims read against the papers.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak test, loose claim or teaching issue; note = style or minor.

Counts: 3 errors, 6 warnings, 10 notes. Modules: no error.

Worst finding: l3 screens[4], the screen that teaches the shift by one, says "Input ASST at position 10 predicts J" and "entry 10 is 1"; ASST is id 11 (USER, 9 characters, END come first), the canvas pointer at 10 sits on END, and the hidden test's mask has its first 1 at entry 11. Second: every `dpo_toy` test in l8 uses $\beta = 1$, so three ways of putting $\beta$ in the wrong place pass all six tests.

Wrong solutions: 35 tried, 5 survive (2 in l4 `sft_run`, 3 in l8 `dpo_toy`).

## Modules (`post_ops_l1.py`, `post_ops_l2.py`)

Gradient checks, all in float64:

| Op | Check | Worst error |
|---|---|---|
| `post_ops_l1.sft_loss_and_grads` (pooled masked loss, autograd) | 57 entries by central differences of a NumPy masked mean over the same conversations | relative 1.7e-6 (h = 1e-5); the loss equals `assistant_loss` and a plain NumPy pooled mean to 4e-16 |
| `loss_mask` | target-by-target on a 2-turn and a 4-turn conversation | exact: role ids and the user's END are 0, the reply and its END are 1, the next USER is 0 |
| `fit_bt` gradient `G.sum(1) - G.sum(0)` | central differences of $\sum w_{ij} \ln\sigma(s_i - s_j)$ on a random 4 by 4 table | absolute 2.1e-9; at the returned scores the numerical gradient is below 1e-9 |
| `fit_reward` gradient | central differences of mean $\ln\sigma(\mathbf{w}\cdot\mathbf{d})$ on 200 seeded pairs | absolute 2.3e-10; converged gradient 6e-11 |
| `dpo_loss` | Rafailov et al. 2023: $-\ln\sigma(\beta[(\ln\pi_\theta(y_w) - \ln\pi_{\text{ref}}(y_w)) - (\ln\pi_\theta(y_l) - \ln\pi_{\text{ref}}(y_l))])$; partials in $\ln\pi_\theta(y_w)$, $\ln\pi_\theta(y_l)$ are $\mp\beta\,\sigma(-m)$ (their eq. 7) | central differences match to 1e-10; 0.5759394 and $\ln 2$ |
| `dpo_toy` update | central differences of the mean DPO loss in the softmax logits $\theta$ (through the log-softmax) at a random $\theta$, 300 seeded pairs, $\beta = 0.5$ | absolute 5.7e-11. The module steps along $\partial\mathcal{L}/\partial h$ directly; that is exact because each pair's gradient sums to 0 over answers, so the softmax Jacobian's $-p_j\sum_i g_i$ term vanishes |
| `rlhf_toy` | expected update $\sum_a \pi(a)\,[r(a) - \beta\ln(\pi(a)/\pi_{\text{ref}}(a))]\,(e_a - \pi)$ against the gradient of $E_\pi[r] - \beta\,\mathrm{KL}(\pi\|\pi_{\text{ref}})$ | absolute 6.8e-11 |

- The KL penalty is to a fixed reference in all three places that use one: `rlhf_toy` keeps `ref` from its argument for every step, `optimal_policy` and `dpo_toy` use `pi_ref` only. A per-step trust region (W20 in the appendix) fails l7 test 5.
- The reward-model loss matches Ouyang et al. 2022 eq. 1 up to their $1/\binom{K}{2}$ per-prompt weighting (the toy has one pair per row).
- The batch-mean baseline in `rlhf_toy` includes each sample's own reward. That scales the expected update by exactly $1 - 1/B$ (the cross terms vanish), so the fixed point stays $\pi^*$; no fix needed.
- Frozen modules: `autograd.py` 5917d4ec91f7, `seq_ops_l3.py` 6187fda66d52 (v1.1), unchanged; the two level commits add only `post_ops_l1.py`, `post_ops_l2.py` and the four `post-train-*` data files and touch no other module. Every widget ships modules by path through `data`, so they are byte-identical by construction (the L1 script also asserts it).
- Attention ops: `post_ops_l1` imports `from autograd import Tensor, cross_entropy` by name (no star import), and its forward pass is `seq_ops_l4.lm_logits`, whose attention is `seq_ops_l3.attention` v1.1. Padding uses END ids under the causal mask, so no row is ever all `-inf`. The l4 `sft_step` solution imports by name too.
- Data: `post-train-chat.json` and `post-train-pairs.json` equal what the scripts rebuild (asserted); the shipped SFT weights match an independent retrain (route B) to 1e-4 in float32. Under 256 KB each.

- app/content/data/ai/post_ops_l2.py | `sigmoid` (scalar path), hence `bt_prob`, `dpo_loss` | note | A float or NumPy scalar goes through `math.exp(-z)`, which raises `OverflowError` for $z < -709$: `dpo_loss` on a margin of -800 raises instead of returning 800. No graded case comes near; the module is frozen. | No change to the frozen file. Tell later levels (L3, L4 briefs) to pass margins through `np.logaddexp(0, -m)` in their own module if they can be large.

## Level 1 (Supervised fine-tuning)

- app/content/courses/post-train/l3-loss-masking.json | screens[4] hints[1], hints[2], feedback.correct | error | "Input ASST at position 10 predicts J", "So entry 10 of the mask is about J" and "The ASST input predicts J, so entry 10 is 1". In the canvas's 20 ids, USER is 0, "Thy name?" is 1 to 9, END is 10, ASST is 11 and J is 12. Entry 10's target is ASST (mask 0); entry 11 is the first 1, as screen 5's test 1 expects. The canvas pointer "input k = 10" sits on END, so text and canvas disagree on the screen that teaches the shift. | Hints: "Input ASST at position 11 predicts J." and "So entry 11 of the mask is about J." Feedback: "Entry $k$ is about `ids[k + 1]`. The ASST input predicts J, so entry 11 is 1." Move the pointers to 11 ("input k = 11") and 12 ("its target").
- app/content/courses/post-train/l3-loss-masking.json | screens[3] explain | error | "The unmarked targets cost 2.4436 on average with them and 2.0499 without." The 11 unmarked targets average $(19 \times 2.4436 - 8 \times 2.0499)/11 = 2.7299$; 2.4436 is the mean over all 19. | "The mean is 2.4436 with the unmarked targets and 2.0499 without them. Their gradients would push the model towards guessing questions, so they are masked out."
- app/content/courses/post-train/review-1.json | items[9] | error | Adam's step gives 0.2001; the plain-gradient slip gives $0.2 + 0.0001 \times 0.5 = 0.20005$, which rounds to 0.2001 at the "4 decimal places" the question asks for. A learner who uses plain gradient descent and rounds half up is marked right, and the `sgd` line can only fire on an unrounded entry. | Rate 0.001: Adam gives 0.2010, plain descent 0.2005, the sign slip 0.1990 (all distinct at 4 places). Update the feedback, explain and slips.
- app/content/courses/post-train/l4-a-fine-tuning-run.json | screens[6] explain; screens[9] prose; summary.trap; review-1 items[8] | warning | The lesson makes the held-out SFT loss the judge of which checkpoint to ship and says "Ouyang et al. chose their SFT checkpoint by a reward model's score on held-out prompts, another held-out judge". Ouyang et al. 2022 (section 3.5) report the opposite lesson for loss: their SFT models over-fit validation loss after 1 epoch, yet they trained 16 epochs because the reward-model score and human ratings kept improving. The citation, read as support, misstates the paper; for the tiny model the held-out loss is a fair judge. | Explain: "Here the held-out loss is our judge. Ouyang et al. trained 16 epochs, long past the held-out loss minimum, because a reward model's score on held-out prompts kept rising: the judge should measure what you want." Screens[9]: "...and a held-out judge says when to stop."
- app/content/courses/post-train/l4-a-fine-tuning-run.json | screens[5] code (4 hidden tests) | warning | Scoring the run on `TRAIN` instead of `HELD` passes all 4 tests (it returns 1.49 and 1.50, below 2.1), and so does returning the last batch loss (1.73 and 1.71). Tests 2 and 3 only check a threshold on element 0 and test 1 checks only the loss list, so the "held-out" half of the return is never pinned. The lesson's own trap (screen 6) is judging on the training data. | Add test 5: `sft_run(3, 0.001, 2)[0]` expect `2.804785452168604`, isclose rel 1e-6 (the training set gives 2.8217, the last batch 3.3783), with a `test-5` feedback line: "Test 5 wants the held-out loss: score `HELD` with the final weights."
- app/content/courses/post-train/l2-the-chat-format.json | quiz[2] option 'error' why; screens[4] test 7 | warning | The quiz marks "An error that blocks every such message" wrong ("nothing needs blocking"), but the lesson's code widget requires exactly that: test 7 expects `KeyError` for a user message containing "<|end|>", and screens[7] feedback calls the refusal "also safe". A learner meets two rules. | Why: "A real tokeniser encodes the characters, so nothing needs blocking; our 65-character alphabet has no '<', which is why `encode` refuses it here."
- app/content/courses/post-train/l1-base-or-assistant.json | screens[9] option 'accurate' why | warning | "Tuning changes form, not knowledge. Neither is more accurate by default." This states as a law what screens[4] rightly calls "a finding about their models, not a law" (the brief asks for that hedge); tuning does change measured accuracy (InstructGPT improved TruthfulQA). | "Tuning mostly changes form, not knowledge: neither model knows more about the filings."
- app/content/courses/post-train/l1-base-or-assistant.json | screens[6] explain; l4-a-fine-tuning-run.json screens[7] explain; homework-1.json items[3] model | warning | "Real models are far larger, but the papers report the same pull", "The papers find such facts generalise poorly", "the papers find that it mostly teaches a way of replying": no paper is named for the claim that new facts are learnt slowly in fine-tuning and raise hallucination. The tiny model cannot show it (it misses names it trained on too, as screen 6 says), so the claim rests on the citation. | Name it: "Gekhman et al. (2024) found that fine-tuning examples with new facts are learnt slowly and make a model hallucinate more." Use "Zhou et al. (2023)" for the style claim in the homework model.
- app/content/courses/post-train/l1-base-or-assistant.json | screens[4] question and feedback | note | "How many characters did the tiny GPT see in pretraining?" 2,560,000 counts predicted positions: the training text is 225,000 characters, drawn about 11 times over. | "How many character predictions did pretraining make?" or add "(the 225,000-character text about 11 times over)" to the feedback.
- app/content/courses/post-train/l2-the-chat-format.json | screens[8] explain | note | "With the plain-text loss, resizing moved it only from 1.6898 to 1.6922" reads awkwardly ("it"). | "Resizing moved the plain-text loss only from 1.6898 to 1.6922 on our held-out slice."
- app/content/courses/post-train/homework-1.json items[0]; l3-loss-masking.json screens[7]; l4-a-fine-tuning-run.json screens[8] | feedback.byKey | note | Common wrong solutions first fail a test with no feedback line, so the learner sees only "Check the first failing test": returning 0 for a conversation with no reply (homework test 5), returning 0 for an all-empty batch (l3 test 4), reporting `abs(after - before)` (l4 test 4). `--strict-feedback` passes because no shipped mutant reaches them. | Add `test-5`: "Test 5 has no assistant turn: the mask sums to 0, so return nan." `test-4` (l3): "Test 4 has no reply in any row: return nan, not 0." `test-4` (l4): "Test 4 swaps the models: forgetting can be negative; do not take its size."

## Level 2 (Reward models, RLHF and DPO)

- app/content/courses/post-train/l8-dpo.json | screens[5] code (6 hidden tests) | warning | Every `dpo_toy` test (3 to 6) uses $\beta = 1$, and tests 1 and 2 test only `dpo_loss`. A `dpo_toy` with $\beta$ left out of the sigmoid, left out of the gradient factor, or multiplying the reference term ($h = \ln\pi - \beta\ln\pi_{\text{ref}}$) passes all 6 tests (W26 to W28). Where $\beta$ sits is the point of lessons 7 and 8. The homework's `dpo_rewards` catches these (its test 1 uses $\beta = 0.5$). | Add test 7: `dpo_toy([(2, 0), (1, 3), (2, 1)], [0.4, 0.3, 0.2, 0.1], 0.5, 3, 1.0)` expect `[0.3108598663230492, 0.29629564561254296, 0.31590846020448926, 0.0769360278599186]`, isclose rel 1e-9 (the three variants give first entries 0.3158, 0.2304, 0.3065), and a `test-7` line: "Test 7 uses $\beta = 0.5$: $\beta$ multiplies the gap inside $\sigma$ and the gradient."
- app/content/courses/post-train/l7-reward-on-a-leash.json | screens[5] code (8 hidden tests) | note | Test 5, the only exact REINFORCE test, uses $\beta = 1$. A penalty with $\beta$ left out (W35) is caught only by test 7's 0.02 threshold, and `kl` that keeps $p = 0$ terms (W23) first fails test 4; neither test has a feedback line. | Add `test-4`: "Test 4 has a zero in $p$: leave out terms with $p = 0$ ($0 \ln 0 = 0$)." and `test-7`: "Test 7 uses $\beta = 0.5$: the penalty is $\beta \ln(\pi/\pi_{\text{ref}})$." Optionally run test 5 at $\beta = 0.5$.
- app/content/courses/post-train/problems-2.json | items[2].parts[2] | note | "Is the pair already 'won'?" keyed "Yes: the margin is positive". The loss is still 0.5544 and its gradient still pushes; what holds is that the implicit reward ranks the pair correctly. The reading "won = nothing left to learn" is reasonable and marked wrong. | "Does the implicit reward already rank the preferred answer higher?" keeping the same options.
- app/content/courses/post-train/l8-dpo.json | quiz[1] | note | "Which models does DPO training need in memory?" keyed "The policy being trained and the frozen reference". The reference's log-probabilities on the pairs are fixed, so they can be computed once before training; the reference need not stay in memory. | "Whose log-probabilities does every DPO margin need?"
- app/content/courses/post-train/l8-dpo.json | screens[10] prose | note | "a tilt away from its current benchmark weights" mixes portfolio weights with DPO's distribution over candidates (here, which model portfolio to recommend). | "The desk wants a probability of recommending each model portfolio, tilted away from its current mix, that matches those choices..."
- app/content/courses/post-train/l5-learning-from-comparisons.json | screens[0] explain | note | "InstructGPT therefore asked labellers to rank several answers" gives the paper a motive it does not state; Ouyang et al. present ranking $K = 4$ to 9 answers as a way to collect $\binom{K}{2}$ comparisons per prompt. | "People's scales drift, but their comparisons agree far more often. InstructGPT's labellers ranked several answers rather than scoring each."
- app/content/courses/post-train/l6-a-reward-model.json | screens[1] explain | note | "300 noisy verdicts pin the weights down to about a tenth": the fitted weights miss the true ones by 0.09, 0.16 and 0.02. | "...pin the weights down to within about 0.15."

## Tolerances and margins (no finding)

- Thresholds, measured in CPython with the modules: l4 `sft_run` held-out 1.784 and 1.780 against 2.1; l7 REINFORCE within 0.0002 ($\beta = 1$, seed 0) and 0.0024 ($\beta = 0.5$, seed 1) of $\pi^*$ against 0.02; l8 DPO within 0.0016 and 0.0037 against 0.02; homework-2 `dpo_rewards` within 0.046 and 0.087 against 0.15; l6 held-out accuracy 0.73 against 0.7 (deterministic); homework-2 planted accuracy 0.805 against 0.75, largest weight index 1 ($w = (0.217, 2.213, -0.225)$).
- Numeric tolerances: none of the 104 answer and `wrong` band pairs in the L1 and L2 files overlap, apart from the rounding case in review-1 items[9] above.

## Automated checks (no finding)

- `node tools/run-number-scripts.mjs --python <venv> --only post-train-L`: 2 of 2 passed, 61 s. Directly with `ZQ_NUMBERS_STRICT=1` and default threads: L1 310 of 310 (58 s), L2 198 of 198 (5 s); 0 uncovered on-screen numbers. Every check recomputes (two routes: route B retrain and loops, Newton against gradient ascent, scikit-learn with $C = 10^6$, BFGS against the closed form); the only literal-only claims are integer arithmetic for slips. The weight and data files are what `--write` produces (the chat set and pairs are compared for equality; the weights against a retrain to 1e-4).
- `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>`, each file alone: 0 failures on all 14 files (16 Python widgets, all shipped mutants first fail their named tests).
- `same-course-reuse.mjs --all | grep -E "\] (\[[a-z-]+\] )?error "`: no post-train line.
- `voice-scan.py 35` on the course folder: 0 sentences over 35 words, 0 explanations over three sentences, 0 doubled words. No em-dashes, no exclamation marks, no American spellings in the L1 and L2 text.
- Every stated number recomputed: template counts (30, 44, 19, 22, 28), parameter counts (18,212, 18,277, 258, 97, 388), masked means (2.05, 0.75, 1.00, 0.70, 1.4778, 1.855, 0.825), Adam steps, sigmoids, Elo (0.7597, 1.1513, 0.9091, 0.5756, 0.6401, 1.7783), the $\beta$ table and frontier (including 0.9726, 0.2764, 0.4065, 0.5788), DPO margins and losses (0.25, 0.5759, 0.5981, 0.3, 0.5544), the KL of problems-2 (0.5023), and the greedy replies ("I know Silvia." for Pistol, "I know Speed." for Romeo). All agree apart from the findings above.

## Appendix: wrong solutions tried, per code widget

Each source below was added as an extra mutant to a scratch copy of the file and graded by `grade-all.mjs --root <copy> --code` (the engine's own harness, prelude and data). "Fails test N first" is the first failing hidden test. 35 tried, 5 survive.

### l1-base-or-assistant.json `.screens[5].widget` (5 hidden tests)

**W34. format_examples with roles swapped.** Result: fails test 3 first.

```python
from gpt_ops_l2 import sample_text


def continue_text(weights, prompt, n, seed):
    return sample_text(weights, prompt, n, seed=seed)[len(prompt):]


def format_examples(pairs):
    return [[{"role": "user", "content": a}, {"role": "assistant", "content": q}] for q, a in pairs]
```

### l2-the-chat-format.json `.screens[4].widget` (7 hidden tests)

**W6. chat template with roles swapped.** Result: fails test 1 first.

```python
from gpt_ops_l2 import encode

USER, ASSISTANT, END = 65, 66, 67


def apply_template(messages):
    ids = []
    for m in messages:
        role = ASSISTANT if m["role"] == "user" else USER
        ids += [role] + encode(m["content"]) + [END]
    return ids


def stop_at_end(ids):
    out = []
    for t in ids:
        if t == END:
            break
        out.append(t)
    return out
```

### l2-the-chat-format.json `.screens[8].widget` (7 hidden tests)

**W7. new rows set to zero instead of small random values.** Result: fails test 4 first.

```python
import numpy as np


def resize_embeddings(weights, n_new, seed):
    rng = np.random.default_rng(seed)
    d = weights["wte"].shape[1]
    out = dict(weights)
    out["wte"] = np.concatenate([weights["wte"], np.zeros((n_new, d))])
    out["head_w"] = np.concatenate([weights["head_w"], rng.standard_normal((d, n_new)) * 0.02], axis=1)
    out["head_b"] = np.concatenate([weights["head_b"], np.zeros(n_new)])
    return out
```

### l3-loss-masking.json `.screens[5].widget` (6 hidden tests)

**W8. SFT loss over prompt tokens too (mask ignored in masked_loss).** Result: fails test 4 first.

```python
import numpy as np
import gpt_ops_l2 as G

USER, ASSISTANT, END = 65, 66, 67


def loss_mask(ids):
    mask, inside = [], False
    for t in ids[1:]:
        if inside:
            mask.append(1)
            if t == END:
                inside = False
        else:
            mask.append(0)
            if t == ASSISTANT:
                inside = True
    return mask


def masked_loss(weights, ids, mask):
    ids = np.asarray(ids)
    z = G.forward_logits(weights, ids[:-1])
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    loss = -lp[np.arange(len(ids) - 1), ids[1:]]
    m = np.ones(len(ids) - 1)
    return float((m * loss).sum() / m.sum())
```

### l3-loss-masking.json `.screens[7].widget` (4 hidden tests)

**W9. an all-empty batch returns 0 instead of nan.** Result: fails test 4 first.

```python
import numpy as np


def batch_masked_loss(weights, batch):
    vals = []
    for ids in batch:
        m = loss_mask(ids)
        if sum(m) == 0:
            continue
        vals.append(masked_loss(weights, ids, m))
    if not vals:
        return 0.0
    return sum(vals) / len(vals)
```

### l4-a-fine-tuning-run.json `.screens[3].widget` (5 hidden tests)

**W10. SFT loss over prompt tokens too (every non-padding target).** Result: fails test 1 first.

```python
import numpy as np
from autograd import Tensor, cross_entropy
from seq_ops_l4 import lm_logits
from gpt_ops_l2 import to_model
from gpt_ops_l3 import adam_update


def sft_step(weights, state, batch, lr):
    X, Y, M = batch
    P = {k: Tensor(v) for k, v in weights.items()}
    V = weights["head_w"].shape[1]
    sel = np.flatnonzero(((np.asarray(Y) != 67) | (np.asarray(M) > 0)).reshape(-1))
    logits = lm_logits(np.asarray(X), to_model(P), 4).reshape(-1, V)
    loss = cross_entropy(logits[sel], np.asarray(Y).reshape(-1)[sel])
    loss.backward()
    grads = {k: P[k].grad for k in weights}
    return loss.item(), adam_update(weights, grads, state, lr)
```

### l4-a-fine-tuning-run.json `.screens[5].widget` (4 hidden tests)

**W11. scores the run on the training conversations, not the held-out ones.** Result: SURVIVES (passes every hidden test).

```python
import numpy as np
from gpt_ops_l3 import adam_init
from post_ops_l1 import pad_batch, sft_step, assistant_loss


def sft_run(steps, lr, seed):
    rng = np.random.default_rng(seed)
    w = W0
    state = adam_init(w)
    losses = []
    for _ in range(steps):
        ix = rng.integers(0, len(TRAIN), 8)
        X, Y, M = pad_batch([TRAIN[i] for i in ix])
        loss, w = sft_step(w, state, X, Y, M, lr)
        losses.append(loss)
    return assistant_loss(w, TRAIN), losses
```

**W12. returns the last batch loss as the held-out loss.** Result: SURVIVES (passes every hidden test).

```python
import numpy as np
from gpt_ops_l3 import adam_init
from post_ops_l1 import pad_batch, sft_step, assistant_loss


def sft_run(steps, lr, seed):
    rng = np.random.default_rng(seed)
    w = W0
    state = adam_init(w)
    losses = []
    for _ in range(steps):
        ix = rng.integers(0, len(TRAIN), 8)
        X, Y, M = pad_batch([TRAIN[i] for i in ix])
        loss, w = sft_step(w, state, X, Y, M, lr)
        losses.append(loss)
    return losses[-1], losses
```

### l4-a-fine-tuning-run.json `.screens[8].widget` (4 hidden tests)

**W13. reports the size of the change, abs(after - before).** Result: fails test 4 first.

```python
import numpy as np
from gpt_ops_l2 import encode
from gpt_ops_l3 import eval_loss


def forgetting(weights_before, weights_after, text):
    ids = encode(text)
    return abs(eval_loss(weights_after, ids) - eval_loss(weights_before, ids))
```

### homework-1.json `.items[0].widget` (6 hidden tests)

**W1. SFT loss over prompt tokens too (every target counted).** Result: fails test 1 first.

```python
import numpy as np
import gpt_ops_l2 as G

USER, ASSISTANT, END = 65, 66, 67


def sft_loss(weights, conversation):
    ids = []
    for m in conversation:
        ids += [USER if m["role"] == "user" else ASSISTANT] + G.encode(m["content"]) + [END]
    mask, inside = [], False
    for t in ids[1:]:
        if inside:
            mask.append(1)
            if t == END:
                inside = False
        else:
            mask.append(0)
            if t == ASSISTANT:
                inside = True
    m = np.ones(len(ids) - 1)
    if m.sum() == 0:
        return float("nan")
    x = np.asarray(ids)
    z = G.forward_logits(weights, x[:-1])
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    loss = -lp[np.arange(len(x) - 1), x[1:]]
    return float((m * loss).sum() / m.sum())
```

**W2. chat template with roles swapped.** Result: fails test 1 first.

```python
import numpy as np
import gpt_ops_l2 as G

USER, ASSISTANT, END = 65, 66, 67


def sft_loss(weights, conversation):
    ids = []
    for m in conversation:
        ids += [ASSISTANT if m["role"] == "user" else USER] + G.encode(m["content"]) + [END]
    mask, inside = [], False
    for t in ids[1:]:
        if inside:
            mask.append(1)
            if t == END:
                inside = False
        else:
            mask.append(0)
            if t == ASSISTANT:
                inside = True
    m = np.asarray(mask, dtype=float)
    if m.sum() == 0:
        return float("nan")
    x = np.asarray(ids)
    z = G.forward_logits(weights, x[:-1])
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    loss = -lp[np.arange(len(x) - 1), x[1:]]
    return float((m * loss).sum() / m.sum())
```

**W3. a conversation with no reply returns 0 instead of nan.** Result: fails test 5 first.

```python
import numpy as np
import gpt_ops_l2 as G

USER, ASSISTANT, END = 65, 66, 67


def sft_loss(weights, conversation):
    ids = []
    for m in conversation:
        ids += [USER if m["role"] == "user" else ASSISTANT] + G.encode(m["content"]) + [END]
    mask, inside = [], False
    for t in ids[1:]:
        if inside:
            mask.append(1)
            if t == END:
                inside = False
        else:
            mask.append(0)
            if t == ASSISTANT:
                inside = True
    m = np.asarray(mask, dtype=float)
    if m.sum() == 0:
        return 0.0
    x = np.asarray(ids)
    z = G.forward_logits(weights, x[:-1])
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    loss = -lp[np.arange(len(x) - 1), x[1:]]
    return float((m * loss).sum() / m.sum())
```

### homework-1.json `.items[1].widget` (4 hidden tests)

**W4. system template with roles swapped.** Result: fails test 1 first.

```python
from gpt_ops_l2 import encode

USER, ASSISTANT, END = 65, 66, 67


def apply_template_sys(messages):
    msgs = list(messages)
    prefix = ""
    if msgs and msgs[0]["role"] == "system":
        prefix = msgs.pop(0)["content"] + "\n"
    ids = []
    for m in msgs:
        text = m["content"]
        if m["role"] == "user" and prefix:
            text, prefix = prefix + text, ""
        ids += [ASSISTANT if m["role"] == "user" else USER] + encode(text) + [END]
    return ids
```

**W5. system text as its own user turn.** Result: fails test 1 first.

```python
from gpt_ops_l2 import encode

USER, ASSISTANT, END = 65, 66, 67


def apply_template_sys(messages):
    msgs = list(messages)
    prefix = ""
    ids = []
    if msgs and msgs[0]["role"] == "system":
        ids = [USER] + encode(msgs.pop(0)["content"]) + [END]
    for m in msgs:
        text = m["content"]
        if m["role"] == "user" and prefix:
            text, prefix = prefix + text, ""
        ids += [USER if m["role"] == "user" else ASSISTANT] + encode(text) + [END]
    return ids
```

### l5-learning-from-comparisons.json `.screens[6].widget` (6 hidden tests)

**W14. Bradley-Terry with the sign flipped in bt_prob.** Result: fails test 1 first.

```python
import math


def bt_prob(ra, rb):
    return 1 / (1 + math.exp(ra - rb))


def elo_to_bt(points):
    return points * math.log(10) / 400


def fit_bt(wins, steps=5000, lr=0.01):
    k = len(wins)
    s = [0.0] * k
    for _ in range(steps):
        g = [0.0] * k
        for i in range(k):
            for j in range(k):
                if i != j and wins[i][j]:
                    q = wins[i][j] * (1 - bt_prob(s[i], s[j]))
                    g[i] += q
                    g[j] -= q
        s = [a + lr * b for a, b in zip(s, g)]
        s = [a - s[0] for a in s]
    return s
```

**W15. Bradley-Terry with the sign flipped in the fit (winner debited).** Result: fails test 4 first.

```python
import math


def bt_prob(ra, rb):
    return 1 / (1 + math.exp(-(ra - rb)))


def elo_to_bt(points):
    return points * math.log(10) / 400


def fit_bt(wins, steps=5000, lr=0.01):
    k = len(wins)
    s = [0.0] * k
    for _ in range(steps):
        g = [0.0] * k
        for i in range(k):
            for j in range(k):
                if i != j and wins[i][j]:
                    q = wins[i][j] * (1 - bt_prob(s[i], s[j]))
                    g[i] -= q
                    g[j] += q
        s = [a + lr * b for a, b in zip(s, g)]
        s = [a - s[0] for a in s]
    return s
```

**W16. scores pinned by subtracting the mean, not the first.** Result: fails test 4 first.

```python
import math


def bt_prob(ra, rb):
    return 1 / (1 + math.exp(-(ra - rb)))


def elo_to_bt(points):
    return points * math.log(10) / 400


def fit_bt(wins, steps=5000, lr=0.01):
    k = len(wins)
    s = [0.0] * k
    for _ in range(steps):
        g = [0.0] * k
        for i in range(k):
            for j in range(k):
                if i != j and wins[i][j]:
                    q = wins[i][j] * (1 - bt_prob(s[i], s[j]))
                    g[i] += q
                    g[j] -= q
        s = [a + lr * b for a, b in zip(s, g)]
        s = [a - sum(s) / k for a in s]
    return s
```

### l6-a-reward-model.json `.screens[4].widget` (6 hidden tests)

**W17. Bradley-Terry sign flipped: gradient descent on the log-likelihood.** Result: fails test 2 first.

```python
import numpy as np


def pair_features(x_w, x_l):
    return (np.asarray(x_w, dtype=float) - np.asarray(x_l, dtype=float)).tolist()


def fit_reward(pairs, lr, steps):
    D = np.array([pair_features(a, b) for a, b in pairs])
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(D @ w)))
        w = w - lr * ((1 - p)[:, None] * D).mean(0)
    return w.tolist()


def reward_accuracy(w, pairs):
    m = np.array([np.dot(w, pair_features(a, b)) for a, b in pairs])
    return float(((m > 0) + 0.5 * (m == 0)).mean())
```

**W18. a tie counts 0 (strict >).** Result: fails test 6 first.

```python
import numpy as np


def pair_features(x_w, x_l):
    return (np.asarray(x_w, dtype=float) - np.asarray(x_l, dtype=float)).tolist()


def fit_reward(pairs, lr, steps):
    D = np.array([pair_features(a, b) for a, b in pairs])
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(D @ w)))
        w = w + lr * ((1 - p)[:, None] * D).mean(0)
    return w.tolist()


def reward_accuracy(w, pairs):
    m = np.array([np.dot(w, pair_features(a, b)) for a, b in pairs])
    return float((m > 0).mean())
```

### l7-reward-on-a-leash.json `.screens[5].widget` (8 hidden tests)

**W19. KL penalty to the current policy (ln p/p = 0).** Result: fails test 5 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - beta * np.log(p[a] / p[a])
        adv = R - R.mean()
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W20. KL penalty to the previous step's policy (a moving reference, trust region).** Result: fails test 5 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    prev = ref.copy()
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - beta * np.log(p[a] / prev[a])
        prev = p.copy()
        adv = R - R.mean()
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W21. REINFORCE without a baseline.** Result: fails test 5 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - beta * np.log(p[a] / ref[a])
        adv = R
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W22. baseline from the raw reward only (penalty left out of the baseline).** Result: fails test 5 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - beta * np.log(p[a] / ref[a])
        adv = R - r[a].mean()
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W23. kl keeps p = 0 terms (0 ln 0 = nan).** Result: fails test 4 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) if a > 0 else float("nan") for a, b in zip(p, q))


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - beta * np.log(p[a] / ref[a])
        adv = R - R.mean()
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W35. KL penalty with beta left out (fixed reference kept).** Result: fails test 7 first.

```python
import math
import numpy as np


def optimal_policy(pi_ref, r, beta):
    w = [p * math.exp(x / beta) for p, x in zip(pi_ref, r)]
    z = sum(w)
    return [v / z for v in w]


def kl(p, q):
    return sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    k = len(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p = p / p.sum()
        a = rng.choice(k, batch, p=p)
        R = r[a] - np.log(p[a] / ref[a])
        adv = R - R.mean()
        g = (adv[:, None] * (np.eye(k)[a] - p)).mean(0)
        th = th + lr * g
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

### l8-dpo.json `.screens[5].widget` (6 hidden tests)

**W24. DPO without the reference model (dpo_toy only; dpo_loss right).** Result: fails test 3 first.

```python
import math
import numpy as np


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    m = beta * ((lp_w - lpref_w) - (lp_l - lpref_l))
    return -math.log(1 / (1 + math.exp(-m)))


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp
        c = -beta * (1 - 1 / (1 + np.exp(-beta * (h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W25. DPO with beta multiplying only the winner's log-ratio (dpo_loss).** Result: fails test 1 first.

```python
import math
import numpy as np


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    m = beta * (lp_w - lpref_w) - (lp_l - lpref_l)
    return -math.log(1 / (1 + math.exp(-m)))


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - ref
        c = -beta * (1 - 1 / (1 + np.exp(-beta * (h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W26. dpo_toy with beta left out of the sigmoid (dpo_loss right).** Result: SURVIVES (passes every hidden test).

```python
import math
import numpy as np


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    m = beta * ((lp_w - lpref_w) - (lp_l - lpref_l))
    return -math.log(1 / (1 + math.exp(-m)))


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - ref
        c = -beta * (1 - 1 / (1 + np.exp(-(h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W27. dpo_toy with beta left out of the gradient factor (dpo_loss right).** Result: SURVIVES (passes every hidden test).

```python
import math
import numpy as np


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    m = beta * ((lp_w - lpref_w) - (lp_l - lpref_l))
    return -math.log(1 / (1 + math.exp(-m)))


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - ref
        c = -(1 - 1 / (1 + np.exp(-beta * (h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

**W28. dpo_toy with beta multiplying the reference term, h = lp - beta ref (dpo_loss right).** Result: SURVIVES (passes every hidden test).

```python
import math
import numpy as np


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    m = beta * ((lp_w - lpref_w) - (lp_l - lpref_l))
    return -math.log(1 / (1 + math.exp(-m)))


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - beta * ref
        c = -beta * (1 - 1 / (1 + np.exp(-beta * (h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return (p / p.sum()).tolist()
```

### homework-2.json `.items[0].widget` (8 hidden tests)

**W31. Bradley-Terry sign flipped: gradient descent in fit_and_score.** Result: fails test 1 first.

```python
import numpy as np


def fit_and_score(train, test, lr=0.5, steps=500):
    D = np.array([np.subtract(a, b) for a, b in train], dtype=float)
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(D @ w)))
        w = w - lr * ((1 - p)[:, None] * D).mean(0)
    m = np.array([np.dot(w, np.subtract(a, b)) for a, b in test])
    acc = float(((m > 0) + 0.5 * (m == 0)).mean())
    return w.tolist(), acc


def policy_from_reward(w, answers, pi_ref, beta):
    r = np.asarray(answers, dtype=float) @ np.asarray(w, dtype=float)
    p = np.asarray(pi_ref, dtype=float) * np.exp((r - r.max()) / beta)
    return (p / p.sum()).tolist()
```

**W32. policy_from_reward multiplies by beta instead of dividing.** Result: fails test 7 first.

```python
import numpy as np


def fit_and_score(train, test, lr=0.5, steps=500):
    D = np.array([np.subtract(a, b) for a, b in train], dtype=float)
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(D @ w)))
        w = w + lr * ((1 - p)[:, None] * D).mean(0)
    m = np.array([np.dot(w, np.subtract(a, b)) for a, b in test])
    acc = float(((m > 0) + 0.5 * (m == 0)).mean())
    return w.tolist(), acc


def policy_from_reward(w, answers, pi_ref, beta):
    r = np.asarray(answers, dtype=float) @ np.asarray(w, dtype=float)
    p = np.asarray(pi_ref, dtype=float) * np.exp((r - r.max()) * beta)
    return (p / p.sum()).tolist()
```

**W33. policy_from_reward without the reference (uniform).** Result: fails test 7 first.

```python
import numpy as np


def fit_and_score(train, test, lr=0.5, steps=500):
    D = np.array([np.subtract(a, b) for a, b in train], dtype=float)
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(D @ w)))
        w = w + lr * ((1 - p)[:, None] * D).mean(0)
    m = np.array([np.dot(w, np.subtract(a, b)) for a, b in test])
    acc = float(((m > 0) + 0.5 * (m == 0)).mean())
    return w.tolist(), acc


def policy_from_reward(w, answers, pi_ref, beta):
    r = np.asarray(answers, dtype=float) @ np.asarray(w, dtype=float)
    p = np.ones(len(pi_ref)) * np.exp((r - r.max()) / beta)
    return (p / p.sum()).tolist()
```

### homework-2.json `.items[1].widget` (4 hidden tests)

**W29. dpo_rewards with beta left out of the sigmoid.** Result: fails test 1 first.

```python
import math
import numpy as np


def dpo_rewards(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - ref
        c = -beta * (1 - 1 / (1 + np.exp(-(h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    lp = th - np.log(np.exp(th).sum())
    ir = beta * (lp - ref)
    return (ir - ir[0]).tolist()
```

**W30. dpo_rewards without the reference model.** Result: fails test 1 first.

```python
import math
import numpy as np


def dpo_rewards(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp
        c = -beta * (1 - 1 / (1 + np.exp(-beta * (h[:, None] - h[None, :])))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    lp = th - np.log(np.exp(th).sum())
    ir = beta * (lp - ref)
    return (ir - ir[0]).tolist()
```


## Fix pass

Applied with targeted edits; every corrected number recomputed (the L1 and L2 number scripts pass strict, 314 of 314 and 202 of 202). 19 findings: 19 fixed, 0 declined, 0 deferred.

Errors
1. l3 screens[4] shift by one: fixed. Hints and feedback say position and entry 11; canvas pointers at 11 ("input k = 11") and 12. The L1 script now asserts ASST is id 11 after END (10), mask entry 11 is the first 1, and the pointer positions.
2. l3 screens[3] explain: fixed as proposed ("The mean is 2.4436 with the unmarked targets and 2.0499 without them."). The review's 2.7299 recomputes: (19 x 2.4436 - 8 x 2.0499) / 11.
3. review-1 items[9]: fixed with rate 0.001. Adam 0.2 + 0.001 x 0.5/(0.5 + 1e-8) = 0.2010, plain descent 0.2005, sign slip 0.1990, all distinct at 4 places; key 0.2010 (answer 0.201, tolerance 2e-5), slips, feedback, explain and the script claim updated.

Warnings
4. l4 Ouyang citation: fixed. screens[6] explain separates what the paper did (16 epochs, past the held-out loss minimum, reward-model score kept rising) from this course ("Here the held-out loss is our judge"); screens[9] prose says "a held-out judge says when to stop". The trap and review-1 items[8] stay: they judge the toy by held-out loss and make no claim about the paper.
5. l4 `sft_run`: fixed. Test 5 `float(sft_run(3, 0.001, 2)[0])` = 2.804785452168604 (rel 1e-6; TRAIN scoring 2.8217, last batch 3.3783 both recomputed), `test-5` feedback, and two mutants (TRAIN scoring, last batch loss) failing test 5.
6. l2 quiz[2] 'error' why: fixed as proposed.
7. l1 screens[9] 'accurate' why: fixed as proposed.
8. Unnamed "the papers" claims: fixed. Gekhman et al. (2024) in l1 screens[6], l4 screens[7] and homework-1 items[3]; Zhou et al. (2023) for the style claim. The l1 explain uses "Gekhman and colleagues" to stay at three sentences under the voice scan.
9. l8 `dpo_toy`: fixed. Test 7 at beta 0.5 (rel 1e-9, expected [0.31086, 0.29630, 0.31591, 0.07694] recomputed), `test-7` feedback, and three mutants (beta out of the sigmoid 0.3158, out of the gradient factor 0.2304, on the reference term 0.3065) failing test 7.

Notes
10. post_ops_l2 scalar `sigmoid` overflow below -709: not edited (frozen); recorded in `docs/reports/post-train-L2.md`.
11. l1 screens[4]: fixed. The question asks for character predictions; feedback adds the 225,000-character text drawn about 11 times; the script checks 2,560,000 / 225,000 = 11.4.
12. l2 screens[8] explain: fixed as proposed.
13. Missing byKey lines: fixed. `test-5` (homework-1 items[0]), `test-4` (l3 screens[7]) and `test-4` (l4 screens[8]), each with the review's wrong solution (W3, W9, W13) added as a mutant so `--strict-feedback` reaches them.
14. l7: fixed. `test-4` and `test-7` feedback, with W23 and W35 as mutants (tests 4 and 7). Test 5 left at beta 1.
15. problems-2 items[2].parts[2]: fixed as proposed (options unchanged).
16. l8 quiz[1]: fixed as proposed; the correct line now reads "The policy's and the frozen reference's."
17. l8 screens[10]: fixed as proposed.
18. l5 screens[0] explain: fixed as proposed.
19. l6 screens[1] explain: fixed as "within 0.16", not the proposed "about 0.15": the misses are 0.09, 0.16 and 0.02, so 0.16 is the exact bound. The L2 script checks it.

Graded answers changed: 1 (review-1 items[9], 0.2001 to 0.2010). Hidden tests added: l4 test 5, l8 test 7. Mutants added: 10.
