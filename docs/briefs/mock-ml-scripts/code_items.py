"""Code items of the ML bank: solutions, starters and mutants (shared by gen_items.py and check_numbers.py)."""
import math  # noqa: F401

# Code: label-smoothed cross-entropy
SM_SOL = '''import math


def smoothed_ce(logits, target, eps):
    m = max(logits)
    lse = m + math.log(sum(math.exp(z - m) for z in logits))
    k = len(logits)
    loss = 0.0
    for i, z in enumerate(logits):
        q = eps / k + (1 - eps if i == target else 0)
        loss -= q * (z - lse)
    return loss
'''
SM_NAIVE = '''import math


def smoothed_ce(logits, target, eps):
    s = sum(math.exp(z) for z in logits)
    k = len(logits)
    loss = 0.0
    for i, z in enumerate(logits):
        q = eps / k + (1 - eps if i == target else 0)
        loss -= q * math.log(math.exp(z) / s)
    return loss
'''
SM_K1 = '''import math


def smoothed_ce(logits, target, eps):
    m = max(logits)
    lse = m + math.log(sum(math.exp(z - m) for z in logits))
    k = len(logits)
    loss = 0.0
    for i, z in enumerate(logits):
        q = 1 - eps if i == target else eps / (k - 1)
        loss -= q * (z - lse)
    return loss
'''
SM_BITS = '''import math


def smoothed_ce(logits, target, eps):
    m = max(logits)
    lse = m + math.log(sum(math.exp(z - m) for z in logits))
    k = len(logits)
    loss = 0.0
    for i, z in enumerate(logits):
        q = eps / k + (1 - eps if i == target else 0)
        loss -= q * (z - lse) / math.log(2)
    return loss
'''


def smoothed_ce(logits, target, eps):
    ns = {}
    exec(SM_SOL, ns)
    return ns['smoothed_ce'](logits, target, eps)


SM_TESTS = [([2.0, 1.0, 0.0], 0, 0.0), ([2.0, 1.0, 0.0], 0, 0.1), ([0.0, 0.0, 0.0, 0.0], 2, 0.2), ([1000.0, 0.0], 0, 0.1),
            ([3.0, -1.0, 0.5, 2.0], 3, 0.3), ([-2.0, -2.0], 1, 0.5), ([0.0, 5.0, 1.0], 0, 1.0), ([-1000.0, -999.0], 1, 0.0)]
call = lambda a: f'smoothed_ce({a[0]!r}, {a[1]!r}, {a[2]!r})'  # noqa: E731
sm_tests = [(call(a), repr(smoothed_ce(*a)), 'isclose') for a in SM_TESTS]


# ---- ml-2: parameters of a grouped-query decoder with a gated MLP (no lesson counts either)
LP_SOL = '''def llama_params(vocab, d, n_layers, n_heads, n_kv_heads, d_ff, tied):
    kv = n_kv_heads * (d // n_heads)
    attn = d * d + 2 * d * kv + d * d
    mlp = 3 * d * d_ff
    layer = attn + mlp + 2 * d
    total = vocab * d + n_layers * layer + d
    if not tied:
        total += vocab * d
    return total
'''
LP_MHA = LP_SOL.replace('kv = n_kv_heads * (d // n_heads)', 'kv = d')
LP_PLAIN = LP_SOL.replace('mlp = 3 * d * d_ff', 'mlp = 2 * d * d_ff')
LP_TIED = LP_SOL.replace('    if not tied:\n        total += vocab * d\n', '')
LP_FINAL = LP_SOL.replace('total = vocab * d + n_layers * layer + d', 'total = vocab * d + n_layers * layer')
LP_NORM = LP_SOL.replace('layer = attn + mlp + 2 * d', 'layer = attn + mlp + d')
assert len({LP_SOL, LP_MHA, LP_PLAIN, LP_TIED, LP_FINAL, LP_NORM}) == 6


def llama_params(*a):
    ns = {}
    exec(LP_SOL, ns)
    return ns['llama_params'](*a)


LP_TESTS = [(100, 8, 0, 2, 2, 16, True), (100, 8, 0, 2, 2, 16, False), (100, 8, 1, 2, 2, 0, True), (100, 8, 1, 2, 1, 0, True),
            (100, 8, 1, 2, 2, 16, True), (50, 16, 2, 4, 2, 32, False), (64, 12, 3, 6, 3, 24, True),
            (32000, 64, 2, 8, 2, 176, False)]
lp_tests = [(f'llama_params{a!r}', repr(llama_params(*a)), 'equal') for a in LP_TESTS]


