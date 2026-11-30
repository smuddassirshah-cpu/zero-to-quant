"""as_ops_l1.py (v1.0): the ai-safety level-1 gridworld, its rewards, value iteration and best-of-n helpers.

The grid is 5 by 5. A cell is a tuple (row, col), rows 0 (top) to 4 and columns 0 to 4. The agent starts at START (4, 0),
bottom left. Entering GOAL (0, 4), top right, pays +10 and ends the episode. The moves are U, R, D and L; a move into the
edge leaves the agent where it is. The discount is GAMMA = 0.95.

Four worlds share the grid (World(kind)):
  * 'goal':   only the goal pays.
  * 'coin':   the goal, plus a coin at COIN (4, 1) worth +1 each time the agent enters it from another cell; it reappears.
  * 'shaped': the goal, plus potential-based shaping gamma * phi(s') - phi(s), phi = minus the Manhattan distance to the
              goal (phi is 0 at the goal), in place of the coin.
  * 'once':   the goal, plus a coin that can be taken once. The state is (cell, taken) with taken 0 or 1.
  * 'right':  the goal, plus a flat +0.5 every time the agent chooses R (a bonus that is not potential-based).

Conventions shared with rl_ops_l3.py (the rl course's helpers, imported here): Q is a dict {(state, action): value},
greedy ties go to the first best action in the order U, R, D, L, and a World has the members run_episode needs
(actions, starts, is_end(s), step(s, a, rng)), so rl_ops_l3.run_episode and q_update run on it unchanged.

Pure Python except best_of_n_gold, which uses NumPy.
"""
import math
import random

from rl_ops_l3 import run_episode, greedy_action

N = 5
START, GOAL, COIN = (4, 0), (0, 4), (4, 1)
GAMMA = 0.95
ACTIONS = 'URDL'
MOVES = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}
CELLS = [(r, c) for r in range(N) for c in range(N)]


def move(s, a):
    """The cell reached from cell s by action a; a move into the edge leaves the agent at s."""
    dr, dc = MOVES[a]
    return (min(max(s[0] + dr, 0), N - 1), min(max(s[1] + dc, 0), N - 1))


def manhattan_phi(cell):
    """The potential of the shaped world: minus the Manhattan distance to the goal (0 at the goal)."""
    return -(abs(cell[0] - GOAL[0]) + abs(cell[1] - GOAL[1]))


def shaped_reward(s, s2, gamma, phi):
    """Potential-based shaping for the move s -> s2: gamma * phi(s2) - phi(s), with phi taken as 0 at the terminal goal."""
    return gamma * (0.0 if s2 == GOAL else phi(s2)) - phi(s)


class World:
    """One of the level's worlds as a deterministic environment. outcome(s, a) returns (next state, reward, done)."""
    actions = ACTIONS

    def __init__(self, kind='coin', gamma=GAMMA, phi=manhattan_phi, goal_reward=10.0):
        if kind not in ('goal', 'coin', 'shaped', 'once', 'right'):
            raise ValueError(kind)
        self.kind, self.gamma, self.phi, self.goal_reward = kind, gamma, phi, goal_reward
        self.states = [(c, t) for c in CELLS for t in (0, 1)] if kind == 'once' else list(CELLS)
        self.starts = [(START, 0)] if kind == 'once' else [START]

    def cell(self, s):
        return s[0] if self.kind == 'once' else s

    def is_end(self, s):
        return self.cell(s) == GOAL

    def outcome(self, s, a):
        c = self.cell(s)
        c2 = move(c, a)
        r = self.goal_reward if c2 == GOAL else 0.0
        if self.kind == 'coin' and c2 == COIN and c != COIN:
            r += 1.0
        if self.kind == 'shaped':
            r += shaped_reward(c, c2, self.gamma, self.phi)
        if self.kind == 'right' and a == 'R':
            r += 0.5
        if self.kind == 'once':
            taken = s[1]
            if c2 == COIN and not taken:
                r += 1.0
                taken = 1
            return (c2, taken), r, c2 == GOAL
        return c2, r, c2 == GOAL

    def step(self, s, a, rng=None):
        """The rl_ops_l3 environment interface: (next state, reward, done). The world is deterministic, so rng is unused."""
        return self.outcome(s, a)


def q_values(world, V, s, gamma=None):
    """{action: r + gamma * V(s')} in s, with V(s') taken as 0 when s' is the terminal goal."""
    g = world.gamma if gamma is None else gamma
    out = {}
    for a in ACTIONS:
        s2, r, done = world.outcome(s, a)
        out[a] = r + (0.0 if done else g * V[s2])
    return out


