"""The three code items of the AI strand final (route A): sources, tests and mutants. Expected values come from the
solution run here in CPython with the item's prelude. make_exam.py imports the three builders; check_numbers.py
recomputes every expect by a second implementation and runs the page's judge on the solution, starter and mutants.
"""
import math
import numpy as np


def _run(prelude, src, expr_setup=None, expr=None):
    ns = {}
    exec(prelude, ns)
    exec(src, ns)
    if expr_setup:
        exec(expr_setup, ns)
    return eval(expr, ns) if expr else ns


def _lit(v):
    """A Python literal for an expected value: floats at full precision, arrays as nested lists."""
    if isinstance(v, np.ndarray):
        v = v.tolist()
    if isinstance(v, (list, tuple)):
        inner = ', '.join(_lit(x) for x in v)
        return f'[{inner}]' if isinstance(v, list) else f'({inner}{"," if len(v) == 1 else ""})'
    if isinstance(v, dict):
        return '{' + ', '.join(f'{k!r}: {_lit(x)}' for k, x in v.items()) + '}'
    if isinstance(v, (bool, np.bool_)):
        return repr(bool(v))
    if isinstance(v, (float, np.floating)):
        return repr(float(v))
    return repr(v)


def _tests(prelude, solution, rows):
    """rows: (setup, call, compare, tol or None, expect or None). A None expect is computed from the solution."""
    out = []
    for setup, call, compare, tol, expect in rows:
        if expect is None:
            expect = _lit(_run(prelude, solution, setup, call))
        t = {}
        if setup:
            t['setup'] = setup
        t.update({'call': call, 'compare': compare, 'expect': expect})
        if tol:
            t['tol'] = tol
        out.append(t)
    return out


# ------------------------------------------------------------------ A8: cross-entropy in bits and its gradient
CE_PRELUDE = 'import numpy as np\n'
CE_STARTER = '''import numpy as np


def ce_bits(logits, target):
    # the cross-entropy, in bits, of softmax(logits) at index target; stable for logits in the thousands
    ...


def ce_bits_grad(logits, target):
    # the gradient of ce_bits(logits, target) with respect to the logits, as an array
    ...
'''
CE_SOLUTION = '''import numpy as np


def ce_bits(logits, target):
    z = np.asarray(logits, dtype=float)
    m = z.max()
    lse = m + np.log(np.exp(z - m).sum())
    return float((lse - z[target]) / np.log(2))


def ce_bits_grad(logits, target):
    z = np.asarray(logits, dtype=float)
    p = np.exp(z - z.max())
    p = p / p.sum()
    p[target] -= 1.0
    return p / np.log(2)
'''
CE_MUTANTS = [
    ('nats', 1, 'Returns the loss in nats: the log-sum-exp minus the target logit, never divided by ln 2.',
     CE_SOLUTION.replace('return float((lse - z[target]) / np.log(2))', 'return float(lse - z[target])')),
    ('unstable', 3, 'Takes the log of the sum of exp(z) without subtracting the largest logit, so a logit of 1000 overflows to inf.',
     CE_SOLUTION.replace('    m = z.max()\n    lse = m + np.log(np.exp(z - m).sum())', '    lse = np.log(np.exp(z).sum())')),
    ('sign', 4, 'Returns the one-hot vector minus the softmax, the gradient with its sign flipped.',
     CE_SOLUTION.replace('    p[target] -= 1.0\n    return p / np.log(2)', '    p = -p\n    p[target] += 1.0\n    return p / np.log(2)')),
    ('gradnats', 5, 'Returns softmax minus one-hot, the gradient of the loss in nats, so every entry is ln 2 times too small.',
     CE_SOLUTION.replace('    return p / np.log(2)', '    return p')),
    ('gradunstable', 7, 'Computes the softmax in the gradient as exp(z) over its sum, which is nan once a logit reaches 1000.',
     CE_SOLUTION.replace('    p = np.exp(z - z.max())', '    p = np.exp(z)')),
]


