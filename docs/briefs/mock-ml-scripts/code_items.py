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


CP_SOL = '''def count_params(layers):
    total = 0
    for layer in layers:
        kind = layer[0]
        if kind == 'dense':
            _, n_in, n_out = layer
            total += n_in * n_out + n_out
        elif kind == 'conv':
            _, c_in, c_out, k = layer
            total += c_in * c_out * k * k + c_out
        elif kind == 'norm':
            total += 2 * layer[1]
        elif kind == 'embed':
            total += layer[1] * layer[2]
    return total
'''
CP_NOBIAS = CP_SOL.replace('total += n_in * n_out + n_out', 'total += n_in * n_out')
CP_NORM = CP_SOL.replace('total += 2 * layer[1]', 'total += layer[1]')
CP_CONV = CP_SOL.replace('total += c_in * c_out * k * k + c_out', 'total += c_out * k * k + c_out')
CP_EMB = CP_SOL.replace('total += layer[1] * layer[2]', 'total += layer[1] * layer[2] + layer[2]')
assert len({CP_SOL, CP_NOBIAS, CP_NORM, CP_CONV, CP_EMB}) == 5


def count_params(layers):
    ns = {}
    exec(CP_SOL, ns)
    return ns['count_params'](layers)


CP_TESTS = [[('dense', 4, 3)], [('conv', 3, 8, 3)], [('norm', 16)], [('embed', 100, 8)], [],
            [('embed', 50, 16), ('norm', 16), ('dense', 16, 64), ('dense', 64, 16), ('norm', 16), ('dense', 16, 50)],
            [('conv', 1, 4, 5), ('conv', 4, 4, 3), ('dense', 64, 10)]]
cp_tests = [(f'count_params({a!r})', repr(count_params(a)), 'equal') for a in CP_TESTS]
cp_tests.append(("count_params([('dense', 1, 1)] * 1000)", repr(count_params([('dense', 1, 1)] * 1000)), 'equal'))


ECE_SOL = '''def ece(conf, correct, n_bins):
    bins = [[] for _ in range(n_bins)]
    for c, y in zip(conf, correct):
        b = min(int(c * n_bins), n_bins - 1)
        bins[b].append((c, y))
    total = len(conf)
    out = 0.0
    for b in bins:
        if b:
            acc = sum(y for _, y in b) / len(b)
            avg = sum(c for c, _ in b) / len(b)
            out += len(b) / total * abs(acc - avg)
    return out
'''
ECE_EDGE = ECE_SOL.replace('b = min(int(c * n_bins), n_bins - 1)', 'b = int(c * n_bins)')
ECE_UNW = ECE_SOL.replace('            out += len(b) / total * abs(acc - avg)\n    return out',
                          '            out += abs(acc - avg)\n            used += 1\n    return out / used').replace('    out = 0.0\n', '    out = 0.0\n    used = 0\n')
ECE_SIGN = ECE_SOL.replace('abs(acc - avg)', '(avg - acc)')
ECE_MAX = ECE_SOL.replace('out += len(b) / total * abs(acc - avg)', 'out = max(out, abs(acc - avg))')
assert len({ECE_SOL, ECE_EDGE, ECE_UNW, ECE_SIGN, ECE_MAX}) == 5


def ece(conf, correct, n_bins):
    ns = {}
    exec(ECE_SOL, ns)
    return ns['ece'](conf, correct, n_bins)


ECE_TESTS = [([0.9, 0.9, 0.9, 0.9], [1, 1, 1, 0], 10), ([0.2, 0.8], [0, 1], 2), ([1.0, 1.0], [1, 1], 5),
             ([0.55, 0.65, 0.95, 0.15], [1, 0, 1, 0], 4), ([0.3] * 10, [1, 1, 1, 0, 0, 0, 0, 0, 0, 0], 10),
             ([0.6, 0.6, 0.7, 0.9, 0.95], [1, 0, 1, 1, 0], 5), ([0.45, 0.85], [1, 1], 1), ([0.05, 0.5, 0.99], [0, 1, 1], 3)]
ece_tests = [(f'ece({a[0]!r}, {a[1]!r}, {a[2]!r})', repr(ece(*a)), 'isclose') for a in ECE_TESTS]


