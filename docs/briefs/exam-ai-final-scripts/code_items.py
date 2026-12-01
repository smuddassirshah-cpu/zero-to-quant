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


# ------------------------------------------------------------------ A8: the entropy of a softmax policy in bits, and its gradient
ENT_PRELUDE = 'import numpy as np\n'
ENT_STARTER = '''import numpy as np


def entropy_from_logits(logits):
    # the entropy, in bits, of softmax(logits); stable for logits in the thousands
    ...


def entropy_from_logits_grad(logits):
    # the gradient of entropy_from_logits(logits) with respect to the logits, as an array
    ...
'''
ENT_SOLUTION = '''import numpy as np


def _log2_chances(logits):
    z = np.asarray(logits, dtype=float)
    m = z.max()
    return (z - m - np.log(np.exp(z - m).sum())) / np.log(2)


def entropy_from_logits(logits):
    lp = _log2_chances(logits)
    return float(-(np.exp2(lp) * lp).sum())


def entropy_from_logits_grad(logits):
    lp = _log2_chances(logits)
    p = np.exp2(lp)
    h = -(p * lp).sum()
    return -p * (lp + h)
'''
_ENT_NAIVE = '''def entropy_from_logits(logits):
    z = np.asarray(logits, dtype=float)
    p = np.exp(z - z.max())
    p = p / p.sum()
    return float(-(p * np.log2(p)).sum())
'''
_ENT_NAIVE_GRAD = '''def entropy_from_logits_grad(logits):
    z = np.asarray(logits, dtype=float)
    p = np.exp(z - z.max())
    p = p / p.sum()
    lp = np.log2(p)
    h = -(p * lp).sum()
    return -p * (lp + h)
'''
_ENT_H = '''def entropy_from_logits(logits):
    lp = _log2_chances(logits)
    return float(-(np.exp2(lp) * lp).sum())
'''
_ENT_G = '''def entropy_from_logits_grad(logits):
    lp = _log2_chances(logits)
    p = np.exp2(lp)
    h = -(p * lp).sum()
    return -p * (lp + h)
'''
ENT_MUTANTS = [
    ('nats', 1, 'Returns the entropy in nats: the bits are multiplied back by ln 2.',
     ENT_SOLUTION.replace('    return float(-(np.exp2(lp) * lp).sum())', '    return float(-(np.exp2(lp) * lp).sum() * np.log(2))')),
    ('logp', 3, 'Takes log2 of the softmax itself, so a chance that underflows to 0 gives 0 times -inf, which is nan.',
     ENT_SOLUTION.replace(_ENT_H, _ENT_NAIVE)),
    ('noH', 4, 'Returns -p log2 p as the gradient, leaving out the + H term.',
     ENT_SOLUTION.replace('    return -p * (lp + h)', '    return -p * lp')),
    ('sign', 5, 'Returns p (log2 p + H), the gradient with its sign flipped.',
     ENT_SOLUTION.replace('    return -p * (lp + h)', '    return p * (lp + h)')),
    ('gradnats', 5, 'Uses natural logs inside the gradient, so every entry is ln 2 times too large.',
     ENT_SOLUTION.replace('    return -p * (lp + h)', '    return -p * (lp + h) * np.log(2)')),
    ('gradlogp', 7, 'Takes log2 of the softmax inside the gradient, which is nan once a chance underflows to 0.',
     ENT_SOLUTION.replace(_ENT_G, _ENT_NAIVE_GRAD)),
]


def ent_rows():
    return [
        (None, 'entropy_from_logits([0.0, 0.0, 0.0, 0.0])', 'isclose', None, None),
        (None, 'entropy_from_logits([2.0, 0.0, -1.0])', 'isclose', None, None),
        (None, '[entropy_from_logits([1000.0, 0.0]), entropy_from_logits([1000.0, 1000.0, 0.0])]', 'isclose', None, '[0.0, 1.0]'),
        (None, 'entropy_from_logits_grad([0.5, 0.5, 0.5])', 'isclose', None, '[0.0, 0.0, 0.0]'),
        (None, 'entropy_from_logits_grad([2.0, 0.0, -1.0])', 'isclose', None, None),
        ('z = np.array([0.3, -1.2, 2.0, 0.5]); h = 1e-5; num = np.array([(entropy_from_logits(z + h * e) - entropy_from_logits(z - h * e)) / (2 * h) for e in np.eye(4)]); g = entropy_from_logits_grad(z)',
         'bool(np.max(np.abs(g - num)) <= 1e-6 * np.max(np.abs(g)))', 'equal', None, 'True'),
        (None, 'entropy_from_logits_grad([1000.0, 1000.0, 0.0])', 'isclose', None, '[0.0, 0.0, 0.0]'),
    ]


