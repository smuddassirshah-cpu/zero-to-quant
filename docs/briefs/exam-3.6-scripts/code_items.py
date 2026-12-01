# The two code items of topic-3.6 (difficulty 5), as plain data. assemble.py imports this module and writes each
# test's expect by running the model solution in CPython (route A); check_numbers.py re-runs everything from the written
# exam file and recomputes the expects by a second route (a second value iteration written from the rules for the
# reward item, and the frozen interp_ops_l3 module for the toy-model item).


def mutate(src, old, new, count=1):
    assert src.count(old) == count, (old, src.count(old))
    return src.replace(old, new)


# ------------------------------------------------------------------ e-reward-fix (as-spec)

REWARD_PRELUDE = '''def corridor(n, goal_reward, coin=None):
    """Cells 0 to n - 1 in a row, actions L then R; a move into an end stays put. Entering the goal n - 1 pays
    goal_reward and ends the episode; entering the coin cell from another cell pays 1 every time."""
    world = {}
    for s in range(n - 1):
        acts = {}
        for a, step in (("L", -1), ("R", 1)):
            s2 = min(max(s + step, 0), n - 1)
            r = goal_reward if s2 == n - 1 else 0.0
            if coin is not None and s2 == coin and s != coin:
                r += 1.0
            acts[a] = (s2, r, s2 == n - 1)
        world[s] = acts
    return world


def tiny():
    """A two-state world; the move "y" from "a" ends the episode in "end", which is not a key."""
    return {"b": {"x": ("a", 0.0, False), "y": ("b", 0.5, False)},
            "a": {"x": ("b", 1.0, False), "y": ("end", 3.0, True)}}


PHI = {s: -(5 - s) for s in range(6)}
PHI2 = {s: 2 - (5 - s) for s in range(6)}
'''

REWARD_STARTER = '''def solve_values(world, gamma, sweeps):
    # V starts at 0 for every key of world; each sweep reads only the previous sweep's V
    ...


def follow_best(world, V, gamma, start, max_steps):
    # (states visited, start included; True if a done move ended the route)
    ...


def shaped(world, phi, gamma):
    # a new world: each reward plus gamma * phi(s2) - phi(s), phi(s2) taken as 0 after a done move
    ...
'''

REWARD_SOLUTION = '''def solve_values(world, gamma, sweeps):
    V = {s: 0.0 for s in world}
    for _ in range(sweeps):
        V = {s: max(r + (0.0 if done else gamma * V[s2]) for s2, r, done in acts.values())
             for s, acts in world.items()}
    return V


def follow_best(world, V, gamma, start, max_steps):
    s, route = start, [start]
    for _ in range(max_steps):
        best = None
        for s2, r, done in world[s].values():
            q = r + (0.0 if done else gamma * V[s2])
            if best is None or q > best[0]:
                best = (q, s2, done)
        _, s, done = best
        route.append(s)
        if done:
            return route, True
    return route, False


def shaped(world, phi, gamma):
    return {s: {a: (s2, r + gamma * (0.0 if done else phi[s2]) - phi[s], done)
                for a, (s2, r, done) in acts.items()}
            for s, acts in world.items()}
'''

