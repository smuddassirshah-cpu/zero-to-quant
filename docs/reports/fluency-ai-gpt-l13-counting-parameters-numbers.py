"""Recompute the Fluency set gpt/fluency-l13-counting-parameters from the drawn variables alone (AI wave AO).

Run from anywhere: <venv>/bin/python docs/reports/fluency-ai-gpt-l13-counting-parameters-numbers.py [--n 200]
Each count is built array by array from the shapes the lesson lists (qkv d x 3d, proj d x d, fc d x m, out m x d, a
bias per linear layer, layer norms with gain and bias, wte V x d, wpe T x d, a final norm, a head d x V), never from
the 12d^2 + 13d closed form the templates use. Slips are the same walk with the one array the slip names changed.
The shared checker (fluency_check.py) compares keys and slips, tolerances, offered slip ids and the drawn text.
"""
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_check import Checker  # noqa: E402

R = sp.Rational


def size(shape):
    n = 1
    for s in shape:
        n *= int(s)
    return n


def block_arrays(d, m, norms=True, biases=True):
    arr = {'qkv.w': (d, 3 * d), 'proj.w': (d, d), 'fc.w': (d, m), 'out.w': (m, d)}
    if biases:
        arr.update({'qkv.b': (3 * d,), 'proj.b': (d,), 'fc.b': (m,), 'out.b': (d,)})
    if norms:
        arr.update({'ln1.g': (d,), 'ln1.b': (d,), 'ln2.g': (d,), 'ln2.b': (d,)})
    return arr


def count(arr):
    return sum(size(s) for s in arr.values())


def model(V, T, d, L, head, pos_rows=None):
    arr = {'wte': (V, d), 'wpe': (pos_rows or T, d), 'lnf.g': (d,), 'lnf.b': (d,)}
    n = count(arr) + L * count(block_arrays(d, 4 * d))
    if head:
        n += size((d, V))
    return n


def block_weights(V):
    d, r = int(V['d']), int(V['r'])
    w = block_arrays(d, r * d, norms=False, biases=False)
    key = count(w)
    att = size(w['qkv.w']) + size(w['proj.w'])
    mlp = size(w['fc.w']) + size(w['out.w'])
    wr = {'attention-only': att}
    if r != 2:
        wr['mlp-only'] = mlp
    if r != 4:
        wr['ratio-four'] = count(block_arrays(d, 4 * d, norms=False, biases=False))
    assert 10 ** 6 <= key < 10 ** 9, key        # the three-group separator template
    return key, wr


def exact_block(V):
    d, r = int(V['d']), int(V['r'])
    key = count(block_arrays(d, r * d))
    wr = {'weights-only': count(block_arrays(d, r * d, norms=False, biases=False)),
          'no-norms': count(block_arrays(d, r * d, norms=False)),
          'no-biases': count(block_arrays(d, r * d, biases=False))}
    assert 1000 <= key < 10 ** 6 and (9 + r) * d < 1000, key
    return key, wr


def whole_model(V):
    vo, tc, d, L, u = (int(V[k]) for k in ('vo', 'tc', 'd', 'nl', 'u'))
    key = model(vo, tc, d, L, u == 1)
    wr = {}
    if u == 0 or tc != 2 * vo:              # untied with T = 2V: wpe given V rows equals the tied count
        wr['pos-vocab'] = model(vo, tc, d, L, u == 1, pos_rows=vo)
    if u == 1:
        wr['tied'] = model(vo, tc, d, L, False)
    else:
        wr['untied'] = model(vo, tc, d, L, True)
    if L > 1:
        wr['one-block'] = model(vo, tc, d, 1, u == 1)
    assert 1000 <= key < 10 ** 6, key
    return key, wr


def rule_billions(V):
    L, d = int(V['nl']), int(V['d'])
    key = R(12 * L * d * d, 10 ** 9)
    assert abs(round(float(key), 1) - float(key)) < 0.0499   # the 1 dp answer sits inside the 0.05 band
    wr = {'no-square': R(12 * L * d, 10 ** 9)}
    if R(12 * d * d, 10 ** 9) > R(12, 100):
        wr['no-depth'] = R(12 * d * d, 10 ** 9)
    return key, wr


def untie_head(V):
    vo, d, b = int(V['vo']), int(V['d']), int(V['b'])
    head = {'w': (d, vo)}
    if b:
        head['b'] = (vo,)
    key = count(head)
    wr = {'two-tables': 2 * size((d, vo))}
    if b:
        wr['no-bias'] = size((d, vo))
    else:
        wr['bias'] = size((d, vo)) + vo
    assert 10 ** 6 <= key < 10 ** 9, key
    return key, wr


# The lesson's own anchors, recomputed by the same walk.
assert count(block_arrays(768, 3072, norms=False, biases=False)) == 7077888
assert count(block_arrays(32, 128)) == 12704
assert model(50257, 1024, 768, 12, False) == 124439808
assert model(50257, 1024, 768, 12, True) == 163037184