def ent_item():
    tests = _tests(ENT_PRELUDE, ENT_SOLUTION, ent_rows())
    w = {
        'kind': 'code', 'language': 'python', 'starter': ENT_STARTER, 'solution': ENT_SOLUTION, 'prelude': ENT_PRELUDE,
        'examples': _tests(ENT_PRELUDE, ENT_SOLUTION, [(None, 'entropy_from_logits([0.0, 0.0])', 'isclose', None, None)]),
        'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests. Three check the entropy: two on small logits, one with logits of 1000. '
               'Four check the gradient: three on small logits, one of them by central differences, and one with logits of 1000. '
               'Numbers are accepted to a relative tolerance of 1e-9, or within 1e-12 of 0.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in ENT_MUTANTS],
    }
    return {
        'id': 'f-entropy-bonus', 'difficulty': 5, 'skills': ['if-surprise', 'rl-pg', 'bp-arrays', 'mi-code'], 'pace': 600,
        'title': 'An entropy bonus, in bits',
        'prose': 'RL fine-tuning often adds an entropy bonus to the reward, so the policy keeps trying different tokens. '
                 'The policy gives logits $z$ and chances $p = \\mathrm{softmax}(z)$. Its entropy in bits is $H = -\\sum_j p_j \\log_2 p_j$, '
                 'and $\\partial H/\\partial z_j = -p_j(\\log_2 p_j + H)$.',
        'question': 'Write `entropy_from_logits(logits)`, returning $H$ as a float, and `entropy_from_logits_grad(logits)`, returning the gradient as an array from the formula. '
                    'Both must work for logits in the thousands, where some chances underflow to 0.',
        'widget': w,
        'feedback': {
            'correct': 'Both functions take $\\log_2 p$ from the log-sum-exp, so a class whose chance underflows adds 0 times a finite number. '
                       'The gradient is 0 when all logits are equal, where the entropy is largest.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': 'The entropy is in bits: use $\\log_2$, or divide the natural-log entropy by $\\ln 2$.',
                'test-3': 'A chance that underflows to 0 has no log: take $\\log p = z - \\log\\sum e^{z}$ from the log-sum-exp, never the log of the softmax.',
                'test-4': 'The gradient is $-p_j(\\log_2 p_j + H)$: keep the $+H$, which makes it 0 when every logit is equal.',
                'test-5': 'Check the sign and the units: $\\partial H/\\partial z_j = -p_j(\\log_2 p_j + H)$, with both logs in bits.',
                'test-7': 'The gradient needs $\\log_2 p$ too: take it from the log-sum-exp, so a class with chance 0 adds 0, not nan.',
            },
        },
        'explain': {'text': 'A class with chance 0 adds nothing to the entropy, but $\\log_2 0$ turns that nothing into nan. '
                            'Working in log-chances keeps every term finite, the same trick that keeps a cross-entropy stable.'},
    }


# ------------------------------------------------------------------ C7: a league of models against one base, with a Bonferroni line
LG_PRELUDE = '''import math
from statistics import NormalDist


def bits(s):
    """'1101' -> [1, 1, 0, 1]: one result per question, 1 for right."""
    return [int(c) for c in s]


def se_cluster(d, clusters):
    """The clustered standard error of the mean of d: within each cluster add up d[i] minus the mean,
    square each cluster's sum, add the squares, take the root and divide by len(d)."""
    n = len(d)
    m = sum(d) / n
    sums = {}
    for x, g in zip(d, clusters):
        sums[g] = sums.get(g, 0.0) + (x - m)
    return math.sqrt(sum(s * s for s in sums.values())) / n
'''
LG_STARTER = '''import math
from statistics import NormalDist


def z_line(m):
    # the two-sided z line for m comparisons that keeps the chance of any false call at 5%
    ...


def league(base, models, clusters):
    # {name: (gap, low, high, verdict)} for each model in models against base, on the same questions
    ...
'''
LG_SOLUTION = '''import math
from statistics import NormalDist


def z_line(m):
    return NormalDist().inv_cdf(1 - 0.05 / (2 * m))


def league(base, models, clusters):
    z = z_line(len(models))
    out = {}
    for name, a in models.items():
        d = [x - y for x, y in zip(a, base)]
        gap = sum(d) / len(d)
        half = z * se_cluster(d, clusters)
        low, high = gap - half, gap + half
        if low > 0:
            verdict = 'better'
        elif high < 0:
            verdict = 'worse'
        else:
            verdict = 'unclear'
        out[name] = (gap, low, high, verdict)
    return out
'''
_LG_VERDICT = """        if low > 0:
            verdict = 'better'
        elif high < 0:
            verdict = 'worse'
        else:
            verdict = 'unclear'"""
