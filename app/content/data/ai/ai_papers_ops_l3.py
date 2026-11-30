"""ai-papers level 3 (Write-up and critique): reference code for seeds, paired intervals and threats.

Version 1.0. NumPy for the bootstraps and the planted data; SciPy only inside paired_interval and seed_interval.
Used by docs/reports/ai-papers-L3-numbers.py (route A of every figure) and by --write to make
ai-papers-l3-seed-items.json. The lessons' code widgets are written by the learner; nothing here ships to them.
"""
import math

SEEDS_A = [71.2, 72.5, 70.8, 73.1, 71.9]   # invented paper: method A, five seeds
SEEDS_B = [72.0, 73.6, 71.1, 74.0, 72.3]   # method B on the same five seeds


def _mean(x):
    return sum(x) / len(x)


def _sd(x):
    m = _mean(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


def _z(p):
    """Standard normal quantile (statistics.NormalDist)."""
    from statistics import NormalDist
    return NormalDist().inv_cdf(p)


def seed_report(a, b):
    """Paired seeds: means, seed sds (n - 1), the mean gap b - a and the sd of the per-seed differences."""
    d = [y - x for x, y in zip(a, b)]
    return {'mean_a': _mean(a), 'mean_b': _mean(b), 'sd_a': _sd(a), 'sd_b': _sd(b),
            'gap': _mean(d), 'sd_diff': _sd(d)}


def detectable_gain(sd_diff, n, alpha=0.05, power=0.8):
    """Smallest true gain that n paired seeds detect with this power, two-sided level alpha (normal approximation)."""
    return (_z(1 - alpha / 2) + _z(power)) * sd_diff / math.sqrt(n)


def seeds_needed(sd_diff, delta, alpha=0.05, power=0.8):
    """Paired seeds needed for a gain delta (normal approximation), rounded up."""
    return math.ceil(((_z(1 - alpha / 2) + _z(power)) * sd_diff / delta) ** 2)


def welch_se(a, b):
    """Standard error of the gap when the two samples are treated as independent."""
    return math.sqrt(_sd(a) ** 2 / len(a) + _sd(b) ** 2 / len(b))


def paired_interval(a, b, level=0.95):
    """(gap, low, high): t interval on n - 1 degrees of freedom for the mean of b - a."""
    from scipy import stats
    d = [y - x for x, y in zip(a, b)]
    n = len(d)
    h = stats.t.ppf(0.5 + level / 2, n - 1) * _sd(d) / math.sqrt(n)
    return (float(_mean(d)), float(_mean(d) - h), float(_mean(d) + h))


def discordant_se(b_only, a_only, n):
    """Paired standard error of accuracy(B) - accuracy(A) on n shared items from the discordant counts."""
    return math.sqrt(b_only + a_only - (b_only - a_only) ** 2 / n) / n


def items_from_counts(both, a_only, b_only, neither):
    """0/1 item scores for A and B, in the order both, A only, B only, neither."""
    a = [1] * both + [1] * a_only + [0] * b_only + [0] * neither
    b = [1] * both + [0] * a_only + [1] * b_only + [0] * neither
    return a, b


def item_bootstrap(a_items, b_items, n_boot, seed):
    """Paired bootstrap over items: (2.5%, 97.5%) quantiles of the mean of b - a.
    One np.random.default_rng(seed); each resample draws rng.integers(0, n, n), the same rows for both."""
    import numpy as np
    d = np.asarray(b_items, float) - np.asarray(a_items, float)
    rng = np.random.default_rng(seed)
    n = len(d)
    m = [d[rng.integers(0, n, n)].mean() for _ in range(n_boot)]
    lo, hi = np.quantile(m, [0.025, 0.975])
    return (float(lo), float(hi))


def false_alarm_rate(k, alpha):
    """Chance that at least one of k independent tests of true nulls comes out significant at level alpha."""
    return 1 - (1 - alpha) ** k


def expected_best_of(k, steps=4000, lim=10.0):
    """E[max of k standard normals] by Simpson's rule on x k phi(x) Phi(x)^(k-1) over [-lim, lim]."""
    h = 2 * lim / steps
    tot = 0.0
    for i in range(steps + 1):
        x = -lim + i * h
        phi = math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
        Phi = 0.5 * (1 + math.erf(x / math.sqrt(2)))
        f = x * k * phi * Phi ** (k - 1)
        tot += f * (1 if i in (0, steps) else (4 if i % 2 else 2))
    return tot * h / 3


def holm_adjust(pvalues):
    """Holm step-down adjusted p-values, in the input order."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    out = [0.0] * m
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * pvalues[i]))
        out[i] = run
    return out


def seed_interval(ds, level=0.95):
    """t interval for the mean of per-seed differences ds."""
    from scipy import stats
    n = len(ds)
    h = stats.t.ppf(0.5 + level / 2, n - 1) * _sd(ds) / math.sqrt(n)
    return (float(_mean(ds) - h), float(_mean(ds) + h))


def method_gap_intervals(items_a, items_b, n_boot, seed):
    """Seeds by items 0/1 matrices for A and B (seed s of A paired with seed s of B).
    Returns {'gap', 'seed_ci', 'item_ci', 'boot_ci'}: the t interval over the per-seed gaps, the normal interval
    (1.96) over the per-item gaps averaged across seeds, and a bootstrap that resamples seeds then items
    (rng.integers(0, S, S), then rng.integers(0, n, n), one np.random.default_rng(seed)), 2.5% and 97.5% quantiles."""
    import numpy as np
    D = np.asarray(items_b, float) - np.asarray(items_a, float)
    S, n = D.shape
    gap = float(D.mean())
    s_lo, s_hi = seed_interval(D.mean(axis=1).tolist())
    di = D.mean(axis=0)
    se_i = float(di.std(ddof=1)) / math.sqrt(n)
    rng = np.random.default_rng(seed)
    m = []
    for _ in range(n_boot):
        si = rng.integers(0, S, S)
        ii = rng.integers(0, n, n)
        m.append(D[np.ix_(si, ii)].mean())
    lo, hi = np.quantile(m, [0.025, 0.975])
    return {'gap': gap, 'seed_ci': (s_lo, s_hi), 'item_ci': (gap - 1.96 * se_i, gap + 1.96 * se_i),
            'boot_ci': (float(lo), float(hi))}


def make_seed_items(seed=11, S=5, n=500, lift=0.25, su=0.1, sv=0.08):
    """Planted 0/1 results of two methods on n items over S paired seeds (logistic in item ease, a shared seed
    effect and a per-method seed effect; B adds lift on the logit scale). Returns (A, B) as int arrays."""
    import numpy as np
    rng = np.random.default_rng(seed)
    th = rng.normal(0.9, 1.3, n)
    u = rng.normal(0, su, S)
    va = rng.normal(0, sv, S)
    vb = rng.normal(0, sv, S)
    pa = 1 / (1 + np.exp(-(th[None, :] + u[:, None] + va[:, None])))
    pb = 1 / (1 + np.exp(-(th[None, :] + u[:, None] + vb[:, None] + lift)))
    A = (rng.random((S, n)) < pa).astype(int)
    B = (rng.random((S, n)) < pb).astype(int)
    return A, B