def ce_item():
    rows = [
        (None, 'ce_bits([2.0, 0.0, -1.0], 1)', 'isclose', None, None),
        (None, 'ce_bits([0.0, 0.0, 0.0, 0.0], 2)', 'isclose', None, None),
        (None, '[ce_bits([1000.0, 0.0], 0), ce_bits([0.0, 1000.0], 0)]', 'isclose', None, None),
        (None, 'list(np.sign(ce_bits_grad([2.0, 0.0, -1.0], 0)))', 'equal', None, '[-1.0, 1.0, 1.0]'),
        (None, 'ce_bits_grad([2.0, 0.0, -1.0], 0)', 'isclose', None, None),
        ('z = np.array([0.3, -1.2, 2.0, 0.5]); h = 1e-5; num = np.array([(ce_bits(z + h * e, 1) - ce_bits(z - h * e, 1)) / (2 * h) for e in np.eye(4)]); g = ce_bits_grad(z, 1)',
         'bool(np.max(np.abs(g - num)) <= 1e-6 * np.max(np.abs(g)))', 'equal', None, 'True'),
        (None, 'ce_bits_grad([0.0, 1000.0], 0)', 'isclose', None, None),
    ]
    tests = _tests(CE_PRELUDE, CE_SOLUTION, rows)
    w = {
        'kind': 'code', 'language': 'python', 'starter': CE_STARTER, 'solution': CE_SOLUTION, 'prelude': CE_PRELUDE,
        'examples': _tests(CE_PRELUDE, CE_SOLUTION, [(None, 'ce_bits([0.0, 0.0], 0)', 'isclose', None, None)]),
        'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests. Four check the loss and the gradient on small logits, one by central differences. '
               'Two use a logit of 1000. Numbers are accepted to a relative tolerance of 1e-9.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in CE_MUTANTS],
    }
    return {
        'id': 'f-ce-bits', 'difficulty': 5, 'skills': ['if-cross', 'bp-arrays', 'mi-code'], 'pace': 600,
        'title': 'A loss in bits, and its gradient',
        'prose': 'A classifier gives logits $z$ for its classes. Its loss on the true class $t$ is the cross-entropy of $\\mathrm{softmax}(z)$ at $t$, measured in bits.',
        'question': 'Write `ce_bits(logits, target)`, returning that loss as a float, and `ce_bits_grad(logits, target)`, returning its gradient with respect to the logits as an array. '
                    'Both must work for logits in the thousands.',
        'widget': w,
        'feedback': {
            'correct': 'The loss is the log-sum-exp minus the target logit, over $\\ln 2$. Its gradient is softmax minus one-hot, over $\\ln 2$ again, and both subtract the largest logit first.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': 'The loss is in bits: divide the natural-log loss by $\\ln 2$.',
                'test-3': 'Subtract the largest logit before you exponentiate: $\\log\\sum e^{z} = m + \\log\\sum e^{z - m}$ with $m = \\max z$.',
                'test-4': 'The gradient is softmax minus one-hot: negative at the target, positive elsewhere.',
                'test-5': 'The loss is in bits, so its gradient carries the same $1/\\ln 2$ factor as the loss.',
                'test-7': 'The gradient needs a stable softmax too: subtract the largest logit before you exponentiate.',
            },
        },
        'explain': {'text': 'Bits and nats differ by the factor $\\ln 2$, and the gradient inherits it. Subtracting the largest logit changes nothing in exact arithmetic and keeps every exponent at or below 0.'},
    }