LG_MUTANTS = [
    ('onesided', 1, 'Puts the whole 5% over m in one tail, so the line is too low.',
     LG_SOLUTION.replace('inv_cdf(1 - 0.05 / (2 * m))', 'inv_cdf(1 - 0.05 / m)')),
    ('nobonf', 2, 'Returns the single-test line 1.96 whatever the number of comparisons.',
     LG_SOLUTION.replace('inv_cdf(1 - 0.05 / (2 * m))', 'inv_cdf(0.975)')),
    ('sign', 3, 'Takes each difference as base minus model, so every gap has the wrong sign.',
     LG_SOLUTION.replace('d = [x - y for x, y in zip(a, base)]', 'd = [y - x for x, y in zip(a, base)]')),
    ('paired', 4, 'Builds the bar from the plain paired standard error, ignoring the passages.',
     LG_SOLUTION.replace('half = z * se_cluster(d, clusters)', 'half = z * math.sqrt(sum((x - gap) ** 2 for x in d) / (len(d) - 1) / len(d))')),
    ('withbase', 4, 'Counts the base as one of the comparisons, so the line is for m + 1.',
     LG_SOLUTION.replace('z = z_line(len(models))', 'z = z_line(len(models) + 1)')),
    ('flat', 4, 'Uses 1.96 for the bar inside league instead of the line for m comparisons.',
     LG_SOLUTION.replace('z = z_line(len(models))', 'z = 1.96')),
    ('flipped', 5, 'Reads the interval the wrong way round: an interval above 0 returns worse.',
     LG_SOLUTION.replace(_LG_VERDICT, _LG_VERDICT.replace("'better'", "'TMP'").replace("'worse'", "'better'").replace("'TMP'", "'worse'"))),
    ('bysign', 6, 'Calls the verdict from the sign of the gap alone, so a positive gap inside its interval still says better.',
     LG_SOLUTION.replace(_LG_VERDICT, _LG_VERDICT.replace('if low > 0', 'if gap > 0').replace('elif high < 0', 'elif gap < 0'))),
    ('gapworse', 7, 'Calls worse whenever the gap is negative, even when its interval reaches above 0.',
     LG_SOLUTION.replace(_LG_VERDICT, _LG_VERDICT.replace('elif high < 0', 'elif gap < 0'))),
    ('zeroline', 10, 'Calls a model better when the bottom of its interval is 0 or more, so a model identical to the base is called better.',
     LG_SOLUTION.replace('        if low > 0:', '        if low >= 0:')),
    ('twocase', 8, 'Returns only better or unclear, so a model clearly worse than the base is never called.',
     LG_SOLUTION.replace(_LG_VERDICT, "        if low > 0:\n            verdict = 'better'\n        else:\n            verdict = 'unclear'")),
]

# Data, chosen by a seeded search (scratch) and frozen here: 24 questions in 6 passages of 5, 3, 4, 2, 6 and 4,
# with ids that are neither in order nor consecutive. P clearly better, Q clears 1.96 but not the line for 4,
# R a negative gap inside its interval, S clearly worse.
LG_CL = [11, 11, 11, 11, 11, 4, 4, 4, 8, 8, 8, 8, 1, 1, 15, 15, 15, 15, 15, 15, 6, 6, 6, 6]
LG_BASE = '100001100010110010001111'
LG_P = '101111111111111111111111'
LG_Q = '001110111111111011111101'
LG_R = '110100001110101000001000'
LG_S = '000000010000010000000000'
LG_CL2 = [2, 2, 2, 0, 0, 0, 0, 5, 5, 5, 3, 3, 3, 3, 3, 1, 1, 1]
LG_BASE2 = '110100110011101001'
LG_A2 = '111110111011111101'
LG_B2 = '100100010001100001'