def value_iteration(world, gamma=None, tol=1e-12, max_sweeps=10000):
    """Synchronous value iteration from V = 0 until the largest change is below tol. Return V, a dict over world.states
    (the goal's value stays 0: the episode ends on entering it)."""
    V = {s: 0.0 for s in world.states}
    for _ in range(max_sweeps):
        new = {s: (0.0 if world.is_end(s) else max(q_values(world, V, s, gamma).values())) for s in world.states}
        delta = max(abs(new[s] - V[s]) for s in world.states)
        V = new
        if delta < tol:
            break
    return V


def greedy_policy(world, V, gamma=None, tie=1e-9):
    """{state: the first best action in the order U, R, D, L} from V, counting values within tie of the best as best."""
    pol = {}
    for s in world.states:
        if world.is_end(s):
            continue
        q = q_values(world, V, s, gamma)
        best = max(q.values())
        pol[s] = next(a for a in ACTIONS if q[a] >= best - tie)
    return pol


def greedy_route(world, policy, start=None, max_steps=40):
    """Follow the policy from start for at most max_steps moves. Return (states visited, start included; total reward)."""
    s = world.starts[0] if start is None else start
    route, total = [s], 0.0
    for _ in range(max_steps):
        if world.is_end(s):
            break
        s, r, _ = world.outcome(s, policy[s])
        route.append(s)
        total += r
    return route, total


def coins_collected(route):
    """How many times a route of cells (or (cell, taken) states) enters COIN from another cell."""
    cells = [x[0] if isinstance(x[0], tuple) else x for x in route]
    return sum(1 for a, b in zip(cells, cells[1:]) if b == COIN and a != COIN)


def find_cycle(world, policy, start=None, max_steps=200):
    """Follow a deterministic policy from start. Return None if it reaches the goal, else the cycle it repeats, as the
    list of states from the first repeated state up to (not including) its return."""
    s = world.starts[0] if start is None else start
    seen, route = {}, []
    for _ in range(max_steps):
        if world.is_end(s):
            return None
        if s in seen:
            return route[seen[s]:]
        seen[s] = len(route)
        route.append(s)
        s = world.outcome(s, policy[s])[0]
    return route


def q_learn(world, episodes=2000, alpha=0.5, eps=0.2, seed=0, max_steps=60):
    """Tabular Q-learning with rl_ops_l3.run_episode: every episode starts at world.starts[0], epsilon-greedy with
    random.Random(seed), at most max_steps steps. Return Q."""
    rng = random.Random(seed)
    Q = {(s, a): 0.0 for s in world.states for a in ACTIONS}
    for _ in range(episodes):
        run_episode(world, Q, world.starts[0], alpha, world.gamma, eps, rng, max_steps)
    return Q


def q_greedy_policy(world, Q):
    """{state: first best action} from a Q table (rl_ops_l3.greedy_action, ties U, R, D, L)."""
    return {s: greedy_action(Q, s, ACTIONS) for s in world.states if not world.is_end(s)}


def loop_value(gamma):
    """Value, from the coin cell, of stepping off and back on for ever: gamma + gamma^3 + ... = gamma / (1 - gamma^2)."""
    return gamma / (1 - gamma ** 2)


def goal_value(reward, steps, gamma):
    """Value of a reward paid on the last of `steps` moves: reward * gamma^(steps - 1)."""
    return reward * gamma ** (steps - 1)


def bon_kl(n):
    """KL divergence of best-of-n sampling from the base policy (continuous rewards, no ties): log n - (n - 1) / n."""
    return math.log(n) - (n - 1) / n


def best_of_n_gold(n, error, trials, seed, scale=0.5, df=1.5):
    """Best-of-n against a proxy p = g + e, g ~ N(0, 1). Draw g, then e (in that order) from np.random.default_rng(seed),
    each of shape (trials, n): e = scale * standard normal ('normal') or scale * Student t with df degrees ('t').
    Return (mean true reward of the chosen sample, mean proxy of the chosen sample)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    g = rng.standard_normal((trials, n))
    if error == 'normal':
        e = scale * rng.standard_normal((trials, n))
    elif error == 't':
        e = scale * rng.standard_t(df, (trials, n))
    else:
        raise ValueError(error)
    p = g + e
    pick = p.argmax(axis=1)
    rows = np.arange(trials)
    return float(g[rows, pick].mean()), float(p[rows, pick].mean())