# ---- ml-3: calibration error with equal-count bins (the lesson's bins are equal-width)
AE_SOL = '''def adaptive_ece(conf, correct, n_bins):
    n = len(conf)
    order = sorted(range(n), key=lambda i: conf[i])
    total = 0.0
    for j in range(n_bins):
        run = order[j * n // n_bins:(j + 1) * n // n_bins]
        if run:
            acc = sum(correct[i] for i in run) / len(run)
            avg = sum(conf[i] for i in run) / len(run)
            total += len(run) / n * abs(acc - avg)
    return total
'''
AE_SIGN = AE_SOL.replace('abs(acc - avg)', '(avg - acc)')
AE_MAX = AE_SOL.replace('total += len(run) / n * abs(acc - avg)', 'total = max(total, abs(acc - avg))')
AE_WIDTH = '''def adaptive_ece(conf, correct, n_bins):
    n = len(conf)
    total = 0.0
    for j in range(n_bins):
        run = [i for i in range(n) if min(int(conf[i] * n_bins), n_bins - 1) == j]
        if run:
            acc = sum(correct[i] for i in run) / len(run)
            avg = sum(conf[i] for i in run) / len(run)
            total += len(run) / n * abs(acc - avg)
    return total
'''
AE_INPUT = AE_SOL.replace('order = sorted(range(n), key=lambda i: conf[i])', 'order = list(range(n))')
AE_UNW = AE_SOL.replace('total += len(run) / n * abs(acc - avg)', 'total += abs(acc - avg) / n_bins')
AE_FLOOR = AE_SOL.replace('run = order[j * n // n_bins:(j + 1) * n // n_bins]',
                          'run = order[j * (n // n_bins):(j + 1) * (n // n_bins) if j < n_bins - 1 else n]')
assert len({AE_SOL, AE_SIGN, AE_MAX, AE_WIDTH, AE_INPUT, AE_UNW, AE_FLOOR}) == 7


def adaptive_ece(conf, correct, n_bins):
    ns = {}
    exec(AE_SOL, ns)
    return ns['adaptive_ece'](conf, correct, n_bins)


AE_TESTS = [([0.6, 0.6, 0.6, 0.6], [1, 1, 1, 1], 2), ([0.1, 0.1, 0.9, 0.9], [1, 0, 1, 1], 2), ([0.1, 0.2, 0.3, 0.9], [0, 0, 1, 1], 2),
            ([0.9, 0.1, 0.8, 0.2], [1, 0, 0, 1], 2), ([0.5, 0.5, 0.5, 0.5, 0.5], [1, 1, 1, 0, 0], 3),
            ([0.7, 0.7, 0.7, 0.9, 0.95, 0.5, 0.4], [1, 0, 1, 1, 0, 0, 1], 3), ([0.3, 0.45], [1, 0], 1),
            ([0.12, 0.93, 0.55, 0.61, 0.38, 0.97, 0.74, 0.28, 0.83, 0.5], [0, 1, 1, 0, 0, 1, 1, 1, 0, 1], 4)]
ae_tests = [(f'adaptive_ece({a[0]!r}, {a[1]!r}, {a[2]!r})', repr(adaptive_ece(*a)), 'isclose') for a in AE_TESTS]


# ---- ml-4: generalised advantage estimate over a rollout of several episodes (no lesson codes lambda)
GA_SOL = '''def gae(rewards, values, dones, last_value, gamma, lam):
    adv = [0.0] * len(rewards)
    running = 0.0
    next_value = last_value
    for t in reversed(range(len(rewards))):
        live = 1.0 - dones[t]
        delta = rewards[t] + gamma * next_value * live - values[t]
        running = delta + gamma * lam * live * running
        adv[t] = running
        next_value = values[t]
    return adv
'''
GA_NODONE = GA_SOL.replace('live = 1.0 - dones[t]', 'live = 1.0')
GA_NOLAM = GA_SOL.replace('running = delta + gamma * lam * live * running', 'running = delta')
GA_NOBOOT = GA_SOL.replace('next_value = last_value', 'next_value = 0.0')
GA_NOGAMMA = GA_SOL.replace('running = delta + gamma * lam * live * running', 'running = delta + lam * live * running')
assert len({GA_SOL, GA_NODONE, GA_NOLAM, GA_NOBOOT, GA_NOGAMMA}) == 5


def gae(*a):
    ns = {}
    exec(GA_SOL, ns)
    return ns['gae'](*a)


