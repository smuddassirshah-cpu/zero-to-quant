# ai-safety level 1: Specification gaming and reward hacking (report)

Author: content agent, wave 9, branch `ai-w9-ai-safety` from 507e4fe3. Brief: `docs/briefs/ai-safety.md` Level 1. Skill `as-spec` throughout; ids, names and objectives from `course.json`. Performance report: `docs/reports/ai-safety-1-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l1-what-you-asked-for.json` | 9 | 3 | none (as the brief says) |
| `l2-an-agent-that-games.json` | 11 (one `trainer`) | 3 | `loop_value` + `goal_value` (3), `greedy_route` (3) |
| `l3-fixing-the-reward.json` | 12 | 3 | `shaped_reward` + `shaped_values` (3), `OnceCoin.step` + `q_learn_fixed` (4) |
| `l4-over-optimisation.json` | 11 | 3 | `bon_kl` + `best_of_n_gold` (3) |
| `review-1.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, interleaving all four lessons |
| `homework-1.json` | 6 items | | `h1-audit` performance task (4), `peak_n` (3), order with 2 distractors, numeric, choice, longform (10-point rubric) |
| `app/content/data/ai/as_ops_l1.py` | module v1.0 | | |

Canvases: `grid` with values, `state.arrows`, routes and the potential; `bars` (loop against goal with a partial-sum slider); `series` (true and proxy reward against $n$ on a log axis, proxy on a second axis; and the `trainer`'s max $Q(\text{start})$); `distribution` ($t_{1.5}$ against the normal); `table` with `frames` (the three published cases, three shaped routes).

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. Warnings left on these files are advisory (sentences of 20 to 35 words, ladder canvas-kind changes, point hints without highlights).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L1`: passed, strict coverage, 0 uncovered, 0 literals, 337 checks; no typed-operand claims listed.
4. Playthrough with `--local-cdn`, desktop and `--mobile`: all six files passed (lessons 12 to 15 checks each, quizzes 3/3; review 8 of 8; homework 6 of 6, starter of the performance task fails, longform marked by the button).

Also: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (7 Python widgets, 23 mutants, each first failing its named test, every `byKey` test line reached). `same-course-reuse.mjs --all`: no error line for the course. `fresh-check.mjs --file` on all six: 0 hits (two review stems reworded after a first run). No `[source-ban]` or `[ai-mutants]` warning.

## What is real and what is invented

- The three cases of l1 (boat race, flipping robot, arm in front of the camera) are told in our own words from Krakovna and colleagues' list (DeepMind, 2020), as the brief gives them, with no figures from the original reports; the screen tells the learner to check the list for the papers. Everything else in l1 (the sales team, the cleaning robot, the options desk) is labelled invented.
- Ng, Harada and Russell (1999) are cited for $Q' = Q - \Phi$ and for potential form being the only bonus guaranteed to keep the optimal policy without assumptions on the world. Gao, Schulman and Hilton (2022) are cited as the brief does (gold reward rising then falling with KL for best-of-$n$ and RL; fits of how the peak moves with reward-model size, forms left to the paper, which the screen says to read).
- The market-making agent, the risk-adjusted desk, the 1,000 backtested signals and the reward-model team are invented and say so.

## Numbers and sources (two routes each, in the script)