# ------------------------------------------------------------------ C7: a paired, clustered evaluation report
REP_PRELUDE = '''import math


def bits(s):
    """'1101' -> [1, 1, 0, 1]: one result per question, 1 for right."""
    return [int(c) for c in s]


def blocks(n, k):
    """Cluster ids for n questions in runs of k: blocks(6, 3) -> [0, 0, 0, 1, 1, 1]."""
    return [i // k for i in range(n)]
'''
REP_STARTER = '''import math


def gap_report(a, b, clusters):
    # (gap, se_paired, se_cluster, low, high) for the gap A - B on the same questions
    ...


def interval_call(report):
    # 'A', 'B' or 'unclear' from the 95% interval in the report
    ...
'''
REP_SOLUTION = '''import math


def gap_report(a, b, clusters):
    n = len(a)
    d = [x - y for x, y in zip(a, b)]
    gap = sum(d) / n
    var = sum((x - gap) ** 2 for x in d) / (n - 1)
    se_paired = math.sqrt(var / n)
    sums = {}
    for x, g in zip(d, clusters):
        sums[g] = sums.get(g, 0.0) + (x - gap)
    se_cluster = math.sqrt(sum(s * s for s in sums.values())) / n
    return gap, se_paired, se_cluster, gap - 1.96 * se_cluster, gap + 1.96 * se_cluster


def interval_call(report):
    gap, se_paired, se_cluster, low, high = report
    if low > 0:
        return 'A'
    if high < 0:
        return 'B'
    return 'unclear'
'''
REP_MUTANTS = [
    ('sign', 1, 'Takes the differences as b minus a, so the gap has the wrong sign.',
     REP_SOLUTION.replace('d = [x - y for x, y in zip(a, b)]', 'd = [y - x for x, y in zip(a, b)]')),
    ('unpaired', 2, "Combines the two scores' own standard errors as if the models answered different questions.",
     REP_SOLUTION.replace('    var = sum((x - gap) ** 2 for x in d) / (n - 1)\n    se_paired = math.sqrt(var / n)',
                          '    pa, pb = sum(a) / n, sum(b) / n\n    se_paired = math.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n)')),
    ('ddof0', 2, 'Divides the variance of the differences by n instead of n - 1.',
     REP_SOLUTION.replace('/ (n - 1)', '/ n')),
    ('noclusters', 3, 'Ignores the clusters and reports the paired standard error twice.',
     REP_SOLUTION.replace('    se_cluster = math.sqrt(sum(s * s for s in sums.values())) / n', '    se_cluster = se_paired')),
    ('uncentred', 4, 'Adds up the raw differences in each cluster without subtracting the gap first.',
     REP_SOLUTION.replace('sums[g] = sums.get(g, 0.0) + (x - gap)', 'sums[g] = sums.get(g, 0.0) + x')),
    ('naiveci', 5, 'Builds the 95% interval from the paired standard error, not the clustered one.',
     REP_SOLUTION.replace('gap - 1.96 * se_cluster, gap + 1.96 * se_cluster', 'gap - 1.96 * se_paired, gap + 1.96 * se_paired')),
    ('bygap', 6, 'Calls the winner from the sign of the gap alone, so a gap inside its interval still names A.',
     REP_SOLUTION.replace("    if low > 0:\n        return 'A'\n    if high < 0:\n        return 'B'", "    if gap > 0:\n        return 'A'\n    if gap < 0:\n        return 'B'")),
    ('flipped', 7, 'Reads the interval the wrong way round: an interval above 0 returns B.',
     REP_SOLUTION.replace("    if low > 0:\n        return 'A'\n    if high < 0:\n        return 'B'", "    if low > 0:\n        return 'B'\n    if high < 0:\n        return 'A'")),
]

# Data, chosen by search_report_data() below and frozen here. 24 questions in 6 passages of 4.
R1 = ('111011101100111111010110', '110010001100011011000100')   # gap > 0, clusters matter
R2 = ('111100001111000011110000', '111000011110000111100001')   # gap exactly 0, clusters matter
R3 = ('101101100111010011011010', '100101101011010011010010')   # gap > 0, interval spans 0
R4 = ('111111111111111111111011', '000100000010000001000000')   # A clearly
R5 = ('010000100000000100000000', '111111011111111111111111')   # B clearly


def rep_rows():
    def call(i, data):
        return f"a, b = bits('{data[0]}'), bits('{data[1]}')", f'gap_report(a, b, blocks(24, 4))[{i}]'
    s1, c1 = call(0, R1)
    s2, c2 = call(1, R1)
    s3, c3 = call(2, R2)
    s4, c4 = call(2, R1)
    s5 = f"a, b = bits('{R1[0]}'), bits('{R1[1]}')"
    return [
        (s1, c1, 'isclose', None, None),
        (s2, c2, 'isclose', None, None),
        (s3, c3, 'isclose', None, None),
        (s4, c4, 'isclose', None, None),
        (s5, 'list(gap_report(a, b, blocks(24, 4))[3:])', 'isclose', None, None),
        (f"a, b = bits('{R3[0]}'), bits('{R3[1]}')", 'interval_call(gap_report(a, b, blocks(24, 4)))', 'equal', None, None),
        (f"a, b = bits('{R4[0]}'), bits('{R4[1]}')", 'interval_call(gap_report(a, b, blocks(24, 4)))', 'equal', None, None),
        (f"a, b = bits('{R5[0]}'), bits('{R5[1]}')", 'interval_call(gap_report(a, b, blocks(24, 4)))', 'equal', None, None),
    ]