GA_TESTS = [([1.0], [0.5], [0], 2.0, 0.9, 0.95), ([1, 2, 3], [0.0, 0.0, 0.0], [0, 0, 0], 0.0, 1.0, 1.0),
            ([1, 2, 3], [0.5, 1.0, 1.5], [0, 0, 0], 2.0, 0.9, 0.5), ([1, 1, 1, 1], [0.5, 0.5, 0.5, 0.5], [0, 1, 0, 0], 3.0, 0.9, 0.8),
            ([1, 2, 3], [0.5, 1.0, 1.5], [0, 0, 0], 2.0, 0.9, 0.0), ([], [], [], 1.0, 0.9, 0.9),
            ([2.0, -1.0, 0.5, 1.0, 3.0], [1.0, 0.0, 0.5, 2.0, 1.5], [0, 1, 0, 0, 1], 5.0, 0.95, 0.9),
            ([1.0] * 200, [0.0] * 200, [0] * 200, 0.0, 0.99, 1.0)]
ga_tests = [(f'gae({", ".join(repr(x) for x in a)})', repr([float(x) for x in gae(*a)]), 'isclose') for a in GA_TESTS]


# ---- mock-ml-research: nucleus (top-p) filtering
TP_SOL = """def top_p_keep(probs, p):
    order = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    kept, total = [], 0.0
    for i in order:
        kept.append(i)
        total += probs[i]
        if total >= p:
            break
    return sorted(kept)
"""
TP_STRICT = TP_SOL.replace('if total >= p:', 'if total > p:')
TP_SHORT = """def top_p_keep(probs, p):
    order = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    kept, total = [], 0.0
    for i in order:
        if kept and total + probs[i] > p:
            break
        kept.append(i)
        total += probs[i]
    return sorted(kept)
"""
TP_ORDER = TP_SOL.replace('return sorted(kept)', 'return kept')
TP_EMPTY = """def top_p_keep(probs, p):
    order = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    kept, total = [], 0.0
    for i in order:
        if total >= p:
            break
        kept.append(i)
        total += probs[i]
    return sorted(kept)
"""
assert len({TP_SOL, TP_STRICT, TP_SHORT, TP_ORDER, TP_EMPTY}) == 5


def top_p_keep(probs, p):
    ns = {}
    exec(TP_SOL, ns)
    return ns['top_p_keep'](probs, p)


TP_TESTS = [([0.5, 0.3, 0.2], 0.6), ([0.1, 0.6, 0.3], 0.6), ([0.25, 0.25, 0.25, 0.25], 0.5), ([0.2, 0.7, 0.1], 1.0),
            ([0.05, 0.05, 0.9], 0.9), ([0.4, 0.35, 0.25], 0.1), ([0.3, 0.1, 0.4, 0.2], 0.75), ([0.1] * 10, 0.95),
            ([0.2, 0.5, 0.3], 0.0)]
tp_tests = [(f'top_p_keep({a[0]!r}, {a[1]!r})', repr(top_p_keep(*a)), 'equal') for a in TP_TESTS]

# ---- mock-ml-research-2: average precision of a ranking (no lesson ranks and averages precision)
AP_SOL = """def average_precision(scores, labels):
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    hits, total = 0, 0.0
    for rank, i in enumerate(order, start=1):
        if labels[i] == 1:
            hits += 1
            total += hits / rank
    return total / hits
"""
AP_ALL = AP_SOL.replace('return total / hits', 'return total / len(scores)')
AP_ASC = AP_SOL.replace('key=lambda i: -scores[i]', 'key=lambda i: scores[i]')
AP_LATE = AP_SOL.replace('            hits += 1\n            total += hits / rank', '            total += hits / rank\n            hits += 1').replace('return total / hits', 'return total / sum(labels)')
assert len({AP_SOL, AP_ALL, AP_ASC, AP_LATE}) == 4


def average_precision(scores, labels):
    ns = {}
    exec(AP_SOL, ns)
    return ns['average_precision'](scores, labels)


AP_TESTS = [([0.5], [1]), ([0.9, 0.8, 0.7], [1, 0, 1]), ([0.9, 0.8, 0.3, 0.1], [1, 1, 0, 0]), ([0.1, 0.2, 0.3, 0.4], [1, 1, 0, 0]),
            ([0.9, 0.5, 0.3], [0, 0, 1]), ([0.2, 0.9, 0.4, 0.7, 0.1], [1, 0, 1, 1, 0]), ([0.3, 0.1, 0.2], [1, 1, 1]), ([0.31, 0.62, 0.55, 0.18, 0.99, 0.07, 0.44, 0.83], [0, 1, 0, 0, 1, 0, 1, 1])]
ap_tests = [(f'average_precision({a[0]!r}, {a[1]!r})', repr(average_precision(*a)), 'isclose') for a in AP_TESTS]
