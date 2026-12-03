"""Recompute every AI figures warm-up answer from its drawn fields alone (docs/briefs/ai-warmup.md, Content).

Run: <scratchpad>/venv/bin/python docs/reports/warmup-ai-numbers.py [--seeds 200]
Reads `node tools/figures-sample.mjs --json --seeds n` and, for every draw, works the answer out again in exact
arithmetic (fractions, integer powers, integer square roots) without figures.js. It also fills each template again
from the fields and compares the text, checks every numeral in the prompt is a field or a template literal, checks
the ranges stay mental, and checks that each template's notation is the host lesson's (a token found in its file).
Exits 1 on any failure.
"""
import json
import math
import os
import re
import subprocess
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.normpath(os.path.join(HERE, '..', '..', 'app'))
SEEDS = int(sys.argv[sys.argv.index('--seeds') + 1]) if '--seeds' in sys.argv else 200

cfg = json.load(open(os.path.join(APP, 'content', 'warmup-ai.json'), encoding='utf-8'))
by_id = {e['id']: e for e in cfg['kinds']}
out = subprocess.run(['node', 'tools/figures-sample.mjs', '--json', '--seeds', str(SEEDS)], cwd=APP,
                     capture_output=True, text=True, check=True).stdout
items = json.loads(out)['items']
fails = []


def fail(msg):
    if len(fails) < 30:
        print('FAIL', msg)
    fails.append(msg)


# Bytes per parameter as gpt/l19-what-fits states them (not read from the file): bf16 2, float32 4, 8-bit 1
DTYPE_BYTES = {'bf16': 2, 'float32': 4, '8-bit': 1}
GB = 10 ** 9  # "A GB here is 10^9 bytes" (gpt l19, screen 1)


def exp2_of(n):
    """k with 2^k = n, by repeated halving; None when n is not a power of two"""
    k = 0
    while n > 1 and n % 2 == 0:
        n //= 2
        k += 1
    return k if n == 1 else None


def in_range(x, r):
    return r[0] <= x <= r[1]


def recompute(e, f):
    kind = e['kind']
    if kind == 'pow2':
        assert in_range(f['k'], e['k'])
        return Fraction(2) ** f['k']
    if kind in ('log2', 'surprisal'):
        assert in_range(f['k'], e['k'])
        if kind == 'log2':
            k = exp2_of(f['N'])                     # log2 N
        else:
            p = Fraction(1, f['N'])                 # chance 1/N, surprise -log2 p
            k = exp2_of(p.denominator) if p.numerator == 1 else None
        assert k is not None and k == f['k'], f
        return Fraction(k)
    if kind == 'softmax2':
        assert [f['a'], f['b']] in e['pairs']
        p0 = Fraction(f['a'], f['a'] + f['b'])      # e^{z_0} / (e^{z_0} + e^{z_1})
        return 100 * p0
    if kind == 'scale':
        assert f['d'] in e['d'] and in_range(f['s'], e['s'])
        root = math.isqrt(f['d'])
        assert root * root == f['d'] and f['root'] == root and f['score'] == f['s'] * root, f
        return Fraction(f['score'], root)
    if kind == 'dense':
        assert in_range(f['nin'], e['nin']) and in_range(f['nout'], e['nout'])
        weights, biases = f['nin'] * f['nout'], (f['nout'] if e.get('bias') else 0)
        return Fraction(weights + biases)
    if kind == 'bytes':
        assert f['n'] in e['n'] and f['dtype'] in e['dtype']
        b = DTYPE_BYTES[f['dtype']]
        assert e['dtype'][f['dtype']] == b and f['bytes'] == b
        return Fraction(f['n'] * GB * b, GB)
    if kind == 'bellman':
        assert in_range(f['r'], e['r']) and in_range(f['v'], e['v']) and f['gamma'] in e['gamma']
        return Fraction(f['r']) + Fraction(str(f['gamma'])) * f['v']   # r + gamma V(s'), gamma read as a decimal
    raise ValueError(kind)


FIELD_NAMES = {'k', 'N', 'a', 'b', 'd', 's', 'score', 'root', 'nin', 'nout', 'n', 'dtype', 'bytes', 'r', 'gamma', 'v'}


def group3(n):
    """whole numbers of five or more digits get {,} every three digits from the right (the courses' 1{,}048{,}576)"""
    d = str(n)
    if len(d) < 5:
        return d
    parts = []
    while d:
        parts.insert(0, d[-3:])
        d = d[:-3]
    return '{,}'.join(parts)


def fmt(v, grouped):
    return group3(v) if grouped and isinstance(v, int) and not isinstance(v, bool) else str(v)


def fill(t, f, grouped=False):
    return re.sub(r'\{(\w+)\}', lambda m: fmt(f[m.group(1)], grouped) if m.group(1) in FIELD_NAMES and m.group(1) in f else m.group(0), t)


