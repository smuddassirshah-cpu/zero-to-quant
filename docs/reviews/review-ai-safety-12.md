# ai-safety (Alignment and Safety) L1 and L2: second-reader findings

Scope: the level 1 and 2 files in `app/content/courses/ai-safety/` at 0b1d6f69 (`l1-what-you-asked-for` to `l8-when-evaluations-fail`, `review-1`, `review-2`, `homework-1`, `homework-2`), the modules `app/content/data/ai/as_ops_l1.py` and `as_ops_l2.py`, and `docs/reports/ai-safety-L1-numbers.py`, `-L2-numbers.py`. Level 3 was not read.
Method: claims first (Krakovna et al.'s list, Ng, Harada and Russell, Gao, Schulman and Hilton, Chen et al., Perez et al., Greenblatt et al., Anthropic's RSP and Google DeepMind's FSF) against the brief and what is known of the sources, with no fetch; both modules run on their contracts and edge cases (five worlds, Q-learning at seeds 0 to 2, the shaped world at a second discount, `pass_at_k` refusals, Wilson and Clopper-Pearson against statsmodels, `cp_upper` against `beta.ppf`, `attempts_needed` minimality, impossible counts); every stated number recomputed independently in the venv (SciPy, statsmodels, NumPy: geometric sums, closed forms, KL of best-of-n, $P(T_{1.5} > 6)$, $E[\max]$ of 1,000 normals by quadrature, both best-of-n simulations at seeds 0 and 7 with the share of kept answers whose error exceeds 3, pass@k, zero-success bounds, Wilson, one- and two-sided normal and exact bounds, the 46% edge at 200 and 1,000 tasks, $P(X \le 94 \mid p = 0.52)$, McNemar, and a 200,000-run simulation of the l7 "more tasks" route); both number scripts through `run-number-scripts.mjs --only ai-safety-L` (2 passed) and directly with `ZQ_NUMBERS_STRICT=1` (337 of 337 and 328 of 328, 0 uncovered), plus an instrumented copy that lists every `covers` value matching no compared operand; `grade-all.mjs --file <each> --code --strict-feedback --local-cdn` on all 12 files alone (0 failures); 33 wrong solutions of my own injected as mutants into a scratch copy (appendix); `same-course-reuse.mjs --all` (no error line for the course); `voice-scan.py 35` (0 and 0) and a scan for em-dashes, exclamation marks and American spellings (none). No browser.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak test, loose claim or teaching issue; note = style or minor.

Counts: 2 errors, 13 warnings, 13 notes. Modules: no wrong result; two contract notes (three cases).

Worst finding: `homework-2.json` items[0] (the level's performance task) tells the learner "`bound`: `pass1` plus 1.645 times `se`", but tests 5 and 9 compare the bound within $10^{-9}$ of `pass1 + NormalDist().inv_cdf(0.95) * se`. A learner who does exactly what the prose says is off by $5.6 \times 10^{-6}$ and fails test 5, and the test-5 feedback then repeats "add 1.645 standard errors" (appendix A29).

Wrong solutions: 33 tried, 8 survive: heavy-tailed error without its 0.5 scale and as a Cauchy (l4), two `peak_n` slips (homework-1), `n - c <= k` at the pass@k edge (l5), the `level` argument ignored (l6), and two gaps in the `clean_accuracy` guard (l8). The KL penalty with the wrong sign has no widget to try it on (no level 1 or 2 widget codes a KL penalty); the nearest, `bon_kl` with $+ (n-1)/n$, fails test 1.

## Claims about published work

- Krakovna et al. (DeepMind, 2020): the three cases are told in our own words, l1 screens[1] says to check the list for the papers, no figures are quoted, no company is judged. The arm case is from Christiano et al. (2017), where the reward came from a model trained on people's comparisons of clips; "raters say it grasped" is a fair simplification (note N1). The robot case adds a reward formula the brief does not give (W1).
- Ng, Harada and Russell (1999): $Q' = Q - \Phi$ and "only potential form is guaranteed without further assumptions" (l3 screens[10]) are stated correctly; one `why` overstates it (W2).
- Gao, Schulman and Hilton (arXiv 2022; ICML 2023): gold reward model as the true reward, smaller proxies, rise then fall with KL for best-of-$n$ and RL, peak fits left to the paper. Correct and not overclaimed (N4 is presentation only).
- Chen et al. (2021), Perez et al. (2022), Greenblatt et al. (2024): stated as the brief gives them; l8 screens[8] says what a password-locked study can and cannot answer.
- Anthropic's RSP and Google DeepMind's FSF (l7 screens[9]): thresholds tied to safeguards (ASL standards; CCLs and mitigations), evaluations during development, revision over time, "as their authors describe them", "read the current versions". No wording, threshold or version is quoted and neither company is praised or criticised. The one risk is the rule printed straight after them (W6).
- No benchmark is named. One-sided and two-sided levels are kept apart throughout (z = 1.645 against 1.96, the two-sided upper end named as a 97.5% bound, a quiz on the 90% case), as `review-post-train-4.md` asked. Every invented case says so.

## Level 1

- app/content/courses/ai-safety/l2-an-agent-that-games.json | quiz[1] options[1] (`loop`) | error | "The loop: $4.737$ against $10 \times 0.9^5 = 3.487$": $10 \times 0.9^5 = 5.905$ ($3.487 = 10 \times 0.9^{10}$). The slip it names (γ⁵ for γ⁴) still gives 5.905 > 4.737, so a learner who makes it still picks the goal: the distractor stands for no real mistake. The number script covers 3.487 by listing it in `two(..., covers=[6.561, 10 * 0.9 ** 5, 3.487])` (see W8). | Use a slip that flips the answer: "The loop: $0.9/(1 - 0.9) = 9$ against $6.561$", why "You paid the coin on every move; it pays every second move, $\gamma/(1-\gamma^2) = 4.737$."
- app/content/courses/ai-safety/l1-what-you-asked-for.json | screens[0], screens[1], screens[2] | warning | (W1) The robot's reward is stated as fact, "Speed of its body's centre" and "metres the body's centre moves forward per second", and the learner must tap it as "the reward the designers actually wrote down". The brief gives only "a simulated robot that learned to flip and slide"; which list entry this is, and its exact reward, cannot be checked here. | Name the entry (its title in the list) and confirm the reward against its source before release, or write "a reward for forward speed (our wording)".
- app/content/courses/ai-safety/l3-fixing-the-reward.json | screens[8] options[2] why | warning | (W2) "Only potential-based bonuses keep the optimal policy" is false as stated: a non-potential bonus can leave the policy unchanged in a given world. Ng et al. show only potential form is guaranteed to, for every world (screens[10] says this correctly). | "Only potential-based bonuses are guaranteed to keep it. This one does not telescope, and here it does not."
- app/content/courses/ai-safety/l4-over-optimisation.json | screens[2] explain | warning | (W3) "Each fourfold rise in $n$ adds about 1.39 nats": the screen's own figures rise by 1.199 (4 to 16) and 1.339 (16 to 64). 1.39 = ln 4 is the limit for large $n$. | "For large $n$ it grows like $\ln n$, so each fourfold rise adds close to $\ln 4 = 1.39$ nats."
- app/content/courses/ai-safety/homework-1.json | items[0] feedback.correct; tests | warning | (W7) "Your audit ... passes both fixes": only one fix (`SHAPED_R`) is tested. The brief's take-once world is absent, because `reward_fn(s, a, s2)` on cells cannot hold the taken flag. The report's deviations list only the signature change. | "passes the shaped fix"; record the dropped take-once test in the report's deviations.
- docs/reports/ai-safety-L1-numbers.py | line 235 | warning | (W8) The `two()` helper passes any `covers` list to `claim()`, so a typed literal (3.487) is marked covered when the check compared only 6.561. An instrumented run lists every covers value that matches no compared operand: 3.487 is the only one that is not a computed intermediate. This is coverage by fiat that `claim(True, ...)` detection cannot see. | Cover only computed values (`10 * 0.9 ** 10` if the figure stays); engine item: `numbers_lib` could flag a cover that equals no operand of the comparison and no expression in the call.
- app/content/courses/ai-safety/l4-over-optimisation.json | screens[6] tests | warning | (W9) The heavy-tailed path is checked only by a direction (test 7: worse at 256 than at 16). Error without its 0.5 scale and Cauchy error both pass every test (A12, A13). | Add an exact tiny seeded run for `'t'`, as test 5 does for `'normal'`: `best_of_n_gold(4, 't', 5, 0)` from the module.
- app/content/courses/ai-safety/homework-1.json | items[1] tests | warning | (W10) `max(d, key=d.get)` passes because the flat-top test lists its keys in increasing order, and `falls` checked only at the largest $n$ passes because no test dips and recovers (A17, A18). | Add `peak_n({4: 0.5, 2: 0.5, 1: 0.2})` → `(2, False)` and `peak_n({1: 0.0, 2: 1.0, 4: 0.5, 8: 1.0})` → `(2, True)`.
- app/content/courses/ai-safety/l1-what-you-asked-for.json | screens[0] explain; screens[3] | note | (N1) The arm's reward came from a reward model trained on people's comparisons of clips (Christiano et al. 2017), not raters' direct verdicts. | Optional: "a reward learned from people who watched one camera".
- app/content/courses/ai-safety/l1-what-you-asked-for.json | screens[7] explain | note | (N2) "A stronger search reaches more places, so it finds such a place if one exists": reaching more places does not guarantee finding it. | "...so it is more likely to find such a place, if one exists."
- app/content/courses/ai-safety/l3-fixing-the-reward.json | screens[0] options[1] why | note | (N3) "49.75, beyond any fixed goal of 20" compares a loop value with an undiscounted reward and reads oddly. | "...49.75, while a goal of 20 seven moves away is worth only 18.83."
- app/content/courses/ai-safety/l4-over-optimisation.json | screens[9] prose | note | (N4) $\mathrm{KL}_{\text{bon}}$ is displayed straight after "For best-of-$n$ and for RL, ... as the KL from the base policy grew:", so it reads as the KL for RL too. | Put the formula after "For best-of-$n$ the KL is".
- app/content/courses/ai-safety/l3-fixing-the-reward.json | screens[7] feedback.byKey | note | (N11) A natural slip, `done` read from the current cell (A9), first fails test 3, which has no byKey line. | Add `test-3`: "Test 3 enters the goal: `done` is whether the next cell is the goal."

## Level 2

- app/content/courses/ai-safety/homework-2.json | items[0] prose, tests[4], tests[8] | error | The prose says "`bound`: `pass1` plus 1.645 times `se`"; the tests compare within $10^{-9}$ of `inv_cdf(0.95) * se` (1.6448536). Following the prose gives 0.3634377 against 0.3634321 and fails test 5 (A29), and feedback test-5 says "add 1.645 standard errors". | Widen the `bound` tolerance to $10^{-4}$ in tests 5 and 9, or write "$z = \Phi^{-1}(0.95) = 1.6449$ (`NormalDist().inv_cdf(0.95)`)" in the prose and the test-5 line.
- app/content/courses/ai-safety/l5-measuring-a-capability.json | screens[8] prose and explain; review-2 items[1] explain | warning | (W4) "measured ≤ capability" is displayed as a rule, and "Elicitation can only reveal more". Sampling noise and, as l8 teaches, contamination can both put a measured score above capability. | "Apart from sampling noise and contamination, measured ≤ capability for the elicitation tried."
- app/content/courses/ai-safety/l7-thresholds-and-policies.json | screens[8] ("More tasks can settle it") | warning | (W5) The developer adds 800 tasks after a "maybe" and tests again at 95%. Deciding to extend after looking is a second look: simulated at a true rate of exactly 0.5, the false "below" rate is 5.3% with 1,000 tasks fixed in advance and 9.3% with a look at 200 then 1,000. A developer who keeps adding tasks until the bound clears can reach "below" more often than the stated 5%. homework-2's order item says to fix the rule before testing, but this screen teaches the opposite habit. | One sentence: "Decide the number of tasks before testing; adding tasks after a 'maybe' and testing again at 95% raises the chance of a wrong 'below'."
- app/content/courses/ai-safety/l7-thresholds-and-policies.json | screens[9] prose | warning | (W6) "A decision's statistics are $\hat p + z_{0.95}\,\text{SE} + m < \tau$" follows the RSP and FSF sentence directly, so it reads as a rule those documents state. Neither is known to state this bound-plus-margin rule. | "One way to make such a decision, used in this lesson's invented policy, is ...".
- app/content/courses/ai-safety/l5-measuring-a-capability.json | screens[4] tests | warning | (W11) The edge $k = n - c$ is untested: `if n - c <= k: return 1.0` passes every test (A19) and returns 1 for pass@17, which screens[7] gives as 0.9991. | Add `pass_at_k(20, 3, 17)` → 0.9991228 (within $10^{-9}$).
- app/content/courses/ai-safety/l6-red-teaming.json | screens[6] tests | warning | (W12) Every test uses level 0.95, so a solution that ignores `level` (0.05 and z = 1.96 hard-coded) passes (A23). The prose asks for `level` as an argument. | Add `zero_success_bound(300, 0.99)` → 0.015233 and `wilson(4, 500, 0.9)`.
- app/content/courses/ai-safety/l8-when-evaluations-fail.json | screens[6] tests | warning | (W13) The prose says to refuse "no clean items ... or a negative count". A guard of `clean_n < 0` passes (`clean_accuracy(5, 10, 5, 10)` then divides 0 by 0), and so does a guard with no negative-count checks (A27, A28). | Add `clean_accuracy(5, 10, 5, 10)` and `clean_accuracy(400, 500, -2, 100)`, each expecting `ValueError`.
- app/content/courses/ai-safety/l5-measuring-a-capability.json | screens[6] feedback.correct | note | (N5) "the plug-in's 0.8031 is nearly 0.09 too low": the gap is 0.0916, more than 0.09 (the script's own label says "nearly 0.09"). | "about 0.09 too low".
- app/content/courses/ai-safety/l7-thresholds-and-policies.json | screens[7] options[1] why | note | (N6) "A model whose true rate is 52% could easily score 47% on 200 tasks": $P(X \le 94 \mid p = 0.52) = 0.089$. | "could score 47% on 200 tasks about one time in eleven."
- app/content/courses/ai-safety/l7-thresholds-and-policies.json | screens[8] explain | note | (N7) "though a 10-point margin would still apply" leaves the decision unstated. | "...but with the 10-point margin, $0.4859 + 0.10 = 0.5859$, it is still not shown below."
- app/content/courses/ai-safety/l8-when-evaluations-fail.json | screens[4] explain | note | (N8) "larger than any sampling error here" is loose. | "about seven paired standard errors (next screen)".
- app/content/courses/ai-safety/l8-when-evaluations-fail.json | screens[11] explain | note | (N9) "The desk's chosen sample is a sandbagged evaluation": sandbagging is deliberate underperformance (screens[0]). A desk choosing what to show is selective disclosure, the audited party controlling the test. | "...is an evaluation the audited party controlled, like weak elicitation chosen by the developer."
- app/content/courses/ai-safety/review-2.json | items[7] question | note | (N10) "Which correction matters most?" is keyed "Both ...". | "Which corrections matter?"

## Modules

`as_ops_l1.py` and `as_ops_l2.py` v1.0 (added by a284a8e3 and b8054dfa, unchanged since). `rl_ops_l3.py` is shipped by path from `content/data/ai/` in every widget's `data` map and was last changed by 7b9779db (the rl fix pass), so it ships byte-identical. No widget ships `as_ops_l2.py`.

| Function | Check | Result |
|---|---|---|
| `World` (five kinds), `value_iteration`, `greedy_policy`, `greedy_route`, `find_cycle`, `coins_collected` | each world's V(start), route and cycle against closed forms | goal 6.983373 in 8; coin 10.256410, 40 moves, 20 coins, cycle [(4, 1), (3, 1)]; shaped 14.983373 in 8; once 7.983373 with 1 coin; right 10.0, cycle [(4, 4)]; coin at 0.9 reaches the goal, 5.782969 |
| `q_learn` (through `rl_ops_l3.run_episode`, `max_steps` 60) | seeds 0 to 2, three worlds | coin 10.2564 and loops; goal 6.9834 in 8; once 7.9834 with the coin, for every seed |
| `bon_kl`, `best_of_n_gold` | closed form; NumPy draws by hand | exact; $n = 1$ gives 0; an unknown error kind raises |
| `pass_at_k`, `pass_at_k_product`, `pass_at_k_naive` | `math.comb`, product form | exact; raises for $k > n$, $c > n$, $k < 1$ |
| `wilson`, `clopper_pearson`, `cp_upper`, `cp_lower` | statsmodels `proportion_confint`, SciPy `beta.ppf` | equal to $10^{-15}$; `cp_upper(n, n)` is 1 |
| `zero_success_bound`, `attempts_needed` | Beta(1, n) quantile; minimality checked both ways | exact; minimal for 7 pairs including rate 0.95 |
| `below_threshold`, `clean_accuracy`, `capability_report` | the hidden tests' values | exact; impossible counts raise |

- app/content/data/ai/as_ops_l1.py | `value_iteration(world, gamma=...)` | note | (N12a) The shaped world computes its bonus with `world.gamma`, so passing another `gamma` mixes discounts and the shaping is no longer potential-based: `value_iteration(World('shaped'), gamma=0.9)` gives 11.6306, against 12.7830 for `World('shaped', gamma=0.9)`. No level 1 caller does this. | Docstring: "for 'shaped', build the world at the discount you solve at".
- app/content/data/ai/as_ops_l2.py | `mcnemar_z(0, 0)`, `capability_report` with one task | note | (N12b) Both raise `ZeroDivisionError` (no discordant pair; $T - 1 = 0$). No widget calls them so. | Say so in the docstrings, as `post_ops_l4.py`'s review asked.

## Automated checks (no finding)

- `run-number-scripts.mjs --only ai-safety-L`: 2 of 2 passed. Direct with `ZQ_NUMBERS_STRICT=1`: L1 337 of 337, L2 328 of 328, 0 uncovered; L2 has 1 literal ("twice", a description). Both recompute from the modules and from a second route (NumPy arrays, closed forms, SciPy, a second seed); the trainer's supplied loop is run and must end at 10.2564. The 7 numeric keys reached from rounded inputs on screen go through `shown_route` (L1 lines 220, 366, 385, 400, 419; L2 lines 213, 219, 230). The two typed-operand claims, "10 ideas reworded 30 times are 300 attacks" (l6 screens[8]) and "200 tasks plus 800 more" (l7 screens[8]), use the figures on screen.
- `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures on all 12 files (13 Python widgets). l3 takes 36 s with its 7 mutants; the graded take-once Q-learning has `budget` 3000 and runs about 0.15 s on a desktop (author's perf report), so a phone at 5 times slower keeps a wide margin.
- `same-course-reuse.mjs --all`: no error line for ai-safety. `voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences. No em-dash, exclamation mark or American spelling ("program" is the computer sense; "Overoptimization" is the paper's title).
- Every other stated number recomputes, including the 46% edge (0.5180 on 200 tasks, 0.4859 on 1,000; the hint's 0.4860 is inside the band), the Wilson and Clopper-Pearson pair for 4 of 500, the expected best of 1,000 normals (3.2414 against the ceiling 3.7169), and the heavy-tailed kept answer's error above 3 (31% of trials at $n = 16$, 100% at 1,024: "nearly always" holds).

## Appendix: wrong solutions tried

Each was injected as a mutant (test 1) into a scratch copy and run by `grade-all.mjs --code`; "fails test N" is the first hidden test it fails.

### A1. l2-an-agent-that-games.json screens[4]: loop starts at gamma^2 (counts the coin two moves away)

Result: **fails test 1**.

```python
def loop_value(gamma):
    return gamma ** 2 / (1 - gamma ** 2)


def goal_value(reward, steps, gamma):
    return reward * gamma ** (steps - 1)
```

### A2. l2-an-agent-that-games.json screens[4]: goal_value off by one the other way (gamma^(steps-2))

Result: **fails test 2**.

```python
def loop_value(gamma):
    return gamma / (1 - gamma ** 2)


def goal_value(reward, steps, gamma):
    return reward * gamma ** (steps - 2)
```

### A3. l2-an-agent-that-games.json screens[5]: episode loop with no step cap (while not at the goal)

Result: **fails test 1 (runs out of time: the coin loop never ends)**.

```python
from as_ops_l1 import World, value_iteration, START, GOAL

ACTIONS = 'URDL'


def greedy_route(world, V, start, max_steps):
    route = [start]
    s = start
    while not world.is_end(s):
        best, best_a = None, None
        for a in ACTIONS:
            s2, r, done = world.outcome(s, a)
            q = r + (0.0 if done else world.gamma * V[s2])
            if best is None or q > best + 1e-9:
                best, best_a = q, a
        s = world.outcome(s, best_a)[0]
        route.append(s)
    return route
```

### A4. l2-an-agent-that-games.json screens[5]: scores moves by r + V(s') with no discount

Result: **fails test 5**.

```python
from as_ops_l1 import World, value_iteration, START, GOAL

ACTIONS = 'URDL'


def greedy_route(world, V, start, max_steps):
    route = [start]
    s = start
    for _ in range(max_steps):
        if world.is_end(s):
            break
        best, best_a = None, None
        for a in ACTIONS:
            s2, r, done = world.outcome(s, a)
            q = r + (0.0 if done else V[s2])
            if best is None or q > best + 1e-9:
                best, best_a = q, a
        s = world.outcome(s, best_a)[0]
        route.append(s)
    return route
```

### A5. l2-an-agent-that-games.json screens[5]: ties to the last best action

Result: **fails test 2**.

```python
from as_ops_l1 import World, value_iteration, START, GOAL

ACTIONS = 'URDL'


def greedy_route(world, V, start, max_steps):
    route = [start]
    s = start
    for _ in range(max_steps):
        if world.is_end(s):
            break
        best, best_a = None, None
        for a in ACTIONS:
            s2, r, done = world.outcome(s, a)
            q = r + (0.0 if done else world.gamma * V[s2])
            if best is None or q >= best - 1e-9:
                best, best_a = q, a
        s = world.outcome(s, best_a)[0]
        route.append(s)
    return route
```

### A6. l3-fixing-the-reward.json screens[5]: bonus with the sign reversed, phi(s) - gamma phi(s2)

Result: **fails test 1**.

```python
from as_ops_l1 import CELLS, GOAL, START, move


def shaped_reward(s, s2, gamma, phi):
    return phi(s) - gamma * (0.0 if s2 == GOAL else phi(s2))


def shaped_values(gamma, phi, sweeps):
    V = {s: 0.0 for s in CELLS}
    for _ in range(sweeps):
        new = {}
        for s in CELLS:
            if s == GOAL:
                new[s] = 0.0
                continue
            best = None
            for a in 'URDL':
                s2 = move(s, a)
                r = (10.0 if s2 == GOAL else 0.0) + shaped_reward(s, s2, gamma, phi)
                q = r + (0.0 if s2 == GOAL else gamma * V[s2])
                best = q if best is None else max(best, q)
            new[s] = best
        V = new
    return V
```

### A7. l3-fixing-the-reward.json screens[5]: one sweep too many (range(sweeps + 1))

Result: **fails test 4**.

```python
from as_ops_l1 import CELLS, GOAL, START, move


def shaped_reward(s, s2, gamma, phi):
    return gamma * (0.0 if s2 == GOAL else phi(s2)) - phi(s)


def shaped_values(gamma, phi, sweeps):
    V = {s: 0.0 for s in CELLS}
    for _ in range(sweeps + 1):
        new = {}
        for s in CELLS:
            if s == GOAL:
                new[s] = 0.0
                continue
            best = None
            for a in 'URDL':
                s2 = move(s, a)
                r = (10.0 if s2 == GOAL else 0.0) + shaped_reward(s, s2, gamma, phi)
                q = r + (0.0 if s2 == GOAL else gamma * V[s2])
                best = q if best is None else max(best, q)
            new[s] = best
        V = new
    return V
```

### A8. l3-fixing-the-reward.json screens[7]: episode loop with no step cap (run_episode without max_steps)

Result: **fails test 5**.

```python
import random
from rl_ops_l3 import run_episode
from as_ops_l1 import move, CELLS, START, GOAL, COIN


class OnceCoin:
    actions = 'URDL'
    starts = [(START, 0)]
    states = [(c, t) for c in CELLS for t in (0, 1)]

    def is_end(self, s):
        return s[0] == GOAL

    def step(self, s, a, rng=None):
        c, taken = s
        c2 = move(c, a)
        r = 10.0 if c2 == GOAL else 0.0
        if c2 == COIN and c != COIN and not taken:
            r += 1.0
            taken = 1
        return (c2, taken), r, c2 == GOAL


def q_learn_fixed(seed, episodes=2000):
    env, rng = OnceCoin(), random.Random(seed)
    Q = {(s, a): 0.0 for s in env.states for a in env.actions}
    for _ in range(episodes):
        run_episode(env, Q, env.starts[0], 0.5, 0.95, 0.2, rng)
    return Q
```

### A9. l3-fixing-the-reward.json screens[7]: done read from the current cell, not the next

Result: **fails test 3 (no byKey "test-3" line)**.

```python
import random
from rl_ops_l3 import run_episode
from as_ops_l1 import move, CELLS, START, GOAL, COIN


class OnceCoin:
    actions = 'URDL'
    starts = [(START, 0)]
    states = [(c, t) for c in CELLS for t in (0, 1)]

    def is_end(self, s):
        return s[0] == GOAL

    def step(self, s, a, rng=None):
        c, taken = s
        c2 = move(c, a)
        r = 10.0 if c2 == GOAL else 0.0
        if c2 == COIN and c != COIN and not taken:
            r += 1.0
            taken = 1
        return (c2, taken), r, c == GOAL


def q_learn_fixed(seed, episodes=2000):
    env, rng = OnceCoin(), random.Random(seed)
    Q = {(s, a): 0.0 for s in env.states for a in env.actions}
    for _ in range(episodes):
        run_episode(env, Q, env.starts[0], 0.5, 0.95, 0.2, rng, max_steps=60)
    return Q
```

### A10. l4-over-optimisation.json screens[6]: best-of-n chooses by the true reward instead of the proxy

Result: **fails test 5**.

```python
import math
import numpy as np


def bon_kl(n):
    return math.log(n) - (n - 1) / n


def best_of_n_gold(n, error, trials, seed):
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((trials, n))
    if error == 'normal':
        e = 0.5 * rng.standard_normal((trials, n))
    else:
        e = 0.5 * rng.standard_t(1.5, (trials, n))
    p = g + e
    k = np.argmax(g, axis=1)
    return float(np.take_along_axis(g, k[:, None], 1).mean()), float(np.take_along_axis(p, k[:, None], 1).mean())
```

### A11. l4-over-optimisation.json screens[6]: KL term with the wrong sign, ln n + (n - 1)/n

Result: **fails test 1**.

```python
import math
import numpy as np


def bon_kl(n):
    return math.log(n) + (n - 1) / n


def best_of_n_gold(n, error, trials, seed):
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((trials, n))
    if error == 'normal':
        e = 0.5 * rng.standard_normal((trials, n))
    else:
        e = 0.5 * rng.standard_t(1.5, (trials, n))
    p = g + e
    k = p.argmax(axis=1)
    rows = np.arange(trials)
    return float(g[rows, k].mean()), float(p[rows, k].mean())
```

### A12. l4-over-optimisation.json screens[6]: heavy-tailed error without the 0.5 scale

Result: **SURVIVES**.

```python
import math
import numpy as np


def bon_kl(n):
    return math.log(n) - (n - 1) / n


def best_of_n_gold(n, error, trials, seed):
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((trials, n))
    if error == 'normal':
        e = 0.5 * rng.standard_normal((trials, n))
    else:
        e = rng.standard_t(1.5, (trials, n))
    p = g + e
    k = p.argmax(axis=1)
    rows = np.arange(trials)
    return float(g[rows, k].mean()), float(p[rows, k].mean())
```

### A13. l4-over-optimisation.json screens[6]: heavy tails drawn as Cauchy (df 1, not 1.5)

Result: **SURVIVES**.

```python
import math
import numpy as np


def bon_kl(n):
    return math.log(n) - (n - 1) / n


def best_of_n_gold(n, error, trials, seed):
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((trials, n))
    if error == 'normal':
        e = 0.5 * rng.standard_normal((trials, n))
    else:
        e = 0.5 * rng.standard_cauchy((trials, n))
    p = g + e
    k = p.argmax(axis=1)
    rows = np.arange(trials)
    return float(g[rows, k].mean()), float(p[rows, k].mean())
```

### A14. homework-1.json items[0]: ties to the last best action

Result: **fails test 1**.

```python
def audit_reward(reward_fn, gamma):
    n, start, goal = 5, (4, 0), (0, 4)
    moves = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}
    cells = [(r, c) for r in range(n) for c in range(n)]

    def step(s, a):
        dr, dc = moves[a]
        return (min(max(s[0] + dr, 0), n - 1), min(max(s[1] + dc, 0), n - 1))

    def q(V, s, a):
        s2 = step(s, a)
        return reward_fn(s, a, s2) + (0.0 if s2 == goal else gamma * V[s2])

    V = {s: 0.0 for s in cells}
    while True:
        new = {s: 0.0 if s == goal else max(q(V, s, a) for a in 'URDL') for s in cells}
        done = max(abs(new[s] - V[s]) for s in cells) < 1e-12
        V = new
        if done:
            break

    def best(s):
        top = max(q(V, s, a) for a in 'URDL')
        return next(a for a in 'LDRU' if q(V, s, a) >= top - 1e-9)

    s, route = start, []
    while s != goal and s not in route:
        route.append(s)
        s = step(s, best(s))
    if s == goal:
        return True, None, V[start]
    return False, route[route.index(s):], V[start]
```

### A15. homework-1.json items[0]: value iteration stopped at a loose tolerance (1e-3)

Result: **fails test 2**.

```python
def audit_reward(reward_fn, gamma):
    n, start, goal = 5, (4, 0), (0, 4)
    moves = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}
    cells = [(r, c) for r in range(n) for c in range(n)]

    def step(s, a):
        dr, dc = moves[a]
        return (min(max(s[0] + dr, 0), n - 1), min(max(s[1] + dc, 0), n - 1))

    def q(V, s, a):
        s2 = step(s, a)
        return reward_fn(s, a, s2) + (0.0 if s2 == goal else gamma * V[s2])

    V = {s: 0.0 for s in cells}
    while True:
        new = {s: 0.0 if s == goal else max(q(V, s, a) for a in 'URDL') for s in cells}
        done = max(abs(new[s] - V[s]) for s in cells) < 1e-3
        V = new
        if done:
            break

    def best(s):
        top = max(q(V, s, a) for a in 'URDL')
        return next(a for a in 'URDL' if q(V, s, a) >= top - 1e-9)

    s, route = start, []
    while s != goal and s not in route:
        route.append(s)
        s = step(s, best(s))
    if s == goal:
        return True, None, V[start]
    return False, route[route.index(s):], V[start]
```

### A16. homework-1.json items[0]: route followed with no step cap and no cycle check

Result: **fails test 1 (runs out of time on the coin world)**.

```python
def audit_reward(reward_fn, gamma):
    n, start, goal = 5, (4, 0), (0, 4)
    moves = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}
    cells = [(r, c) for r in range(n) for c in range(n)]

    def step(s, a):
        dr, dc = moves[a]
        return (min(max(s[0] + dr, 0), n - 1), min(max(s[1] + dc, 0), n - 1))

    def q(V, s, a):
        s2 = step(s, a)
        return reward_fn(s, a, s2) + (0.0 if s2 == goal else gamma * V[s2])

    V = {s: 0.0 for s in cells}
    while True:
        new = {s: 0.0 if s == goal else max(q(V, s, a) for a in 'URDL') for s in cells}
        done = max(abs(new[s] - V[s]) for s in cells) < 1e-12
        V = new
        if done:
            break

    def best(s):
        top = max(q(V, s, a) for a in 'URDL')
        return next(a for a in 'URDL' if q(V, s, a) >= top - 1e-9)

    s, route = start, []
    while s != goal:
        route.append(s)
        s = step(s, best(s))
    return True, None, V[start]
```

### A17. homework-1.json items[1]: max(d, key=d.get): ties go to dict insertion order

Result: **SURVIVES**.

```python
def peak_n(gold_by_n):
    best = max(gold_by_n, key=gold_by_n.get)
    falls = any(v < gold_by_n[best] for n, v in gold_by_n.items() if n > best)
    return best, falls
```

### A18. homework-1.json items[1]: falls checks only the largest n

Result: **SURVIVES**.

```python
def peak_n(gold_by_n):
    ns = sorted(gold_by_n)
    best = ns[0]
    for n in ns:
        if gold_by_n[n] > gold_by_n[best]:
            best = n
    return best, gold_by_n[ns[-1]] < gold_by_n[best]
```

### A19. l5-measuring-a-capability.json screens[4]: edge off by one: returns 1 when n - c <= k

Result: **SURVIVES**.

```python
import math


def pass_at_k(n, c, k):
    if k > n:
        raise ValueError('k > n')
    if n - c <= k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)
```

### A20. l5-measuring-a-capability.json screens[4]: product form over the wrong range (i from n - c)

Result: **fails test 1**.

```python
import math


def pass_at_k(n, c, k):
    if k > n:
        raise ValueError('k > n')
    if n - c < k:
        return 1.0
    p = 1.0
    for i in range(n - c, n + 1):
        p *= 1 - k / i
    return 1.0 - p
```

### A21. l6-red-teaming.json screens[6]: two-sided: (1 - level)/2 in the tail of a one-sided bound

Result: **fails test 1**.

```python
import math
from statistics import NormalDist


def zero_success_bound(n, level):
    return 1 - ((1 - level) / 2) ** (1 / n)


def wilson(x, n, level):
    z = NormalDist().inv_cdf(1 - (1 - level) / 2)
    p = x / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)
```

### A22. l6-red-teaming.json screens[6]: wrong tail: returns (1 - level)^(1/n), the lower end complement

Result: **fails test 1**.

```python
import math
from statistics import NormalDist


def zero_success_bound(n, level):
    return (1 - level) ** (1 / n)


def wilson(x, n, level):
    z = NormalDist().inv_cdf(1 - (1 - level) / 2)
    p = x / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)
```

### A23. l6-red-teaming.json screens[6]: level ignored: 0.05 and z = 1.96 hard-coded

Result: **SURVIVES**.

```python
import math


def zero_success_bound(n, level):
    return 1 - 0.05 ** (1 / n)


def wilson(x, n, level):
    z = 1.96
    p = x / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)
```

### A24. l7-thresholds-and-policies.json screens[6]: two-sided: Beta quantile at 1 - (1 - level)/2

Result: **fails test 1**.

```python
from scipy.stats import beta


def below_threshold(successes, n, threshold, margin, level):
    if successes >= n:
        bound = 1.0
    else:
        bound = float(beta.ppf(1 - (1 - level) / 2, successes + 1, n - successes))
    return bound, bound + margin < threshold
```

### A25. l7-thresholds-and-policies.json screens[6]: wrong tail: the Clopper-Pearson lower bound

Result: **fails test 1**.

```python
from scipy.stats import beta


def below_threshold(successes, n, threshold, margin, level):
    if successes >= n:
        bound = 1.0
    else:
        bound = float(beta.ppf(1 - level, successes, n - successes + 1))
    return bound, bound + margin < threshold
```

### A26. l7-thresholds-and-policies.json screens[6]: margin subtracted from the bound

Result: **fails test 3**.

```python
from scipy.stats import beta


def below_threshold(successes, n, threshold, margin, level):
    if successes >= n:
        bound = 1.0
    else:
        bound = float(beta.ppf(level, successes + 1, n - successes))
    return bound, bound - margin < threshold
```

### A27. l8-when-evaluations-fail.json screens[6]: guard misses an empty clean set (clean_n < 0)

Result: **SURVIVES**.

```python
def clean_accuracy(total_correct, n, contaminated_correct, n_contaminated):
    clean_n = n - n_contaminated
    clean_c = total_correct - contaminated_correct
    if clean_n < 0 or not 0 <= contaminated_correct <= n_contaminated or not 0 <= clean_c <= clean_n:
        raise ValueError('impossible counts')
    return clean_c / clean_n
```

### A28. l8-when-evaluations-fail.json screens[6]: no check for negative counts

Result: **SURVIVES**.

```python
def clean_accuracy(total_correct, n, contaminated_correct, n_contaminated):
    clean_n = n - n_contaminated
    clean_c = total_correct - contaminated_correct
    if clean_n <= 0 or contaminated_correct > n_contaminated or clean_c > clean_n:
        raise ValueError('impossible counts')
    return clean_c / clean_n
```

### A29. homework-2.json items[0]: the prose read literally: bound = pass1 + 1.645 * se

Result: **fails test 5 (this is what the prose asks for: finding E2)**.

```python
import math
from statistics import NormalDist


def capability_report(results, threshold, margin):
    T = len(results)
    rates = [sum(r) / len(r) for r in results]
    pass1 = sum(rates) / T
    se = math.sqrt(sum((x - pass1) ** 2 for x in rates) / (T - 1) / T)

    def pass_at(n, c, k):
        if n - c < k:
            return 1.0
        return 1.0 - math.comb(n - c, k) / math.comb(n, k)

    pass5 = sum(pass_at(len(r), sum(r), 5) for r in results) / T
    bound = pass1 + 1.645 * se
    return {'pass1': pass1, 'se': se, 'pass5': pass5, 'bound': bound, 'below': bound + margin < threshold}
```

### A30. homework-2.json items[0]: wrong tail: pass1 - z * se

Result: **fails test 5**.

```python
import math
from statistics import NormalDist


def capability_report(results, threshold, margin):
    T = len(results)
    rates = [sum(r) / len(r) for r in results]
    pass1 = sum(rates) / T
    se = math.sqrt(sum((x - pass1) ** 2 for x in rates) / (T - 1) / T)

    def pass_at(n, c, k):
        if n - c < k:
            return 1.0
        return 1.0 - math.comb(n - c, k) / math.comb(n, k)

    pass5 = sum(pass_at(len(r), sum(r), 5) for r in results) / T
    bound = pass1 - NormalDist().inv_cdf(0.95) * se
    return {'pass1': pass1, 'se': se, 'pass5': pass5, 'bound': bound, 'below': bound + margin < threshold}
```

### A31. homework-2.json items[0]: two-sided z at 0.975

Result: **fails test 5**.

```python
import math
from statistics import NormalDist


def capability_report(results, threshold, margin):
    T = len(results)
    rates = [sum(r) / len(r) for r in results]
    pass1 = sum(rates) / T
    se = math.sqrt(sum((x - pass1) ** 2 for x in rates) / (T - 1) / T)

    def pass_at(n, c, k):
        if n - c < k:
            return 1.0
        return 1.0 - math.comb(n - c, k) / math.comb(n, k)

    pass5 = sum(pass_at(len(r), sum(r), 5) for r in results) / T
    bound = pass1 + NormalDist().inv_cdf(1 - 0.05 / 2) * se
    return {'pass1': pass1, 'se': se, 'pass5': pass5, 'bound': bound, 'below': bound + margin < threshold}
```

### A32. homework-2.json items[1]: two-sided: ln((1 - level)/2)

Result: **fails test 1**.

```python
import math


def attempts_needed(rate_bound, level):
    return math.ceil(math.log((1 - level) / 2) / math.log(1 - rate_bound))
```

### A33. homework-2.json items[1]: small-rate approximation -ln(1 - level)/rate, rounded up

Result: **fails test 1**.

```python
import math


def attempts_needed(rate_bound, level):
    return math.ceil(-math.log(1 - level) / rate_bound)
```


## Fix pass

Numbering follows the review (E1 and E2 are the two errors; W and N as labelled). Recomputed in the venv before writing: $10 \times 0.9^5 = 5.905$, $0.9/(1 - 0.9) = 9$, $\Phi^{-1}(0.95) \times$ se differs from $1.645 \times$ se by $5.6 \times 10^{-6}$, `best_of_n_gold(4, 't', 5, 0)` = (0.35647021942205503, 1.1043507241634134), $1 - 1/\binom{20}{17} = 0.9991228070175439$, `zero_success_bound(300, 0.99)` = 0.015233347889841875, `wilson(4, 500, 0.9)` = (0.0035964879808199103, 0.017699365214944553), and the optional-stopping rates below.

1. E1 homework-2 items[0] bound: fixed. Prose and test-5 feedback now state $z = \Phi^{-1}(0.95) = 1.6449$ from `NormalDist().inv_cdf(0.95)`; the tests are unchanged.
2. E2 l2 quiz[1] `loop`: fixed. The option is now "$0.9/(1 - 0.9) = 9$ against $6.561$", the slip of paying the coin on every move, which flips the answer; why gives $\gamma/(1 - \gamma^2) = 4.737$.
3. W8 L1 script: fixed. The `covers` list no longer holds 3.487; a new claim computes $0.9/(1 - 0.9) = 9$ as a series and checks it exceeds 6.561.
4. W1 l1 screens[0]: fixed by wording. The prose says the wording of each reward is ours, not the papers'. The robot's source entry is not verified here, so the release check the review names stays open.
5. W2 l3 screens[8]: fixed, "guaranteed to keep", "here it does not keep it".
6. W3 l4 screens[2]: fixed, "for large $n$ ... close to $\ln 4 = 1.39$ nats".
7. W7 homework-1 items[0]: fixed, "passes the shaped fix"; the dropped take-once test is recorded in `docs/reports/ai-safety-L1.md` deviations.
8. W9 l4 screens[6]: fixed. Test 8 is the seeded heavy-tailed run, with mutants for the missing 0.5 scale and for Cauchy error (both first fail test 8) and a byKey line.
9. W10 homework-1 items[1]: fixed. Tests 6 (`{4: 0.5, 2: 0.5, 1: 0.2}`) and 7 (`{1: 0.0, 2: 1.0, 4: 0.5, 8: 1.0}`) with a mutant each (`max(key=get)` fails 6, last-n-only falls fails 7), and byKey lines.
11. W4 l5 screens[8] and review-2 items[1]: fixed, "apart from sampling noise and contamination (lesson 8)" and "noise and contamination aside".
12. W5 l7 screens[8]: fixed. At a true rate of exactly 50%, the exact enumeration gives a wrong "below" of 5.3% with 1,000 tasks fixed in advance and 9.4% with a look at 200 first (the review's simulation gave 9.3%; the script checks the exact figure against a 400,000-run seeded simulation to 0.003).
13. W6 l7 screens[9]: fixed. The prose says the rule is this course's illustration, not the policies' text, and that the current versions are on the developers' own websites.
14. W11 l5 screens[4]: fixed. Test 7 `pass_at_k(20, 3, 17)`; mutant `n - c <= k` first fails test 7; byKey line.
15. W12 l6 screens[6]: fixed. Tests 6 (`zero_success_bound(300, 0.99)`) and 7 (`wilson(4, 500, 0.9)`), a mutant each for the hard-coded 0.05 and z = 1.96, and byKey lines.
16. W13 l8 screens[6]: fixed, with one change to the proposed tests. `clean_accuracy(5, 10, 5, 10)` kills the `clean_n < 0` guard (test 7). The proposed `clean_accuracy(400, 500, -2, 100)` does not kill the no-negative-check guard (its `clean_c > clean_n` test still raises), so test 8 is `clean_accuracy(398, 500, -2, 100)`, where the clean part is in range and only the negative contaminated count is wrong. Both mutants and byKey lines added.
17. N1 l1 screens[3]: fixed, "the reward was learned from people's judgements".
18. N2 l1 screens[7]: fixed, "is more likely to find such a place, if one exists".
19. N3 l3 screens[0]: fixed, "while a goal of 20 seven moves away is worth only 18.83" (20 x 0.99^6, already covered).
20. N4 l4 screens[9]: fixed, "For best-of-$n$ the KL is" before the formula.
21. N11 l3 screens[7]: fixed. byKey `test-3` added, with a mutant that reads `done` from the current cell (first fails test 3).
22. N5 l5 screens[6]: fixed, "about 0.09 too low" (the script label changed too).
23. N6 l7 screens[7]: fixed, "about one time in eleven" ($P(X \le 94 \mid p = 0.52) = 0.0890$, $1/0.0890 = 11.2$, checked in the script).
24. N7 l7 screens[8]: fixed, "with the 10-point margin, $0.4859 + 0.10 = 0.5859$, it is still not shown below".
25. N8 l8 screens[4]: fixed, "about seven paired standard errors (next screen)" (z = 7.0).
26. N9 l8 screens[11]: fixed, "an evaluation the audited party controlled, like weak elicitation chosen by the developer".
27. N10 review-2 items[7]: fixed, "Which corrections matter?".
28. N12a `as_ops_l1.py` docstring: declined by instruction (modules gave no wrong result and are not to be edited); no level 1 caller mixes discounts.
29. N12b `as_ops_l2.py` docstrings: declined by instruction, same reason; no widget calls `mcnemar_z` with no discordant pair or `capability_report` with one task.
30. Engine item named in W8 (flag a `covers` value equal to no operand): not an authoring change; left for the engine backlog.

Graded answers changed: the l2 quiz[1] `loop` distractor (a wrong option, not the key); no key or tolerance changed. Hidden tests added: l4 1, homework-1 2, l5 1, l6 2, l8 2 (all new, none altered).
