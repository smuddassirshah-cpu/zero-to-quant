"""ai-papers level 2 ops: replicate two published results on a laptop.

1. The two-feature phase diagram of Toy Models of Superposition (Elhage et al. 2022): n = 2 features, m = 1 hidden
   dimension, importance (1, r), sparsity S, trained with interp_ops_l3.train_toy (frozen, imported, never retyped).
   A feature counts when |w_i| > threshold; the cell is superposed when both count with opposite signs.
2. The third approach of Hoffmann et al. 2022 (Chinchilla): L(N, D) = E + A / N^alpha + B / D^beta, fitted by a Huber loss
   on log L with the prediction written as logsumexp(a - alpha log N, b - beta log D, e), A = e^a, B = e^b, E = e^e,
   L-BFGS-B from a grid of starts, keeping the lowest objective; and the compute-optimal allocation under C = 6ND.
SciPy is imported inside the functions that need it, so a code widget that calls them imports scipy itself.
    runtime_estimate(flops, flops_per_second)            seconds
    grid_time(cells, seeds, seconds_per_run)              seconds for a grid of runs
    classify_cell(w, threshold=0.5)                       '1', '2', 'S' (opposite signs), '0' (neither) or '?' (same sign)
    train_cell(r, S, steps, batch, seed, lr=0.01)         (cls, W, b) from interp_ops_l3.train_toy(2, 1, S, [1, r], ...)
    best_of_seeds(r, S, seeds, steps, batch, eval_B)      {'cls', 'seed', 'loss', 'w', 'agree'}: lowest toy_eval_loss (seed 99) wins
    chinchilla_loss(N, D, params)                         params: dict with E, A, B, alpha, beta
    huber(r, delta=1e-3)                                  0.5 r^2 inside delta, delta (|r| - delta / 2) outside
    law_objective(p, logN, logD, logL, delta=1e-3)        sum of huber(logsumexp prediction - logL), p = [a, b, e, alpha, beta]
    fit_law(N, D, L, starts, delta=1e-3, options=None)    {'E', 'A', 'B', 'alpha', 'beta', 'a', 'fun', 'x'}: best L-BFGS-B over starts
    START_GRID                                            the 72 starts (a, b in {0, 5, 10}, e in {-1, 0.5}, alpha, beta in {0.2, 0.5})
    TIGHT                                                 L-BFGS-B options used by default: ftol 1e-15, gtol 1e-12, maxiter 20000
    allocation(C, params)                                 (N_opt, D_opt, D_opt / N_opt) in closed form, C = 6 N D
    allocation_numeric(C, params)                         the same by a bounded minimisation over log N
    bootstrap_exponent(N, D, L, n_boot, seed, starts)     (2.5%, 97.5%) quantiles of a = beta / (alpha + beta) over resampled rows
    make_synthetic(seed=2026)                             (N, D, L): the 25-row grid of ai-papers-chinchilla-synthetic.csv, unrounded
Checked in docs/reports/ai-papers-L2-numbers.py. Frozen once merged.
"""
__version__ = "1.0"

import itertools

import numpy as np

from interp_ops_l3 import train_toy, toy_eval_loss

PUBLISHED = {"E": 1.69, "A": 406.4, "B": 410.7, "alpha": 0.3392, "beta": 0.2849}
START_GRID = [list(s) for s in itertools.product([0, 5, 10], [0, 5, 10], [-1, 0.5], [0.2, 0.5], [0.2, 0.5])]
TIGHT = {"ftol": 1e-15, "gtol": 1e-12, "maxiter": 20000}


def runtime_estimate(flops, flops_per_second):
    """Seconds to do `flops` floating-point operations at `flops_per_second`."""
    return flops / flops_per_second


def grid_time(cells, seeds, seconds_per_run):
    """Seconds for every seed of every cell, one run at a time."""
    return cells * seeds * seconds_per_run


def classify_cell(w, threshold=0.5):
    """Class of a trained n = 2, m = 1 toy model from its weights w = (w_1, w_2)."""
    big1, big2 = abs(w[0]) > threshold, abs(w[1]) > threshold
    if big1 and big2:
        return "S" if (w[0] > 0) != (w[1] > 0) else "?"
    if big1:
        return "1"
    if big2:
        return "2"
    return "0"


def train_cell(r, S, steps=3000, batch=1024, seed=0, lr=0.01):
    """One run of the cell: train_toy with n = 2, m = 1, importance (1, r). Returns (class, W, b)."""
    W, b, _ = train_toy(2, 1, S, [1.0, r], steps, batch, lr, seed)
    return classify_cell(W[0]), W, b