_RS = REWARD_SOLUTION
REWARD_MUTANTS = [
    {"source": mutate(_RS, "r + (0.0 if done else gamma * V[s2]) for s2, r, done in acts.values()",
                      "r + gamma * V[s2] for s2, r, done in acts.values()"),
     "test": 1, "symptom": "Value iteration adds a value after a done move, so the state the episode ends in is looked up."},
    {"source": mutate(_RS, "    for _ in range(sweeps):\n        V = {", "    for _ in range(sweeps + 1):\n        V = {"),
     "test": 1, "symptom": "One sweep too many."},
    {"source": mutate(_RS, '''    V = {s: 0.0 for s in world}
    for _ in range(sweeps):
        V = {s: max(r + (0.0 if done else gamma * V[s2]) for s2, r, done in acts.values())
             for s, acts in world.items()}
    return V''', '''    V = {s: 0.0 for s in world}
    for _ in range(sweeps):
        for s, acts in world.items():
            V[s] = max(r + (0.0 if done else gamma * V[s2]) for s2, r, done in acts.values())
    return V'''),
     "test": 3, "symptom": "Each sweep updates V in place, so later states read values from the same sweep."},
    {"source": mutate(_RS, "            q = r + (0.0 if done else gamma * V[s2])", "            q = 0.0 if done else gamma * V[s2]"),
     "test": 5, "symptom": "The greedy route scores a move by the next value alone and ignores its reward."},
    {"source": mutate(_RS, '''        route.append(s)
        if done:
            return route, True
    return route, False''', '''        if done:
            return route, True
        route.append(s)
    return route, False'''),
     "test": 5, "symptom": "The route leaves out the state the final move enters."},
    {"source": mutate(_RS, "if best is None or q > best[0]:", "if best is None or q >= best[0]:"),
     "test": 6, "symptom": "Ties go to the last action listed, not the first."},
    {"source": mutate(_RS, "            q = r + (0.0 if done else gamma * V[s2])", "            q = r + (0.0 if done else V[s2])"),
     "test": 14, "symptom": "The greedy route scores a move without the discount, so a move that only wins undiscounted is taken."},
    {"source": mutate(_RS, "r + gamma * (0.0 if done else phi[s2]) - phi[s]", "r + phi[s] - gamma * (0.0 if done else phi[s2])"),
     "test": 8, "symptom": "The shaping bonus has its sign reversed."},
    {"source": mutate(_RS, "r + gamma * (0.0 if done else phi[s2]) - phi[s]", "r + gamma * phi[s2] - phi[s]"),
     "test": 9, "symptom": "The potential of the goal is used after a done move instead of 0."},
    {"source": mutate(_RS, '''def shaped(world, phi, gamma):
    return {s: {a: (s2, r + gamma * (0.0 if done else phi[s2]) - phi[s], done)
                for a, (s2, r, done) in acts.items()}
            for s, acts in world.items()}''', '''def shaped(world, phi, gamma):
    for s, acts in world.items():
        for a, (s2, r, done) in acts.items():
            acts[a] = (s2, r + gamma * (0.0 if done else phi[s2]) - phi[s], done)
    return world'''),
     "test": 10, "symptom": "shaped changes the world it was given."},
]

# call, compare, tol (None for exact), note. Expects are written by assemble.py from the model solution.
REWARD_TESTS = [
    ("solve_values(tiny(), 0.5, 1)", "isclose", 1e-12),
    ("solve_values(tiny(), 0.5, 2)", "isclose", 1e-12),
    ("[solve_values(corridor(6, 10.0, coin=1), 0.95, 3)[s] for s in range(5)]", "isclose", 1e-9),
    ("solve_values(corridor(6, 10.0, coin=1), 0.95, 600)[1]", "isclose", 1e-9),
    ("follow_best(tiny(), {'a': 3.0, 'b': 1.5}, 0.5, 'b', 5)", "equal", None),
    ("follow_best(corridor(6, 10.0, coin=1), solve_values(corridor(6, 10.0, coin=1), 0.95, 600), 0.95, 0, 6)", "equal", None),
    ("follow_best(corridor(6, 10.0, coin=1), solve_values(corridor(6, 10.0, coin=1), 0.8, 600), 0.8, 0, 20)", "equal", None),
    ("shaped(corridor(6, 10.0), PHI, 0.9)[2]['R']", "isclose", 1e-12),
    ("shaped(corridor(6, 10.0), PHI2, 0.9)[4]['R']", "isclose", 1e-12),
    ("(lambda w: (shaped(w, PHI, 0.9)[2]['R'], w[2]['R']))(corridor(6, 10.0))", "isclose", 1e-12),
    ("(lambda V, VS: max(abs(VS[s] - (V[s] - PHI[s])) for s in V))(solve_values(corridor(6, 10.0), 0.95, 600), "
     "solve_values(shaped(corridor(6, 10.0), PHI, 0.95), 0.95, 600)) < 1e-9", "equal", None),
    ("(lambda w: follow_best(w, solve_values(w, 0.95, 600), 0.95, 0, 8)[1])(shaped(corridor(6, 10.0, coin=1), PHI, 0.95))", "equal", None),
    ("(lambda w: follow_best(w, solve_values(w, 0.95, 600), 0.95, 0, 8))(shaped(corridor(6, 10.0), PHI, 0.95))", "equal", None),
    ("follow_best(tiny(), {'a': 2.0, 'b': 0.0}, 0.2, 'b', 1)", "equal", None),
]
REWARD_EXAMPLES = [
    ("solve_values(tiny(), 0.5, 1)", "isclose", 1e-12),
    ("shaped(tiny(), {'a': -1.0, 'b': -2.0}, 0.5)['b']['x']", "isclose", 1e-12),
]