def exhaustive():
    """Every draw of the two families with finite var spaces: offered slips differ from the key and from each other."""
    for vo in (65, 80, 96, 128, 256, 500, 512):
        for tc in (32, 64, 128, 256):
            if vo == tc:
                continue
            for d in (16, 32, 48, 64):
                for L in (1, 2, 3, 4):
                    for u in (0, 1):
                        key, wr = whole_model({'vo': vo, 'tc': tc, 'd': d, 'nl': L, 'u': u})
                        vals = list(wr.values())
                        assert key not in vals and len(set(vals)) == len(vals), (vo, tc, d, L, u, key, wr)
    for d in range(384, 2561, 64):
        for r in (2, 3, 4):
            key, wr = block_weights({'d': d, 'r': r})
            assert key not in wr.values() and len(set(wr.values())) == len(wr)
    for d in range(12, 77, 2):
        for r in (2, 3, 4):
            key, wr = exact_block({'d': d, 'r': r})
            assert key not in wr.values() and len(set(wr.values())) == len(wr)
    for L in (24, 32, 36, 40, 48, 60, 64, 80, 96, 120):
        for d in (2048, 2560, 3072, 4096, 5120, 6144, 7168, 8192, 12288):
            x = R(12 * L * d * d, 10 ** 9)
            if abs(round(float(x), 1) - float(x)) >= 0.0499:
                continue
            key, wr = rule_billions({'nl': L, 'd': d})
            vals = sorted([key] + list(wr.values()))
            assert all(b - a > R(1, 10) for a, b in zip(vals, vals[1:])), (L, d, vals)   # bands of 0.05 never touch
    for vo in (32000, 50257, 65536, 100000, 128000, 151936):
        for d in (512, 640, 768, 1024, 1280, 1536, 2048, 2560, 3072, 4096):
            for b in (0, 1):
                key, wr = untie_head({'vo': vo, 'd': d, 'b': b})
                assert key not in wr.values() and len(set(wr.values())) == len(wr)


def full_value_check(seeds=60):
    """rule-billions carries "scale": 1e9 (ENGINE-BACKLOG 1405), so the full count 12 L d^2 typed out is accepted.
    The count is rebuilt here from L and d alone; the engine's own grader (fluency-rules.mjs, numericGrade, the numeric
    widget line for line) grades the typed texts on the widget gen.playerItem hands the player."""
    import json
    import subprocess
    from fluency_check import APP
    doc = json.load(open(os.path.join(APP, 'content/courses/gpt/fluency-l13-counting-parameters.json')))
    fam = next(x for x in doc['families'] if x['id'] == 'rule-billions')
    assert float(fam['widget'].get('scale')) == 1e9, fam['widget'].get('scale')
    js = ("import fs from 'node:fs'; import { gen, numericGrade } from './tools/fluency-rules.mjs';"
          "const q = JSON.parse(fs.readFileSync(0, 'utf8'));"
          "const r = gen.sample(q.fam, { seeds: q.seeds, set: q.set });"
          "const out = r.items.map((it, i) => { const w = gen.playerItem(it, { id: q.set }, i).widget;"
          " return { vars: it.vars, widget: w, graded: (q.texts[i] || []).map((t) => numericGrade(w, t)) }; });"
          "process.stdout.write(JSON.stringify({ failed: r.failed, items: out }));")

    def run(texts):
        q = {'fam': fam, 'seeds': seeds, 'set': 'fluency-l13-counting-parameters', 'texts': texts}
        p = subprocess.run(['node', '--input-type=module', '-e', js], cwd=APP, input=json.dumps(q),
                           capture_output=True, text=True, check=True)
        return json.loads(p.stdout)

    first = run([])
    assert first['failed'] == 0 and len(first['items']) >= seeds // 2, (first['failed'], len(first['items']))
    texts, expect = [], []
    for it in first['items']:
        L, d = int(sp.Rational(it['vars']['nl'])), int(sp.Rational(it['vars']['d']))
        N = 12 * L * d * d                                  # the full count, an integer
        w = it['widget']
        tol = float(w['tol']['abs'])
        assert float(w['scale']) == 1e9
        key = R(N, 10 ** 9)
        assert abs(float(key) - float(w['answer'])) < 1e-12
        assert abs(float(key) - float(w['answer'])) <= tol
        slips = rule_billions({'nl': L, 'd': d})[1]
        # a slip typed in billions, and the same slip typed as its full count (12 L d, or 12 d^2)
        sl = {'no-square': 12 * L * d}
        if 'no-depth' in slips:
            sl['no-depth'] = 12 * d * d
        assert all(R(v, 10 ** 9) == slips[k] for k, v in sl.items())
        ten = 10 * N
        assert abs(float(10 * key) - float(w['answer'])) > tol
        e = len(str(N)) - 1
        mant = '%.12g' % (N / 10 ** e)
        commas = '{:,}'.format(N)
        fulls = [str(N), mant + 'e' + str(e), mant + 'E' + str(e), mant + 'e+' + str(e), commas]
        t = ['%.1f' % float(key)] + fulls + [str(ten)]
        want = [(True, None)] * 6 + [(False, None)]
        for k, v in sl.items():
            t += ['%.9f' % (v / 10 ** 9), str(v)]
            want += [(False, k)] * 2
        texts.append(t)
        expect.append(want)
    res = run(texts)
    bad = 0
    for it, want, typed in zip(res['items'], expect, texts):
        got = [(g['ok'], g['key']) for g in it['graded']]
        if got != want:
            bad += 1
            print('FAIL rule-billions full value', it['vars'], list(zip(typed, got)))
    assert bad == 0, bad
    print('rule-billions full value: %d draws, up to %d typed texts each, all graded as expected' % (len(texts), len(texts[0])))


full_value_check()

exhaustive()
S = 'fluency-l13-counting-parameters'
ck = Checker('gpt')
ck.add(S, 'block-weights', block_weights)
ck.add(S, 'exact-block', exact_block)
ck.add(S, 'whole-model', whole_model)
ck.add(S, 'rule-billions', rule_billions)
ck.add(S, 'untie-head', untie_head)
ck.run()