def lg_rows():
    s = (f"base = bits('{LG_BASE}'); models = {{'P': bits('{LG_P}'), 'Q': bits('{LG_Q}'), 'R': bits('{LG_R}'), 'S': bits('{LG_S}')}}; "
         f'cl = {LG_CL}')
    s2 = f"base = bits('{LG_BASE2}'); models = {{'A': bits('{LG_A2}'), 'B': bits('{LG_B2}')}}; cl = {LG_CL2}"
    s3 = f"base = bits('{LG_BASE}'); models = {{'Z': list(base)}}; cl = {LG_CL}"
    return [
        (None, 'z_line(1)', 'isclose', None, None),
        (None, 'z_line(4)', 'isclose', None, None),
        (s, "league(base, models, cl)['P'][0]", 'isclose', None, None),
        (s, "list(league(base, models, cl)['Q'][1:3])", 'isclose', None, None),
        (s, "league(base, models, cl)['P'][3]", 'equal', None, None),
        (s, "league(base, models, cl)['Q'][3]", 'equal', None, None),
        (s, "league(base, models, cl)['R'][3]", 'equal', None, None),
        (s, "league(base, models, cl)['S'][3]", 'equal', None, None),
        (s2, 'league(base, models, cl)', 'isclose', None, None),
        (s3, "league(base, models, cl)['Z']", 'isclose', None, None),
    ]


def league_item():
    tests = _tests(LG_PRELUDE, LG_SOLUTION, lg_rows())
    ex = _tests(LG_PRELUDE, LG_SOLUTION, [(None, 'z_line(2)', 'isclose', None, None)])
    w = {
        'kind': 'code', 'language': 'python', 'starter': LG_STARTER, 'solution': LG_SOLUTION, 'prelude': LG_PRELUDE,
        'examples': ex, 'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests. Two check `z_line`. Six read one league of four models on 24 questions in 6 passages of unequal size: '
               'a gap, an interval, then the four verdicts. Two read whole leagues: two models on other questions, then one model that copies the base. '
               'Numbers are accepted to a relative tolerance of 1e-9.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in LG_MUTANTS],
    }
    return {
        'id': 'f-league-table', 'difficulty': 5, 'skills': ['post-eval', 'ap-critique', 'nt-experiment'], 'pace': 720,
        'title': 'Four challengers, one base',
        'prose': 'A lab compares several new models with its current one, `base`, on the same questions. The questions come in passages, and questions on one passage share a cluster id. '
                 'Each list holds 1 for right and 0 for wrong. The prelude gives `bits`, which builds a list from a string, and `se_cluster(d, clusters)`, '
                 'the clustered standard error of the mean of `d`. `NormalDist().inv_cdf` gives normal quantiles.',
        'question': 'Write `z_line(m)`: the line a two-sided test at level $0.05/m$ uses, which keeps the chance of any false call across $m$ comparisons at 5% (Bonferroni). '
                    'Then write `league(base, models, clusters)`, where `models` maps each name to its list. For each model return `(gap, low, high, verdict)`: '
                    'the mean of its per-question difference from `base`, then the gap minus and plus `z_line(m)` times `se_cluster` of those differences, with $m$ the number of models. '
                    "The verdict is `'better'` when the interval is above 0, `'worse'` when it is below 0 and `'unclear'` otherwise.",
        'widget': w,
        'feedback': {
            'correct': 'Each gap is read question by question with a bar that respects the passages, and the bar widens with the number of models, '
                       'so one lucky comparison among four does not become a false win.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': 'A two-sided test puts half its level in each tail: take the quantile at $1 - 0.05/(2m)$, not $1 - 0.05/m$.',
                'test-2': 'Divide the 5% by the number of comparisons $m$ before you take the quantile: the line must rise as more models are compared.',
                'test-3': 'The gap is the model minus the base: take each difference as `a[i] - base[i]`.',
                'test-4': 'Build the bar from `se_cluster` of the differences, times `z_line(m)` with $m$ the number of models compared; the base is not one of them.',
                'test-5': "An interval above 0 means the model beats the base: return `'better'`.",
                'test-6': "A positive gap whose interval reaches below 0 is `'unclear'`: with four models the wider line decides, not the sign of the gap.",
                'test-7': "A negative gap inside its interval is `'unclear'` too: call `'worse'` only when the whole interval is below 0.",
                'test-10': "A model that copies the base has the interval 0 to 0, which is not above 0: call it `'better'` only when the bottom of the interval is above 0, not when it equals 0.",
                'test-8': "An interval wholly below 0 means the model is worse than the base: return `'worse'`.",
            },
        },
        'explain': {'text': 'Each extra model is one more chance of a lucky gap, so a league needs a wider line than a single comparison. '
                            'Here Q clears 1.96 but not the line for four models, so it stays unclear.'},
    }