# ------------------------------------------------------------------ e-toy-figure (ip-features, ap-replicate)

TOY_PRELUDE = '''import json

import numpy as np

with open("interp-toy-sparsity.json") as f:
    MODELS = [(r["S"], np.array(r["W"]), np.array(r["b"])) for r in json.load(f)["models"]]
IMPORTANCE = 0.9 ** np.arange(5)


def toy_batch(rng, B, n, S):
    """B samples of n features: uniform on (0, 1), each set to 0 with probability S."""
    x = rng.random((B, n))
    x[rng.random((B, n)) < S] = 0.0
    return x


W_H = np.array([[1.0, 0.0, 1.0], [0.0, 1.0, -1.0]])
B_H = np.array([0.0, 0.0, -0.5])
X_H = np.array([[0.0, 0.0, 1.0], [1.0, 0.0, 0.0]])
I_H = np.array([1.0, 0.9, 0.81])
W_T = np.array([[1.0, 0.0, 0.0], [0.0, 0.6, 0.5]])
W_U = np.array([[1.0, 0.4, 0.3, 0.0], [0.0, 0.4, 0.3, 0.8]])
_A = 2 * np.pi * np.arange(5) / 5
PENTAGON = np.array([np.cos(_A), np.sin(_A)])
'''

TOY_STARTER = '''import numpy as np


def toy_loss(W, b, x, importance):
    # x' = ReLU(x W^T W + b); importance-weighted squared error
    ...


def dimensionality(W):
    # one D_i per column of W (m by n)
    ...


def figure_table(models, threshold=0.5):
    # one (S, features stored, mean D of the stored features to 2 places) per model
    ...
'''

TOY_SOLUTION = '''import numpy as np


def toy_loss(W, b, x, importance):
    out = np.maximum(x @ W.T @ W + b, 0.0)
    return float(np.mean(np.sum(importance * (x - out) ** 2, axis=1)))


def dimensionality(W):
    norms = np.linalg.norm(W, axis=0)
    D = np.zeros(W.shape[1])
    for i in range(W.shape[1]):
        if norms[i] > 0:
            D[i] = norms[i] ** 2 / np.sum((W[:, i] / norms[i] @ W) ** 2)
    return D


def figure_table(models, threshold=0.5):
    rows = []
    for S, W, b in models:
        stored = np.linalg.norm(W, axis=0) > threshold
        rows.append((S, int(stored.sum()), round(float(dimensionality(W)[stored].mean()), 2)))
    return rows
'''