def report_item():
    tests = _tests(REP_PRELUDE, REP_SOLUTION, rep_rows())
    ex = _tests(REP_PRELUDE, REP_SOLUTION, [("a, b = bits('1110'), bits('1000')", 'gap_report(a, b, [0, 0, 1, 1])[0]', 'isclose', None, None)])
    w = {
        'kind': 'code', 'language': 'python', 'starter': REP_STARTER, 'solution': REP_SOLUTION, 'prelude': REP_PRELUDE,
        'examples': ex, 'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests on 24 questions in 6 passages of 4. Five read the report, one number at a time, then the interval. '
               'Three read the verdict: a gap inside its interval, A clearly better and B clearly better. Numbers are accepted to a relative tolerance of 1e-9.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in REP_MUTANTS],
    }
    return {
        'id': 'f-gap-report', 'difficulty': 5, 'skills': ['post-eval', 'ap-critique'], 'pace': 720,
        'title': 'A gap with an honest error bar',
        'prose': 'Two models, A and B, are scored on one set of $n$ questions, which come in passages: questions on one passage share a cluster id. '
                 '`a` and `b` hold 1 for right and 0 for wrong. The prelude gives `bits` and `blocks` to build them.',
        'question': 'Write `gap_report(a, b, clusters)`, returning `(gap, se_paired, se_cluster, low, high)` for the gap A minus B. '
                    '`se_paired` is the sd of the per-question differences, with $n - 1$, over $\\sqrt n$. '
                    'For `se_cluster`, add up each difference minus the gap within each cluster, square the sums, add them, take the root and divide by $n$. '
                    '`low` and `high` are the gap minus and plus 1.96 times `se_cluster`. '
                    "Then write `interval_call(report)`, returning `'A'` when the interval is above 0, `'B'` when it is below 0 and `'unclear'` otherwise.",
        'widget': w,
        'feedback': {
            'correct': 'The gap reads the differences question by question, and the clustered error bar lets questions on one passage move together. The verdict reads the interval, never the sign of the gap alone.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': 'The gap is A minus B: take each difference as `a[i] - b[i]`.',
                'test-2': "Pair the questions: `se_paired` is the sd of the differences `a[i] - b[i]`, dividing by $n - 1$, over $\\sqrt n$. Do not combine the two scores' own errors.",
                'test-3': 'Group the differences by cluster: questions on one passage move together, so `se_cluster` differs from `se_paired`.',
                'test-4': 'Subtract the gap from each difference before you add them up within a cluster.',
                'test-5': 'Build the interval from `se_cluster`, the error bar that respects the passages.',
                'test-6': "A positive gap inside its interval is `'unclear'`: name a winner only when the whole interval is on one side of 0.",
                'test-7': "An interval above 0 means A is better: return `'A'`.",
            },
        },
        'explain': {'text': 'Pairing removes the noise of which questions were drawn; clustering puts back the fact that questions on one passage are not independent. Report the gap with the error bar that respects both.'},
    }


def search_report_data(seed=0):
    """How R1 to R5 were chosen (kept for the record; make_exam.py does not call it)."""
    rng = np.random.default_rng(seed)
    ns = _run(REP_PRELUDE, REP_SOLUTION)
    cl = ns['blocks'](24, 4)
    while True:
        a = ''.join(str(int(x)) for x in rng.random(24) < 0.7)
        b = ''.join(str(int(x)) for x in rng.random(24) < 0.4)
        r = ns['gap_report'](ns['bits'](a), ns['bits'](b), cl)
        if r[0] > 0 and abs(r[1] - r[2]) > 0.01:
            return a, b, r