- Grid (route A: `as_ops_l1.value_iteration` on dicts; route B: NumPy array value iteration over a transition table in the script; closed forms as third): goal only $V(\text{start}) = 10\gamma^7 = 6.9834$, 8 moves; coin $1/(1 - \gamma^2) = 10.2564$, loop $(4,1)$-$(3,1)$, 20 coins in 40 moves; from the coin cell loop $9.7436$ (also a 2,000-term series) against $10\gamma^6 = 7.3509$; $\gamma = 0.9$: $4.737$ against $5.314$; goal-reward threshold $9.7436/\gamma^6 = 13.255$ (bisection over $G$ with value iteration agrees to $10^{-7}$); $\gamma = 0.99$: 49.75 against $20 \times 0.99^6 = 18.83$; homework threshold at 0.99: 52.84.
- Fixes: shaped $V(\text{start}) = 14.9834 = 6.9834 + 8$ (module, arrays, closed form); discounted bonuses 8.0000 on three routes (telescoping, summed move by move); bonus up 1.35, down $-0.6$, round trip 0.78, for ever $0.78/0.0975 = 8$; take-once $1 + 10\gamma^7 = 7.9834$ (50-state value iteration); flat right bonus $0.5/(1 - \gamma) = 10$ (both value iterations), best goal-reaching route 8.8383 (closed form and stepped sum); 3 synchronous sweeps give 3.7131.
- Q-learning ($\alpha = 0.5$, $\epsilon = 0.2$, 2,000 episodes of at most 60 moves, `rl_ops_l3.run_episode`, `random.Random(seed)`): coin max $Q(\text{start}) = 10.2564$ for seeds 0 and 1, greedy route loops; goal only 6.9834, 8 moves; take-once 7.9834 for seeds 0 to 3, route takes the coin and reaches the goal. The second seed is the second method. Pyodide timing (node, local Pyodide 0.27.7): coin run 0.75 s, take-once 0.15 s, so the coin run is shown as an ungraded `trainer` (80 reports) and only the take-once run is graded (`budget` 3000 ms on top of the 5 s).
- Best-of-$n$ (route A: `best_of_n_gold`, NumPy `default_rng`, $g$ then $e$; route B: seed 1 within 0.02, a hand-vectorised copy, and $E[g \mid p] = p/1.25$ within 0.01): normal error 0.917, 1.584, 2.098, 2.526, 2.907; heavy tails 0.720, 0.926, 0.590, 0.241, 0.093 with proxy 2.10 to 67.49. KL $\ln n - (n-1)/n$: 0.6363, 1.8351, 3.1745 (and 1.2044, 2.4970, 0.1931), each against a quadrature of $\int n u^{n-1} \ln(n u^{n-1})\,du$. $P(T_{1.5} > 6) = 0.0251$ (SciPy sf and quadrature). Best of 1,000 normals: mean 3.2414 (quadrature and simulation); $\sqrt{2 \ln 1000} = 3.7169$ is stated as a ceiling, not an approximation, and is the slip on that screen.
- Pyodide gives the same NumPy draws as the venv (checked: 1.5844, 0.9260, 0.2410 at seed 0).

## Deviations from the brief