_TS = TOY_SOLUTION
TOY_MUTANTS = [
    {"source": mutate(_TS, "out = np.maximum(x @ W.T @ W + b, 0.0)", "out = x @ W.T @ W + b"),
     "test": 1, "symptom": "The loss leaves out the ReLU."},
    {"source": mutate(_TS, "float(np.mean(np.sum(importance * (x - out) ** 2, axis=1)))", "float(np.sum(importance * (x - out) ** 2))"),
     "test": 1, "symptom": "The loss adds over the batch instead of averaging."},
    {"source": mutate(_TS, "float(np.mean(np.sum(importance * (x - out) ** 2, axis=1)))", "float(np.mean(np.sum((x - out) ** 2, axis=1)))"),
     "test": 1, "symptom": "The loss leaves out the importance weights."},
    {"source": mutate(_TS, "D[i] = norms[i] ** 2 / np.sum((W[:, i] / norms[i] @ W) ** 2)", "D[i] = norms[i] ** 2 / np.sum((W[:, i] @ W) ** 2)"),
     "test": 4, "symptom": "D_i uses the raw column in the dot products, not the unit one."},
    {"source": mutate(_TS, '''    for i in range(W.shape[1]):
        if norms[i] > 0:
            D[i] = norms[i] ** 2 / np.sum((W[:, i] / norms[i] @ W) ** 2)''', '''    for i in range(W.shape[1]):
        D[i] = norms[i] ** 2 / np.sum((W[:, i] / norms[i] @ W) ** 2)'''),
     "test": 5, "symptom": "A zero column gives nan instead of 0."},
    {"source": mutate(_TS, "stored = np.linalg.norm(W, axis=0) > threshold", "stored = np.linalg.norm(W, axis=0) ** 2 > threshold"),
     "test": 7, "symptom": "A feature counts as stored by its squared length."},
    {"source": mutate(_TS, "stored = np.linalg.norm(W, axis=0) > threshold", "stored = np.linalg.norm(W, axis=0) >= threshold"),
     "test": 7, "symptom": "A column exactly at the threshold counts as stored."},
    {"source": mutate(_TS, "round(float(dimensionality(W)[stored].mean()), 2)", "round(float(dimensionality(W).mean()), 2)"),
     "test": 7, "symptom": "The mean D is taken over every feature, stored or not."},
    {"source": mutate(_TS, "stored = np.linalg.norm(W, axis=0) > threshold", "stored = np.linalg.norm(W, axis=0) > 0.5"),
     "test": 9, "symptom": "figure_table ignores its threshold argument."},
    {"source": mutate(_TS, "out = np.maximum(x @ W.T @ W + b, 0.0)", "out = np.maximum(x @ W.T @ W, 0.0) + b"),
     "test": 2, "symptom": "The bias is added after the ReLU instead of before it."},
    {"source": mutate(_TS, "stored = np.linalg.norm(W, axis=0) > threshold", "stored = np.abs(W).max(axis=0) > threshold"),
     "test": 10, "symptom": "A feature counts as stored by its largest entry, not its length."},
    {"source": mutate(_TS, "stored = np.linalg.norm(W, axis=0) > threshold", "stored = np.abs(W).sum(axis=0) > threshold"),
     "test": 10, "symptom": "A feature counts as stored by the sum of its entries, not its length."},
    {"source": mutate(_TS, "round(float(dimensionality(W)[stored].mean()), 2)", "round(float(np.median(dimensionality(W)[stored])), 2)"),
     "test": 11, "symptom": "The table takes the median of the stored D, not the mean."},
]

TOY_TESTS = [
    ("toy_loss(W_H, B_H, X_H, I_H)", "isclose", 1e-12),
    ("toy_loss(MODELS[2][1], MODELS[2][2], toy_batch(np.random.default_rng(7), 2000, 5, 0.9), IMPORTANCE)", "isclose", 1e-9),
    ("dimensionality(np.eye(2))", "isclose", 1e-12),
    ("dimensionality(np.array([[2.0, -2.0, 0.0], [0.0, 0.0, 1.0]]))", "isclose", 1e-12),
    ("dimensionality(np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]))", "isclose", 1e-12),
    ("dimensionality(PENTAGON)", "isclose", 1e-9),
    ("figure_table([(0.5, W_T, np.zeros(3))])", "equal", None),
    ("figure_table(MODELS)", "equal", None),
    ("figure_table([(0.5, W_T, np.zeros(3))], 0.7)", "equal", None),
    ("figure_table([(0.5, W_U, np.zeros(4))])[0][1]", "equal", None),
    ("figure_table([(0.5, W_U, np.zeros(4))])", "equal", None),
]
TOY_EXAMPLES = [
    ("dimensionality(np.eye(2))", "isclose", 1e-12),
    ("figure_table([(0.0, np.eye(2), np.zeros(2))])", "equal", None),
]