NUM = re.compile(r'\d+(?:\.\d+)?')
stats = {}
for it in items:
    e, f = by_id[it['id']], it['fields']
    tag = f"{it['id']} seed {it['seed']} {json.dumps(f)}"
    try:
        ans = recompute(e, f)
    except (AssertionError, KeyError) as x:
        fail(f'{tag}: fields out of the entry: {x}')
        continue
    if ans.denominator != 1 or ans < 0:
        fail(f'{tag}: answer {ans} is not a whole number of at least 0')
    if Fraction(it['ans']) != ans:
        fail(f"{tag}: printed {it['ans']}, recomputed {ans}")
    for t in ('tex', 'plain'):
        if fill(e[t], f, grouped=(t == 'tex')) != it[t]:
            fail(f'{tag}: {t} "{it[t]}" is not the template filled with the fields')
    # every numeral a learner reads is a field value or a literal of the template
    allowed = set(NUM.findall(re.sub(r'\{\w+\}', ' ', e['plain']))) | {str(v) for v in f.values()}
    words = it['plain']
    for v in f.values():   # a dtype name such as float32 is a word, not a number
        if isinstance(v, str):
            words = words.replace(v, ' ')
    for num in NUM.findall(words):
        if num not in allowed:
            fail(f'{tag}: plain shows {num}, which is no field')
    shown = [str(f[m]) for m in re.findall(r'\{(\w+)\}', e['plain']) if m in FIELD_NAMES]
    for s in shown:
        if s not in it['plain']:
            fail(f'{tag}: plain lacks the field value {s}')
    st = stats.setdefault(it['id'], {'n': 0, 'max': 0, 'distinct': set()})
    st['n'] += 1
    st['max'] = max(st['max'], int(ans))
    st['distinct'].add(it['tex'])

# every entry drawn, every entry's draws counted
for i in by_id:
    if stats.get(i, {}).get('n') != SEEDS:
        fail(f'{i}: expected {SEEDS} draws, got {stats.get(i, {}).get("n")}')

# ranges stay mental: powers of two up to 2^20, products at most two digits by two digits
MENTAL = {
    'pow2': lambda e: e['k'][1] <= 20, 'log2': lambda e: e['k'][1] <= 20, 'surprisal': lambda e: e['k'][1] <= 20,
    'softmax2': lambda e: all(a + b <= 25 for a, b in e['pairs']),
    'scale': lambda e: max(e['d']) <= 100 and e['s'][1] <= 12,
    'dense': lambda e: e['nin'][1] <= 99 and e['nout'][1] <= 99,
    'bytes': lambda e: max(e['n']) <= 99 and max(e['dtype'].values()) <= 9,
    'bellman': lambda e: e['r'][1] <= 99 and e['v'][1] <= 100 and all(g in (0.5, 0.8, 0.9, 0.95, 0.99) for g in e['gamma']),
}
for e in cfg['kinds']:
    if not MENTAL[e['kind']](e):
        fail(f"{e['id']}: a range is beyond mental arithmetic")

# notation: each template's symbols are written in its host lesson (raw JSON text of the lesson file)
NOTATION = {
    'log2': ['\\\\log_2 8'],
    'surprise': ['-\\\\log_2 \\\\tfrac1{32}', 'surprise'],
    'pow2': ['2^3 = 8'],
    'softmax': ['e^{z_i}', 'p_0', '\\\\mathbf{z}'],
    'scale': ['16/\\\\sqrt{64}'],
    'backup': ["r + \\\\gamma V(s')", '0.9 \\\\times'],
    'linear': ['biases', 'dV + V', 'd \\\\times 4d'],
    'weights-gb': ['bf16, 2 bytes per parameter', 'float32', '8-bit', '7B'],
}
for e in cfg['kinds']:
    course, lesson = e['lesson'].split('/')
    path = os.path.join(APP, 'content', 'courses', course, lesson + '.json')
    raw = open(path, encoding='utf-8').read()
    for tok in NOTATION[e['id']]:
        if tok not in raw:
            fail(f"{e['id']}: notation {tok!r} is not in {e['lesson']}")

# the locked line names the first entry's lesson: it must be the earliest (info L1 comes before every other host's level)
if cfg['kinds'][0]['lesson'] != 'info/l1-surprise-in-bits':
    fail('the first entry should be tied to info/l1-surprise-in-bits')
if cfg['seconds'] != 120:
    fail('seconds should be 120')

def variety(e):
    """how many different problems the entry can draw, counted by enumeration"""
    k = e['kind']
    span = lambda r: r[1] - r[0] + 1  # noqa: E731
    if k in ('pow2', 'log2', 'surprisal'):
        return span(e['k'])
    if k == 'softmax2':
        return len({tuple(p) for p in e['pairs']})
    if k == 'scale':
        return len(e['d']) * span(e['s'])
    if k == 'dense':
        return span(e['nin']) * span(e['nout'])
    if k == 'bytes':
        return len(set(e['n'])) * len(e['dtype'])
    if k == 'bellman':
        return span(e['r']) * sum(1 for g in e['gamma'] for v in range(e['v'][0], e['v'][1] + 1)
                                  if (Fraction(str(g)) * v).denominator == 1)


total_w = sum(e.get('weight', 1) for e in cfg['kinds'])
for i, st in stats.items():
    e = by_id[i]
    print(f"{i:11s} weight {e.get('weight', 1):>4} ({100 * e.get('weight', 1) / total_w:4.1f}%)  problems {variety(e):4d}  "
          f"seen in {SEEDS} draws {len(st['distinct']):4d}  largest answer {st['max']}")
print(f'{len(items)} draws over {len(by_id)} entries; {len(fails)} failures')
sys.exit(1 if fails else 0)