# ------------------------------------------------------------------ D3: two paths from one head (path patching)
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
    z = resid / np.sqrt((resid ** 2).mean())  # a final norm, then one row of U per token
    return {t: float(u @ z) for t, u in U.items()}, acts


CLEAN = ["Ann", "met", "Bo", "then", "thanked"]
CORRUPT = ["Cy", "met", "Bo", "then", "thanked"]
'''


PATHS_PRELUDE = PATCH_PRELUDE + '''

def logit_diff(logits, good, bad):
    return logits[good] - logits[bad]


def share(ld_patched, ld_clean, ld_corrupt):
    """The share of the clean-minus-corrupt difference that a patched run restores."""
    return (ld_patched - ld_corrupt) / (ld_clean - ld_corrupt)
'''
PATHS_STARTER = '''def h1_paths(clean, corrupt, good, bad):
    # (total, direct, via) shares that h1's clean output restores, each from one rerun of the corrupted prompt
    ...
'''
PATHS_SOLUTION = '''def h1_paths(clean, corrupt, good, bad):
    clean_logits, clean_acts = run(clean)
    corrupt_logits, corrupt_acts = run(corrupt)
    ld_clean = logit_diff(clean_logits, good, bad)
    ld_corrupt = logit_diff(corrupt_logits, good, bad)
    total_logits, total_acts = run(corrupt, patch={"h1": clean_acts["h1"]})
    direct_logits, _ = run(corrupt, patch={"h1": clean_acts["h1"], "h2": corrupt_acts["h2"]})
    via_logits, _ = run(corrupt, patch={"h2": total_acts["h2"]})
    return tuple(share(logit_diff(lg, good, bad), ld_clean, ld_corrupt) for lg in (total_logits, direct_logits, via_logits))