RT_SOL = '''def returns_to_go(rewards, gamma):
    out = []
    g = 0.0
    for r in reversed(rewards):
        g = r + gamma * g
        out.append(g)
    return out[::-1]
'''
RT_AFTER = RT_SOL.replace('g = r + gamma * g', 'g = gamma * (r + g)')
RT_REV = RT_SOL.replace('return out[::-1]', 'return out')
RT_ABS = '''def returns_to_go(rewards, gamma):
    out = []
    for t in range(len(rewards)):
        out.append(sum(gamma ** k * rewards[k] for k in range(t, len(rewards))))
    return out
'''


def returns_to_go(rewards, gamma):
    ns = {}
    exec(RT_SOL, ns)
    return ns['returns_to_go'](rewards, gamma)


RT_TESTS = [([2.0], 0.3), ([1, 2, 3], 1.0), ([0, 0, 10], 0.9), ([], 0.9), ([1, 1, 1], 0.5), ([1, -1, 1, -1], 1.0), ([0.5, 2, -1], 0.8)]
rt_tests = [(f'returns_to_go({a[0]!r}, {a[1]!r})', repr([float(x) for x in returns_to_go(*a)]), 'isclose') for a in RT_TESTS]
rt_tests.append(('returns_to_go([1.0] * 200, 0.99)[0]', repr(returns_to_go([1.0] * 200, 0.99)[0]), 'isclose'))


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


def top_p_keep(probs, p):
    ns = {}
    exec(TP_SOL, ns)
    return ns['top_p_keep'](probs, p)


TP_TESTS = [([0.5, 0.3, 0.2], 0.6), ([0.1, 0.6, 0.3], 0.6), ([0.25, 0.25, 0.25, 0.25], 0.5), ([0.2, 0.7, 0.1], 1.0),
            ([0.05, 0.05, 0.9], 0.9), ([0.4, 0.35, 0.25], 0.1), ([0.3, 0.1, 0.4, 0.2], 0.75), ([0.1] * 10, 0.95)]
tp_tests = [(f'top_p_keep({a[0]!r}, {a[1]!r})', repr(top_p_keep(*a)), 'equal') for a in TP_TESTS]

# ---- mock-ml-research-2: AUC by ranking pairs
AUC_SOL = """def rank_auc(scores, labels):
    pos = [s for s, y in zip(scores, labels) if y == 1]
    neg = [s for s, y in zip(scores, labels) if y == 0]
    wins = 0.0
    for a in pos:
        for b in neg:
            if a > b:
                wins += 1
            elif a == b:
                wins += 0.5
    return wins / (len(pos) * len(neg))
"""
AUC_TIES0 = AUC_SOL.replace("            elif a == b:\n                wins += 0.5\n", "")
AUC_DEN = AUC_SOL.replace('return wins / (len(pos) * len(neg))', 'return wins / (len(pos) * len(pos))')
AUC_SWAP = AUC_SOL.replace('if y == 1]', 'if y == 0]', 1).replace("neg = [s for s, y in zip(scores, labels) if y == 0]", "neg = [s for s, y in zip(scores, labels) if y == 1]")


def rank_auc(scores, labels):
    ns = {}
    exec(AUC_SOL, ns)
    return ns['rank_auc'](scores, labels)


AUC_TESTS = [([0.9, 0.8, 0.3, 0.1], [1, 1, 0, 0]), ([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1]), ([0.5, 0.5], [1, 0]),
             ([0.2, 0.6, 0.6, 0.9], [0, 1, 0, 1]), ([3, 1, 2], [0, 1, 0]), ([0.7, 0.2, 0.9, 0.4, 0.6], [1, 0, 0, 1, 1]),
             ([0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [0, 1, 0, 1, 0, 1]), ([1, 1, 1, 0], [1, 0, 0, 1])]
auc_tests = [(f'rank_auc({a[0]!r}, {a[1]!r})', repr(rank_auc(*a)), 'isclose') for a in AUC_TESTS]
assert len({AUC_SOL, AUC_TIES0, AUC_DEN, AUC_SWAP}) == 4 and len({TP_SOL, TP_STRICT, TP_SHORT, TP_ORDER}) == 4
