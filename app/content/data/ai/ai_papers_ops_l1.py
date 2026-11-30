"""ai-papers level 1 (How to read an ML paper): small helpers for reading a paper's numbers.

training_flops(params, tokens) -> 6 * params * tokens, the usual estimate of training compute in FLOPs.
compute_ratio(c1, c2) -> max(c1, c2) / min(c1, c2), how far apart two compute budgets are (1.0 is parity).
ablation_effects(base, a_only, b_only, both) -> dict of the 2 by 2 ablation's effects:
    gain_a, gain_b (each part alone), interaction (both - a_only - b_only + base),
    main_a, main_b (each gain averaged over the other part's two settings),
    loo_a, loo_b (what dropping each part from the full model costs).
loglog_slope(x, y) -> least-squares slope of log10(y) on log10(x); two or more points, all positive.
slope_after_offset(x, y, E) -> loglog_slope(x, [v - E for v in y]); every y must exceed E.
Standard library only; nothing is kept between calls.
"""
import math

__version__ = "1.0"


def training_flops(params, tokens):
    return 6 * params * tokens


def compute_ratio(c1, c2):
    return max(c1, c2) / min(c1, c2)


def ablation_effects(base, a_only, b_only, both):
    return {
        "gain_a": a_only - base,
        "gain_b": b_only - base,
        "interaction": both - a_only - b_only + base,
        "main_a": ((a_only - base) + (both - b_only)) / 2,
        "main_b": ((b_only - base) + (both - a_only)) / 2,
        "loo_a": both - b_only,
        "loo_b": both - a_only,
    }


def loglog_slope(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("need two or more (x, y) points")
    lx = [math.log10(v) for v in x]
    ly = [math.log10(v) for v in y]
    mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
    sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly))
    sxx = sum((a - mx) ** 2 for a in lx)
    return sxy / sxx


def slope_after_offset(x, y, E):
    if any(v <= E for v in y):
        raise ValueError("every y must exceed the offset E")
    return loglog_slope(x, [v - E for v in y])