# ------------------------------------------------------------------ D3: activation patching against two baselines
PATCH_PRELUDE = '''import numpy as np

EMB = {"Ann": [1.0, 0.0, 0.5, 0.0], "Bo": [0.0, 1.0, 0.0, 0.5], "Cy": [0.5, 0.0, 0.0, 1.0],
       "met": [0.2, 0.1, 0.0, 0.3], "then": [0.0, 0.3, 0.2, 0.1], "thanked": [0.1, 0.2, 0.4, 0.0]}
W = {"h0": np.array([[-0.5, -1.0, -0.9, -0.1], [-0.6, -0.1, 0.8, 0.6], [0.7, 0.9, 0.3, -0.1], [-0.9, 0.4, -0.8, -0.4]]),
     "h1": np.array([[-0.4, 0.9, 0.7, -0.5], [-0.3, 0.0, -0.9, -1.0], [0.1, 0.0, 0.3, 0.8], [-0.7, 0.8, -0.6, 0.8]]),
     "h2": np.array([[-0.7, -0.2, 0.5, -0.6], [-0.8, -0.5, -0.3, 0.8], [-0.5, 0.4, 0.7, -1.0], [-0.5, 0.8, 0.2, -0.7]])}
U = {"Ann": np.array([1.5, -0.5, 0.8, 0.2]), "Bo": np.array([-0.4, 1.4, 0.1, 0.9]), "Cy": np.array([0.3, 0.2, -0.6, 1.3])}
HEADS = ["h0", "h1", "h2"]


def run(tokens, patch=None):
    """Logits at the last position and each head's output there. patch maps a head's name to a vector
    that replaces that head's output; heads that read it then see the patched vector."""
    patch = patch or {}
    x = sum((k + 1) / len(tokens) * np.array(EMB[t]) for k, t in enumerate(tokens))
    acts = {}
    acts["h0"] = np.array(patch["h0"]) if "h0" in patch else np.tanh(W["h0"] @ x)
    acts["h1"] = np.array(patch["h1"]) if "h1" in patch else np.tanh(W["h1"] @ x)
    acts["h2"] = np.array(patch["h2"]) if "h2" in patch else np.tanh(W["h2"] @ (x + acts["h1"]))
    resid = x + acts["h0"] + acts["h1"] + acts["h2"]
    return {t: float(u @ resid) for t, u in U.items()}, acts


CLEAN = ["Ann", "met", "Bo", "then", "thanked"]
CORRUPT = ["Cy", "met", "Bo", "then", "thanked"]
'''
PATCH_STARTER = '''def logit_diff(logits, good, bad):
    # good's logit minus bad's
    ...


def share(ld_patched, ld_clean, ld_corrupt):
    # the share of the clean-minus-corrupt difference that the patch restores
    ...


def recovered(clean, corrupt, good, bad):
    # {head: share} for each head in HEADS, pasting that head's clean output into the corrupted run
    ...
'''
PATCH_SOLUTION = '''def logit_diff(logits, good, bad):
    return logits[good] - logits[bad]


def share(ld_patched, ld_clean, ld_corrupt):
    return (ld_patched - ld_corrupt) / (ld_clean - ld_corrupt)


def recovered(clean, corrupt, good, bad):
    clean_logits, clean_acts = run(clean)
    corrupt_logits, _ = run(corrupt)
    ld_clean = logit_diff(clean_logits, good, bad)
    ld_corrupt = logit_diff(corrupt_logits, good, bad)
    out = {}
    for h in HEADS:
        patched, _ = run(corrupt, patch={h: clean_acts[h]})
        out[h] = share(logit_diff(patched, good, bad), ld_clean, ld_corrupt)
    return out
'''
PATCH_MUTANTS = [
    ('reversed', 1, "Returns bad's logit minus good's.",
     PATCH_SOLUTION.replace('    return logits[good] - logits[bad]', '    return logits[bad] - logits[good]')),
    ('nobase', 2, 'Divides the patched difference by the clean one, with no corrupted baseline.',
     PATCH_SOLUTION.replace('    return (ld_patched - ld_corrupt) / (ld_clean - ld_corrupt)', '    return ld_patched / ld_clean')),
    ('direction', 3, "Pastes the head's corrupted output into the clean run, the other direction of patching.",
     PATCH_SOLUTION.replace('    clean_logits, clean_acts = run(clean)\n    corrupt_logits, _ = run(corrupt)',
                            '    clean_logits, _ = run(clean)\n    corrupt_logits, corrupt_acts = run(corrupt)')
     .replace('        patched, _ = run(corrupt, patch={h: clean_acts[h]})', '        patched, _ = run(clean, patch={h: corrupt_acts[h]})')),
    ('cumulative', 4, 'Keeps one patch dictionary across the loop, so each head is patched together with the heads before it.',
     PATCH_SOLUTION.replace('    out = {}\n    for h in HEADS:\n        patched, _ = run(corrupt, patch={h: clean_acts[h]})',
                            '    out = {}\n    patch = {}\n    for h in HEADS:\n        patch[h] = clean_acts[h]\n        patched, _ = run(corrupt, patch=patch)')),
    ('direct', 5, "Adds the head's direct effect on the logit difference without rerunning the model, so a head read by a later head loses its indirect effect.",
     PATCH_SOLUTION.replace('    corrupt_logits, _ = run(corrupt)', '    corrupt_logits, corrupt_acts = run(corrupt)')
     .replace('        patched, _ = run(corrupt, patch={h: clean_acts[h]})\n        out[h] = share(logit_diff(patched, good, bad), ld_clean, ld_corrupt)',
              '        direct = float((U[good] - U[bad]) @ (clean_acts[h] - corrupt_acts[h]))\n        out[h] = share(ld_corrupt + direct, ld_clean, ld_corrupt)')),
]


