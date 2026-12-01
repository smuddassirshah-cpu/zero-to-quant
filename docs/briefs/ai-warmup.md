# AI strand warm-up row (`figures`): brief (session AQ, 1 Dec; PLAN 8 A12; engine 1438)

Binding with `docs/briefs/ai-wave-ao.md` (setup, worktree, scratch rules). Engine first, then content.

## What a strand row is

A second timed drill beside the mental arithmetic warm-up: two minutes of one-line figures that the AI courses teach and a practitioner should know without a calculator, such as $\log_2 4096$, the share softmax gives a logit, an attention score over $\sqrt{d_k}$, a dense layer's parameter count, a model's weight memory and a Bellman backup. Every answer is a whole number typed into the same numeric box, so the round feels like the quant warm-up and needs no new input type.

It is recall, not first teaching. A figure kind appears only once the learner has completed the lesson that teaches it. It is optional and never counted: no readiness, stage, Today goal or "rounds today" figure reads it.

## Where it shows

- Today: its own card ("AI figures", strand badge) after the warm-up card, only while `ZQ.content.aiToday()` is true (AI strand shown and `settings.aiToday` on). It shows the last score, a sparkline of the last ten rounds, and a button to start. With no kind unlocked it shows one line naming the first lesson that unlocks a kind, and no button.
- The round: the warm-up screen with a set id (`warmup` stays the arithmetic set; the AI set gets its own route, for example `warmup-ai`). Same clock, demo round, auto-advance on a correct typed answer and result screen. No target line: there is no published benchmark for these figures, so none is invented.
- Records: their own history (`state.warmupAi`, entries `{ date, score, seconds, kinds }`), never mixed with `state.warmup`. Minutes go to the `mental` block with source `warmup-ai`, as AI lesson minutes go to `main` (logged time is the learner's real time; curriculum hours are separate).

## Engine (1438)

A generator module (for example `js/engine/figures.js`, `ZQ.figures`, seeded with `ZQ.arith.rng`) with a fixed set of kinds. Content chooses the kinds, ranges, weights and wording; the engine computes operands and the answer. Each kind fills named fields into the content's `tex` and `plain` templates (`{N}`, `{k}` and so on).

| Kind | Fields | Answer |
|---|---|---|
| `pow2` | `k` from `k` range | $2^k$ |
| `log2` | `k`, `N = 2^k` | $k$ |
| `surprisal` | `k`, `N = 2^k` (probability $1/N$) | $k$ bits |
| `softmax2` | a pair `[a, b]` from content `pairs`, logits $\ln a$, $\ln b$ | $100a/(a+b)$, whole by construction (validator) |
| `scale` | `d` from content list (perfect squares), `s` range, `score = s·√d` | $s$ |
| `dense` | `nin`, `nout` ranges, `bias` true or false | `nin·nout (+ nout)` |
| `bytes` | `n` (billions of parameters) from a list, `dtype` from a map such as `{ "fp32": 4, "bf16": 2, "int8": 1 }` | `n · bytes` GB (decimal) |
| `bellman` | `r` range, `gamma` from a list, `v` range; operands drawn so `gamma·v` is whole | `r + gamma·v` |

The same problem never follows itself. Weights work as in `arith.problem`.

- Validator: `content/warmup-ai.json` (optional file; absent is fine) with `seconds`, `kinds[]` of `{ id, kind, weight, tex, plain, lesson, ...ranges }`. Errors: unknown kind; a template field the kind does not fill; a range out of order; a `softmax2` pair or `bellman` draw whose answer is not whole; a negative or non-integer answer over 500 seeds per kind; `lesson` not an existing lesson of a strand `ai` course.
- `tools/test-figures.mjs` (CI static job): every kind over 1,000 seeds recomputed independently of the generator; no repeat in a row; unlock filter; a fixture file in `tools/fixtures/mini-app`.
- `tools/figures-sample.mjs --json [--seeds n]` prints sampled problems (kind, fields, `tex`, `plain`, `ans`) so a number script can recompute them, as `fluency-sample.mjs` does.
- Playthrough: the AI warm-up route with the strand and `aiToday` on (a demo round answered correctly to the end), and the Today card absent with `aiToday` off; `--mobile` too. `test-screen-states.mjs` for the locked card and the unlocked card.
- AUTHORING: a short section on `warmup-ai.json`. ENGINE-BACKLOG status line for 1438.

## Content (after the engine merges)

One file, `app/content/warmup-ai.json`, `seconds: 120`. Six to eight kinds, each tied to the lesson that teaches it, in that lesson's notation. Read the lesson's screens before writing its template. Candidates: `info/l1-surprise-in-bits` (surprisal, log2), `backprop/l15-softmax-cross-entropy` (softmax2), `sequence/l8-scaled-dot-product` (scale), `gpt/l13-counting-parameters` (dense), `gpt/l19-what-fits` (bytes: "7 billion parameters ... in bf16, 2 bytes per parameter"), `rl/l7-value-iteration` (bellman). Ranges stay mental: products within two digits by two digits, powers of two up to $2^{20}$.

Checks: validator 0 errors; voice scan 0 and 0 on the file; `node tools/test-figures.mjs`; a number script `docs/reports/warmup-ai-numbers.py` that reads `figures-sample.mjs --json --seeds 200` and recomputes every answer in Python independently, and checks each template's notation against its lesson (a quoted screen per kind in the report); playthrough of the warm-up route with and without `--mobile`. Report `docs/reports/warmup-ai.md` (kinds, lesson and screen per kind, ranges and why).

## Not in scope

Typed decimals, negative answers, multiple choice, per-kind scores, a stage target, any effect on the quant warm-up's history or chart.
