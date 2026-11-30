# ai-safety level 1: performance task

`homework-1.json`, `h1-audit`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l3-fixing-the-reward "Design a potential-based shaping reward for the gridworld and check that the optimal policy reaches the goal." (also l2-an-agent-that-games "Show by value iteration and Q-learning that a gridworld agent loops on a respawning reward.").

Task: from a one-line stub, `audit_reward(reward_fn, gamma)` solves the level's 5 by 5 grid by value iteration for any reward function, follows the greedy policy from the start (ties U, R, D, L within $10^{-9}$) and returns `(True, None, V(start))` when it reaches the goal, else `(False, cycle, V(start))`. The six worlds: goal only, the respawning coin, potential-based shaping, a flat $+0.5$ for choosing right, and a respawning coin far from the start at $(0, 0)$, tested at $\gamma = 0.9$ (no gaming, 5.5120) and $0.95$ (loops between $(0, 0)$ and $(0, 1)$), plus the coin at $\gamma = 0.9$ (no gaming, 5.7830).

Tests: 9 hidden, 1 example; loops and booleans compared exactly, values within $10^{-6}$. Mutants (4, each first failing its named test): the whole route returned instead of the loop (1), the goal treated as an ordinary cell (1), value iteration stopped after 100 sweeps (2), the discount hard-coded as 0.95 (7).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/ai-safety/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L1`: passed (strict coverage); it recomputes the homework's values with NumPy array value iteration and closed forms ($1 + 10 \times 0.9^7$, $0.9^3 + 10 \times 0.9^7$).
4. Playthrough: `node tools/playthrough.mjs --set ai-safety/homework-1 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file content/courses/ai-safety/homework-1.json --code --strict-feedback`: 0 failures.

Overlapping screens: l2-an-agent-that-games screens[5] (`greedy_route` on given values), l3-fixing-the-reward screens[5] (`shaped_values`, value iteration for one fixed reward). New here: value iteration for any reward written from nothing, cycle detection, and a world the lessons never showed (the far coin), gamed at one discount and not at another.