def best_of_seeds(r, S, seeds, steps=3000, batch=1024, eval_B=200000):
    """Train every seed, score each on one fixed batch (toy_eval_loss, seed 99), keep the lowest loss.
    'agree' counts the seeds whose class equals the kept one."""
    runs = []
    for seed in seeds:
        cls, W, b = train_cell(r, S, steps, batch, seed)
        runs.append((toy_eval_loss(W, b, S, [1.0, r], 99, eval_B), seed, cls, W[0].tolist()))
    loss, seed, cls, w = min(runs)
    return {"cls": cls, "seed": seed, "loss": loss, "w": w, "agree": sum(c == cls for _, _, c, _ in runs)}


def chinchilla_loss(N, D, params):
    """E + A / N^alpha + B / D^beta."""
    return params["E"] + params["A"] / N ** params["alpha"] + params["B"] / D ** params["beta"]


def huber(r, delta=1e-3):
    """Huber loss of residuals r: quadratic within delta, linear beyond it."""
    a = np.abs(r)
    return np.where(a <= delta, 0.5 * r * r, delta * (a - 0.5 * delta))


def law_objective(p, logN, logD, logL, delta=1e-3):
    """Sum of Huber losses of log-space residuals, p = [a, b, e, alpha, beta]."""
    a, b, e, alpha, beta = p
    pred = np.logaddexp(np.logaddexp(a - alpha * logN, b - beta * logD), e)
    return float(np.sum(huber(pred - logL, delta)))


def fit_law(N, D, L, starts, delta=1e-3, options=None):
    """L-BFGS-B from every start, keeping the lowest objective. options default to TIGHT: SciPy's default stopping rule
    is absolute (about 2e-9 on the objective), and this objective is near 1e-4, so the default stops most starts early."""
    from scipy.optimize import minimize
    lN, lD, lL = np.log(np.asarray(N, float)), np.log(np.asarray(D, float)), np.log(np.asarray(L, float))
    best = None
    for s in starts:
        res = minimize(law_objective, np.asarray(s, float), args=(lN, lD, lL, delta), method="L-BFGS-B",
                       options=TIGHT if options is None else options)
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {"E": float(np.exp(e)), "A": float(np.exp(a)), "B": float(np.exp(b)), "alpha": float(alpha), "beta": float(beta),
            "a": float(beta / (alpha + beta)), "fun": float(best.fun), "x": [float(v) for v in best.x]}


def allocation(C, params):
    """Compute-optimal N, D and tokens per parameter for budget C = 6ND: N_opt = G (C/6)^a, G = (alpha A / (beta B))^(1/(alpha+beta))."""
    al, be = params["alpha"], params["beta"]
    G = (al * params["A"] / (be * params["B"])) ** (1 / (al + be))
    N = G * (C / 6) ** (be / (al + be))
    D = C / (6 * N)
    return N, D, D / N


def allocation_numeric(C, params):
    """The same N_opt by minimising A / N^alpha + B / (C / 6N)^beta over log N (bounded)."""
    from scipy.optimize import minimize_scalar
    f = lambda u: params["A"] / np.exp(u) ** params["alpha"] + params["B"] / (C / 6 / np.exp(u)) ** params["beta"]
    r = minimize_scalar(f, bounds=(np.log(1e6), np.log(1e14)), method="bounded", options={"xatol": 1e-10})
    N = float(np.exp(r.x))
    return N, C / (6 * N), C / (6 * N * N)


def bootstrap_exponent(N, D, L, n_boot, seed, starts):
    """Refit on n_boot resamples of the rows (default_rng(seed).integers per resample) and return the 2.5% and 97.5% quantiles of a."""
    N, D, L = np.asarray(N, float), np.asarray(D, float), np.asarray(L, float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[i], D[i], L[i], starts)["a"])
    return float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975))


def make_synthetic(seed=2026):
    """The 25 synthetic runs: N in {1e7, 3e7, 1e8, 3e8, 1e9} by D in {2e8, 6e8, 2e9, 6e9, 2e10}, N then D,
    loss = chinchilla_loss(N, D, PUBLISHED) * exp(eps), eps ~ N(0, 0.01^2) from default_rng(seed) in row order."""
    rng = np.random.default_rng(seed)
    grid = [(n, d) for n in (1e7, 3e7, 1e8, 3e8, 1e9) for d in (2e8, 6e8, 2e9, 6e9, 2e10)]
    N = np.array([g[0] for g in grid])
    D = np.array([g[1] for g in grid])
    L = chinchilla_loss(N, D, PUBLISHED) * np.exp(rng.normal(0, 0.01, len(grid)))
    return N, D, L