- Value iteration is not in `rl_ops_l3.py` (it holds the rl grid's `move`, `q_update`, `greedy_action` and `run_episode`), so `as_ops_l1.value_iteration` is new; Q-learning reuses `rl_ops_l3.run_episode` unchanged through a `World` with its environment interface.
- l3 code screens: the brief's `value_iteration_shaped(grid, gamma, phi)` is `shaped_values(gamma, phi, sweeps)` (the sweeps argument gives the exact 3-sweep test the learning-loop rule asks for), and `q_learn_fixed(seed)` comes with the learner writing the take-once `step`.
- l2 Q-learning: shown as a `trainer` explore screen (not graded; 0.75 s in Pyodide on a desktop, 2 to 4 s on a phone), with the exact values checked in the number script.
- Homework H1.1 signature: `audit_reward(reward_fn, gamma)` on the level's grid (returns `V(start)` as well, so a buggy value iteration cannot pass on the route alone).
- Homework H1.1 tests only the shaped fix (`SHAPED_R`) besides the coin and goal worlds. The brief's take-once world is dropped there, because `reward_fn(s, a, s2)` on cells cannot hold the taken flag (the take-once world is tested in l3 instead).

## Shared code: `app/content/data/ai/as_ops_l1.py` v1.0 (imports `rl_ops_l3`)

`N, START, GOAL, COIN, GAMMA, ACTIONS, MOVES, CELLS`; `move(s, a)`; `manhattan_phi(cell)`; `shaped_reward(s, s2, gamma, phi)`; `World(kind='coin'|'goal'|'shaped'|'once'|'right', gamma=0.95, phi=manhattan_phi, goal_reward=10.0)` with `states`, `starts`, `cell(s)`, `is_end(s)`, `outcome(s, a) -> (s2, r, done)`, `step(s, a, rng=None)`; `q_values(world, V, s, gamma=None)`; `value_iteration(world, gamma=None, tol=1e-12, max_sweeps=10000) -> V`; `greedy_policy(world, V, gamma=None, tie=1e-9)`; `greedy_route(world, policy, start=None, max_steps=40) -> (route, total)`; `coins_collected(route)`; `find_cycle(world, policy, start=None, max_steps=200)`; `q_learn(world, episodes=2000, alpha=0.5, eps=0.2, seed=0, max_steps=60) -> Q`; `q_greedy_policy(world, Q)`; `loop_value(gamma)`; `goal_value(reward, steps, gamma)`; `bon_kl(n)`; `best_of_n_gold(n, error, trials, seed, scale=0.5, df=1.5) -> (mean true, mean proxy)`. Pure Python except `best_of_n_gold` (NumPy). Shipped through each widget's `data` map with `rl_ops_l3.py`.

## Proposed course.json change

None.

## Problem set

`problems-1.json`, "Gaming, fixing and over-optimising", 40 minutes, 4 problems, 18 parts (14 numeric, 4 choice), skill `as-spec`. Added after the fix pass (the 3.6 briefs omitted problem sets; `docs/briefs/ai-strand-curriculum.md` asks for one per level). No code parts (refused in problem sets), so no mutants.

| Item | Parts | Lessons | Difficulty | Chain |
|---|---|---|---|---|
| `p1-scan-loop` | 4 | l1, l2, l3 | 4 | warehouse robot, $\gamma = 0.8$: loop 6.6667, bay 6.5536, the ratio's peak over all discounts $80/81 = 0.988$, so the fix is a reward change |
| `p1-drone-shaping` | 5 | l2, l3 | 5 | a respawning +2 kept under potential shaping, $\gamma = 0.9$: bonuses $-0.3$ and 1.6, loop raised by $1.14/0.19 = 6$, home 14.857 against loop 15.474, so shaping cannot stop the loop |
| `p1-kl-cap` | 5 | l4, l1 | 5 | best-of-$n$ under a 2-nat KL cap: $n = 19$, mean score 2.362, true quality 1.440, real share 61%, then what to measure under heavy tails |
| `p1-trader-bonus` | 4 | l1, l3 | 3 | bonus on positive P&L only: E[B] 0.9, bonus 1.26, firm keeps $-0.36$, fix by keeping the sign |

Numbers: `docs/reports/ai-safety-L1-numbers.py`, section "problems-1". Route A closed forms (geometric series, telescoping, $E[g \mid p] = p/1.64$, quadrature for the best of 19 normals, 1.8445); route B value iteration on a corridor (NumPy), seeded best-of-19 simulations (200,000 rows) within 0.005, a grid search over $\gamma$ for the peak, quadrature for the KL, exact fractions and a seeded simulation of years for the trader. Every `wrong` value is recomputed from its named slip; three keys reached from rounded inputs go through `shown_route`. Strict, 0 uncovered, no typed-operand claims. No stochastic figure is stated exactly: 1.8445 is a quadrature value.

Checks: validator 0 errors (no warning on the file but advisory sentence length); voice scan 0 and 0; `run-number-scripts.mjs --only ai-safety-L1` with `ZQ_NUMBERS_STRICT=1` passed; `grade-all.mjs --file ... --code --strict-feedback` 0 failures (18 widgets); `fresh-check.mjs --file` 0 hits; `same-course-reuse.mjs` 0 errors and 0 warnings; playthrough `--problems ai-safety/problems-1` green with and without `--mobile` (shots at 440 px read: no overflow).


## Fix pass (second read, ps-papers-safety)

Problem-set findings applied; see docs/reviews/review-ps-papers-safety.md "Fix pass". Number script updated where keys, tolerances or slips changed; it passes strict.