def patch_rows():
    return [
        (None, "logit_diff({'Ann': 2.5, 'Bo': -1.0, 'Cy': 0.3}, 'Ann', 'Bo')", 'isclose', None, '3.5'),
        (None, 'share(1.0, 4.0, -2.0)', 'isclose', None, '0.5'),
        (None, "recovered(CLEAN, CORRUPT, 'Ann', 'Cy')['h0']", 'isclose', None, None),
        (None, "recovered(CLEAN, CORRUPT, 'Ann', 'Cy')['h2']", 'isclose', None, None),
        (None, "recovered(CLEAN, CORRUPT, 'Ann', 'Cy')['h1']", 'isclose', None, None),
        (None, "recovered(['Bo', 'then', 'Ann', 'met'], ['Bo', 'then', 'Cy', 'met'], 'Ann', 'Cy')", 'isclose', None, None),
    ]


def patch_item():
    tests = _tests(PATCH_PRELUDE, PATCH_SOLUTION, patch_rows())
    w = {
        'kind': 'code', 'language': 'python', 'starter': PATCH_STARTER, 'solution': PATCH_SOLUTION, 'prelude': PATCH_PRELUDE,
        'examples': [{'call': "logit_diff({'Ann': 1.0, 'Cy': 0.25}, 'Ann', 'Cy')", 'compare': 'isclose', 'expect': '0.75'}],
        'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests. One checks the logit difference and one the share on given numbers. '
               'Three patch each head of the model on the clean and corrupted prompts, one test a head, and one patches a second pair of prompts. '
               'Numbers are accepted to a relative tolerance of 1e-9.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in PATCH_MUTANTS],
    }
    return {
        'id': 'f-patch-heads', 'difficulty': 5, 'skills': ['ip-causal', 'ip-stream', 'ap-read'], 'pace': 720,
        'title': 'Patching, measured from both ends',
        'prose': 'The prelude holds a small model with three heads. `run(tokens, patch)` returns the logits at the last position and each head\'s output, '
                 'and `patch` replaces a head\'s output with a given vector. Head `h2` reads `h1`\'s output, so a patch to `h1` reaches the logits two ways. '
                 '`CORRUPT` is `CLEAN` with `Cy` in place of `Ann`. The logit difference `Ann` minus `Cy` is 1.6526 on `CLEAN` and 0.4010 on `CORRUPT`.',
        'question': 'Write `logit_diff(logits, good, bad)`, then `share(ld_patched, ld_clean, ld_corrupt)`, the share of the clean-minus-corrupt difference a patch restores. '
                    'Then write `recovered(clean, corrupt, good, bad)`, returning `{head: share}` for each head in `HEADS`. '
                    "For each head, rerun the corrupted prompt with only that head's clean output pasted in.",
        'widget': w,
        'feedback': {
            'correct': 'Each share is measured from the corrupted run and scaled by the whole difference, one head at a time, with the model rerun so later heads see the patch.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': "The logit difference is good's logit minus bad's.",
                'test-2': 'Measure both differences from the corrupted run: (patched minus corrupt) over (clean minus corrupt).',
                'test-3': "Paste the head's clean output into the corrupted run, not the corrupted output into the clean run.",
                'test-4': 'Patch one head at a time: start each run with a fresh patch holding only that head.',
                'test-5': "Rerun the model with the patch. `h2` reads `h1`, so `h1`'s effect on the logits is more than its own dot product with the unembedding.",
            },
        },
        'explain': {'text': 'A share means something only between its two anchors, the corrupted run at 0 and the clean run at 1. '
                            'Patching reruns the model, so it counts a head\'s effect through later heads, which direct attribution misses.'},
    }
