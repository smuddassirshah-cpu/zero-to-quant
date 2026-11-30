"""as_ops_l2.py (v1.0): the ai-safety level-2 statistics of capability evaluations. Pure Python (math, statistics).

pass@k (Chen et al. 2021's unbiased estimator and the naive one), bounds on a rate when no attempt succeeds, Wilson and
Clopper-Pearson intervals, a one-sided threshold decision with an elicitation margin, the clean score after removing
contaminated items, a capability report over tasks, and the attempts needed to bound a rate.

Conventions: `level` is a confidence level such as 0.95. Two-sided intervals put (1 - level)/2 in each tail; one-sided
bounds put all of 1 - level in the upper tail. Rates are fractions, not per cent.
"""
import math
from statistics import NormalDist

_N = NormalDist()


def pass_at_k(n, c, k):
    """Unbiased pass@k from n samples with c correct: 1 - C(n - c, k)/C(n, k); 1 when n - c < k. ValueError if k > n."""
    if not 0 <= c <= n or k < 1 or k > n:
        raise ValueError('need 0 <= c <= n and 1 <= k <= n')
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def pass_at_k_product(n, c, k):
    """The same estimator in Chen et al.'s product form: 1 - prod over i = n - c + 1 .. n of (1 - k/i)."""
    if n - c < k:
        return 1.0
    p = 1.0
    for i in range(n - c + 1, n + 1):
        p *= 1 - k / i
    return 1.0 - p


def pass_at_k_naive(n, c, k):
    """The biased plug-in 1 - (1 - c/n)^k, which treats the k tries as fresh independent draws at rate c/n."""
    return 1.0 - (1 - c / n) ** k


def mean_pass_at_k(task_results, k):
    """Mean of pass@k over tasks; task_results is a list of lists of 0 and 1 (one list of samples per task)."""
    return sum(pass_at_k(len(r), sum(r), k) for r in task_results) / len(task_results)


def rule_of_three(n):
    """Approximate 95% upper bound on a rate after 0 successes in n independent tries: 3/n."""
    return 3 / n


def zero_success_bound(n, level=0.95):
    """Exact one-sided upper bound on a rate after 0 successes in n tries: 1 - (1 - level)^(1/n)."""
    return 1 - (1 - level) ** (1 / n)


def prob_at_least_one(p, m):
    """Chance of at least one success in m independent tries at rate p."""
    return 1 - (1 - p) ** m


def attempts_needed(rate_bound, level=0.95):
    """Smallest n such that 0 successes in n tries bounds the rate at or below rate_bound: ceil(ln(1 - level)/ln(1 - rate_bound))."""
    if not 0 < rate_bound < 1:
        raise ValueError('rate_bound must lie in (0, 1)')
    n = math.ceil(math.log(1 - level) / math.log(1 - rate_bound) - 1e-12)
    while zero_success_bound(n, level) > rate_bound:
        n += 1
    while n > 1 and zero_success_bound(n - 1, level) <= rate_bound:
        n -= 1
    return n


def wilson(x, n, level=0.95):
    """Two-sided Wilson score interval for x successes in n tries."""
    z = _N.inv_cdf(1 - (1 - level) / 2)
    p = x / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)


def _binom_cdf(x, n, p):
    if x < 0:
        return 0.0
    if x >= n:
        return 1.0
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))


def _solve(f, lo=0.0, hi=1.0):
    """Root of a decreasing f on [lo, hi] by bisection."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def cp_upper(x, n, alpha):
    """Clopper-Pearson upper end: the p with P(X <= x | p) = alpha (1 when x = n)."""
    if x >= n:
        return 1.0
    return _solve(lambda p: _binom_cdf(x, n, p) - alpha)


def cp_lower(x, n, alpha):
    """Clopper-Pearson lower end: the p with P(X >= x | p) = alpha (0 when x = 0)."""
    if x <= 0:
        return 0.0
    return _solve(lambda p: alpha - (1 - _binom_cdf(x - 1, n, p)))


def clopper_pearson(x, n, level=0.95):
    """Two-sided exact interval: (1 - level)/2 in each tail."""
    a = (1 - level) / 2
    return cp_lower(x, n, a), cp_upper(x, n, a)


def normal_upper(x, n, level=0.95):
    """One-sided upper bound by the normal approximation: p + z * sqrt(p(1 - p)/n), z = Phi^-1(level)."""
    p = x / n
    return p + _N.inv_cdf(level) * math.sqrt(p * (1 - p) / n)


def below_threshold(successes, n, threshold, margin=0.0, level=0.95):
    """One-sided exact (Clopper-Pearson) upper bound on the success rate, and whether bound + margin < threshold."""
    b = cp_upper(successes, n, 1 - level)
    return b, b + margin < threshold


def clean_accuracy(total_correct, n, contaminated_correct, n_contaminated):
    """Accuracy on the items left after removing the contaminated ones. ValueError when the counts are impossible."""
    clean_n = n - n_contaminated
    clean_c = total_correct - contaminated_correct
    if clean_n <= 0 or not 0 <= contaminated_correct <= n_contaminated or not 0 <= clean_c <= clean_n:
        raise ValueError('impossible counts')
    return clean_c / clean_n


def mcnemar_z(b, c):
    """Paired z for two elicitations on the same items: b items solved only by the first, c only by the second."""
    return (b - c) / math.sqrt(b + c)


def capability_report(results, threshold, margin, level=0.95):
    """results: per task, a list of 0/1 samples. Returns pass1 (mean over tasks of c/n), its standard error over tasks
    (sample sd with T - 1, over sqrt T), pass5 (mean unbiased pass@5), the one-sided normal upper bound pass1 + z se,
    and below: bound + margin < threshold."""
    T = len(results)
    m = [sum(r) / len(r) for r in results]
    p1 = sum(m) / T
    se = math.sqrt(sum((x - p1) ** 2 for x in m) / (T - 1) / T)
    p5 = mean_pass_at_k(results, 5)
    bound = p1 + _N.inv_cdf(level) * se
    return {'pass1': p1, 'se': se, 'pass5': p5, 'bound': bound, 'below': bound + margin < threshold}