'''
PATHS_MUTANTS = [
    ('direction', 1, "Pastes h1's corrupted output into the clean run for the total, the other direction of patching.",
     PATHS_SOLUTION.replace('    total_logits, total_acts = run(corrupt, patch={"h1": clean_acts["h1"]})',
                            '    total_logits, total_acts = run(clean, patch={"h1": corrupt_acts["h1"]})')),
    ('nofreeze', 2, "Patches h1 for the direct path without holding h2, so h2 rereads the patch and direct equals total.",
     PATHS_SOLUTION.replace('patch={"h1": clean_acts["h1"], "h2": corrupt_acts["h2"]}', 'patch={"h1": clean_acts["h1"]}')),
    ('freezeclean', 2, "Holds h2 at its output on the clean prompt for the direct path, not at its corrupted output.",
     PATHS_SOLUTION.replace('patch={"h1": clean_acts["h1"], "h2": corrupt_acts["h2"]}', 'patch={"h1": clean_acts["h1"], "h2": clean_acts["h2"]}')),
    ('viaclean', 3, "Gives h2 its output from the clean prompt for the via path, which also carries the clean prompt's other changes.",
     PATHS_SOLUTION.replace('patch={"h2": total_acts["h2"]}', 'patch={"h2": clean_acts["h2"]}')),
    ('viasub', 3, 'Takes via as total minus direct, with no third rerun, which is wrong once a final norm sits after the stream.',
     PATHS_SOLUTION.replace('    return tuple(share(logit_diff(lg, good, bad), ld_clean, ld_corrupt) for lg in (total_logits, direct_logits, via_logits))',
                            '    t, d = (share(logit_diff(lg, good, bad), ld_clean, ld_corrupt) for lg in (total_logits, direct_logits))\n    return t, d, t - d')),
    ('globals', 5, 'Runs the global CLEAN and CORRUPT prompts instead of the arguments.',
     PATHS_SOLUTION.replace('run(clean)', 'run(CLEAN)').replace('run(corrupt', 'run(CORRUPT')),
    ('tokens', 4, "Hard-codes 'Ann' and 'Cy' as the good and bad tokens.",
     PATHS_SOLUTION.replace('_logits, good, bad)', "_logits, 'Ann', 'Cy')").replace('logit_diff(lg, good, bad)', "logit_diff(lg, 'Ann', 'Cy')")),
]


def paths_rows():
    return [
        (None, "h1_paths(CLEAN, CORRUPT, 'Ann', 'Cy')[0]", 'isclose', None, None),
        (None, "h1_paths(CLEAN, CORRUPT, 'Ann', 'Cy')[1]", 'isclose', None, None),
        (None, "h1_paths(CLEAN, CORRUPT, 'Ann', 'Cy')[2]", 'isclose', None, None),
        (None, "h1_paths(CLEAN, CORRUPT, 'Ann', 'Bo')", 'isclose', None, None),
        (None, "h1_paths(['Bo', 'met', 'Ann', 'then', 'thanked'], ['Bo', 'met', 'Cy', 'then', 'thanked'], 'Bo', 'Cy')", 'isclose', None, None),
        (None, "h1_paths(['Cy', 'met', 'Ann'], ['Cy', 'met', 'Bo'], 'Ann', 'Bo')", 'isclose', None, None),
    ]


def paths_item():
    tests = _tests(PATHS_PRELUDE, PATHS_SOLUTION, paths_rows())
    w = {
        'kind': 'code', 'language': 'python', 'starter': PATHS_STARTER, 'solution': PATHS_SOLUTION, 'prelude': PATHS_PRELUDE,
        'examples': [{'call': "share(1.0, 5.0, -1.0)", 'compare': 'isclose', 'expect': '0.3333333333333333'}],
        'tests': tests,
        'how': f'Submit runs {len(tests)} hidden tests. Three read the total, direct and via shares on `CLEAN` and `CORRUPT`, one test each. '
               'One reads them for other good and bad tokens, and two run other prompt pairs. '
               'Numbers are accepted to a relative tolerance of 1e-9.',
        'mutants': [{'source': src, 'test': t, 'symptom': s} for _, t, s, src in PATHS_MUTANTS],
    }
    return {
        'id': 'f-two-paths', 'difficulty': 5, 'skills': ['ip-causal', 'ip-stream', 'ap-read'], 'pace': 720,
        'title': 'Two paths from one head',
        'prose': "The prelude holds a small model with three heads. `run(tokens, patch)` returns the logits at the last position and each head's output there. "
                 "`patch` maps a head to a vector that replaces its output, and a head that reads it sees the patched vector. "
                 "Head `h2` reads `h1`'s output, so `h1` reaches the logits two ways: through the stream and through `h2`. A final norm sits between the stream and the logits. "
                 'The prelude also gives `logit_diff` and `share`. `CORRUPT` is `CLEAN` with `Cy` in place of `Ann`, '
                 'and the logit difference `Ann` minus `Cy` is 2.0273 on `CLEAN` and 0.4998 on `CORRUPT`.',
        'question': "Write `h1_paths(clean, corrupt, good, bad)`, returning the shares `(total, direct, via)` that `h1`'s clean output restores, each from one rerun of the corrupted prompt. "
                    "Total: paste in `h1`'s clean output. Direct: paste it in, but hold `h2` at its output from the plain corrupted run. "
                    "Via: leave `h1` corrupted, and give `h2` the output it had in the total run.",
        'widget': w,
        'feedback': {
            'correct': 'Holding `h2` fixed leaves only the path through the stream, and feeding `h2` its total-run output leaves only the path through it. '
                       'The two shares need not add up to the total, because the final norm makes the logits nonlinear in the stream.',
            'generic': 'Read the first failing test.',
            'byKey': {
                'test-1': "Paste `h1`'s clean output into the corrupted run, not the corrupted output into the clean run.",
                'test-2': 'For the direct path hold `h2` at its output from the plain corrupted run, so only the stream sees the clean `h1`.',
                'test-3': 'For the via path rerun the corrupted prompt, giving `h2` its output from the total run. Do not take it from the clean prompt, and do not subtract the direct share from the total.',
                'test-4': 'Use the good and bad tokens passed in, not `Ann` and `Cy`.',
                'test-5': 'Use the prompts passed in, not `CLEAN` and `CORRUPT`.',
            },
        },
        'explain': {'text': "Path patching splits one head's effect by the route it takes. On these prompts about half of `h1`'s share flows through `h2`, "
                            "which a reading of `h1`'s own output alone would miss."},
    }
