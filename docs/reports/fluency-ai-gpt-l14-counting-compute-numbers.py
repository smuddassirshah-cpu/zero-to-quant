"""Recompute the Fluency set gpt/fluency-l14-counting-compute from the drawn variables alone (AI wave AO).

Run from anywhere: <venv>/bin/python docs/reports/fluency-ai-gpt-l14-counting-compute-numbers.py [--n 200]
Keys come from the lesson's own counts, rebuilt here: a multiply and an add per weight forward, two products per weight
backward; C = 6ND normalised by its own decimal digits; days as seconds over 86,400 at the achieved rate; the attention
term summed block by block; float32 as 4 bytes a number. The pass is read from the prompt's wording, never from the
template's multiplier. Exact sympy Rationals throughout; the shared checker (fluency_check.py) compares keys, slips,
tolerances, offered slip ids and the drawn text, and an exhaustive pass covers every finite var space.
"""
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_check import Checker  # noqa: E402

R = sp.Rational
FWD_PER_WEIGHT = 2          # one multiply, one add
BWD_PER_WEIGHT = 2 * FWD_PER_WEIGHT   # input gradient and weight gradient, a product each


def ops_per_weight(text):
    if 'forward pass' in text:
        return FWD_PER_WEIGHT
    if 'backward pass' in text:
        return BWD_PER_WEIGHT
    assert 'training' in text
    return FWD_PER_WEIGHT + BWD_PER_WEIGHT


def pass_flops(V):
    n = int(V['np'])
    k = ops_per_weight(V['pt'])
    key = k * n
    wr = {}
    if k == FWD_PER_WEIGHT:
        wr['one-op'] = n
    else:
        wr['forward-only'] = FWD_PER_WEIGHT * n
    if k == FWD_PER_WEIGHT + BWD_PER_WEIGHT:
        wr['backward-only'] = BWD_PER_WEIGHT * n
    else:
        wr['training'] = (FWD_PER_WEIGHT + BWD_PER_WEIGHT) * n
    assert 1000 <= key < 10 ** 6 and 10000 <= n
    return key, wr


def normalise(c):
    """c = m x 10^e with 1 <= m < 10, from the integer digits of c (c is a whole number here)."""
    c = sp.Integer(c)
    e = len(str(int(c))) - 1
    return c / sp.Integer(10) ** e, e


def train_compute(V):
    N = V['nm'] * sp.Integer(10) ** int(V['ne'])
    D = V['dm'] * sp.Integer(10) ** int(V['de'])
    C = (FWD_PER_WEIGHT + BWD_PER_WEIGHT) * N * D
    m, e = normalise(C)
    assert abs(round(float(m), 2) - float(m)) < 0.0049
    wr = {'forward-only': FWD_PER_WEIGHT * N * D / sp.Integer(10) ** e}
    if e > int(V['ne']) + int(V['de']):       # the product of the mantissas reached 10 or more
        # the product left in units of 10^(ne + de), whatever the number of places it needs moving
        wr['power-of-ten'] = (FWD_PER_WEIGHT + BWD_PER_WEIGHT) * N * D / sp.Integer(10) ** (int(V['ne']) + int(V['de']))
        assert wr['power-of-ten'] == m * sp.Integer(10) ** (e - int(V['ne']) - int(V['de']))
    return m, wr


def days_to_train(V):
    C = V['cm'] * sp.Integer(10) ** int(V['cx'])
    peak = int(V['g']) * int(V['pk']) * sp.Integer(10) ** 12
    secs = C / (peak * V['u'])
    days = secs / (24 * 60 * 60)
    assert 1 <= days < 1000 and abs(round(float(days), 1) - float(days)) < 0.0499
    assert V['ut'] == '%d%%' % int(V['u'] * 100)
    return days, {'peak': C / peak / (24 * 60 * 60), 'hours': secs / (60 * 60)}


def attention_term(V):
    L, T, d = int(V['nl']), int(V['tc']), int(V['d'])
    per_block = sum(2 * d for _key in range(T))       # a score and a weighted sum over each of the T positions
    key = sum(per_block for _block in range(L))
    wr = {'t-squared': key * T, 'no-two': key // 2, 'one-block': per_block}
    assert 10 ** 6 <= key < 10 ** 9
    return key, wr


def weight_memory(V):
    n = V['n10'] / 10 * 10 ** 6
    mb = n * 4 / 10 ** 6
    assert mb < 1000 and mb * 10 == int(mb * 10)      # one decimal place exactly, so the set's tol of 0 is exact
    return mb, {'float64': n * 8 / 10 ** 6, 'count': n / 10 ** 6, 'bits': n * 32 / 10 ** 6}


def exhaustive():
    NS = [(1, 9), (R(12, 10), 8), (R(35, 10), 8), (R(15, 10), 9), (R(25, 10), 9), (7, 9), (R(13, 10), 10), (4, 10), (7, 10), (R(175, 100), 11)]
    DS = [(5, 9), (1, 10), (2, 10), (R(25, 10), 11), (3, 11), (4, 11), (R(14, 10), 12), (R(15, 10), 12)]
    kept = 0
    for nm, ne in NS:
        for dm, de in DS:
            N, D = nm * sp.Integer(10) ** ne, dm * sp.Integer(10) ** de
            m, e = normalise(6 * N * D)
            if abs(round(float(m), 2) - float(m)) >= 0.0049:
                continue
            kept += 1
            key, wr = train_compute({'nm': nm, 'ne': ne, 'dm': dm, 'de': de})
            vals = sorted([key] + list(wr.values()))
            assert all(b - a > R(1, 100) for a, b in zip(vals, vals[1:]))
    assert kept >= 60, kept
    kept = total = 0
    for cm, cx in [(R(864, 100), 21), (R(12, 10), 22), (R(45, 10), 22), (6, 22), (R(315, 100), 23), (R(588, 100), 23), (2, 24)]:
        for g in (256, 512, 1000, 1024, 2048, 4096):
            for pk in (312, 989):
                for u in (R(3, 10), R(4, 10), R(5, 10)):
                    total += 1
                    days = cm * sp.Integer(10) ** cx / (g * pk * sp.Integer(10) ** 12 * u) / 86400
                    if not (1 <= days < 1000 and abs(round(float(days), 1) - float(days)) < 0.0499):
                        continue
                    kept += 1
                    key, wr = days_to_train({'cm': cm, 'cx': cx, 'g': g, 'pk': pk, 'u': u, 'ut': '%d%%' % int(u * 100)})
                    vals = sorted([key] + list(wr.values()))
                    assert all(b - a > R(1, 10) for a, b in zip(vals, vals[1:]))
    assert kept / total > 0.4, (kept, total)          # the validator's cap is 80% rejected
    for L in (6, 12, 24, 32, 48):
        for T in (512, 1024, 2048, 4096, 8192):
            for d in (256, 512, 768, 1024, 1536, 2048, 4096):
                if 2 * L * T * d >= 10 ** 9:
                    continue
                key, wr = attention_term({'nl': L, 'tc': T, 'd': d})
                assert key not in wr.values() and len(set(wr.values())) == 3
    for n in range(10000, 160001, 997):
        for text in ("one token's forward pass", "one token's backward pass", "training on one token, forward and backward,"):
            key, wr = pass_flops({'np': n, 'pt': text})
            assert key not in wr.values() and len(set(wr.values())) == len(wr)


# The lesson's own anchors, recomputed.
assert ops_per_weight("one token's forward pass") * 18017 == 36034
assert normalise(6 * 175 * 10 ** 9 * 300 * 10 ** 9) == (R(315, 100), 23)
assert normalise(6 * 70 * 10 ** 9 * 1400 * 10 ** 9) == (R(588, 100), 23)
assert attention_term({'nl': 12, 'tc': 1024, 'd': 768})[0] == 18874368
assert round(float(R(315, 100) * 10 ** 23 / (1000 * 312 * 10 ** 12 * R(4, 10)) / 86400), 1) == 29.2
exhaustive()

def full_value_check(seeds=60):
    """ENGINE-BACKLOG 1319: train-compute carries "scale": "{10^ce}", so the full count 6ND typed out is accepted.
    The scale and the full value are rebuilt here from N and D alone; the engine's own grader (fluency-rules.mjs,
    numericGrade, the numeric widget line for line) grades the typed texts on the widget gen.playerItem hands the player."""
    import json
    import subprocess
    from fluency_check import APP
    doc = json.load(open(os.path.join(APP, 'content/courses/gpt/fluency-l14-counting-compute.json')))
    fam = next(x for x in doc['families'] if x['id'] == 'train-compute')
    assert fam['widget'].get('scale') == '{10^ce}', fam['widget'].get('scale')
    js = ("import fs from 'node:fs'; import { gen, numericGrade } from './tools/fluency-rules.mjs';"
          "const q = JSON.parse(fs.readFileSync(0, 'utf8'));"
          "const r = gen.sample(q.fam, { seeds: q.seeds, set: q.set });"
          "const out = r.items.map((it, i) => { const w = gen.playerItem(it, { id: q.set }, i).widget;"
          " return { vars: it.vars, widget: w, graded: (q.texts[i] || []).map((t) => numericGrade(w, t)) }; });"
          "process.stdout.write(JSON.stringify({ failed: r.failed, items: out }));")

    def run(texts):
        q = {'fam': fam, 'seeds': seeds, 'set': 'fluency-l14-counting-compute', 'texts': texts}
        p = subprocess.run(['node', '--input-type=module', '-e', js], cwd=APP, input=json.dumps(q),
                           capture_output=True, text=True, check=True)
        return json.loads(p.stdout)

    first = run([])
    assert first['failed'] == 0 and len(first['items']) >= seeds // 2, (first['failed'], len(first['items']))
    texts, expect = [], []
    for it in first['items']:
        V = {k: sp.Rational(it['vars'][k]) for k in ('nm', 'ne', 'dm', 'de')}    # gen prints drawn numbers as text
        N = V['nm'] * sp.Integer(10) ** int(V['ne'])
        D = V['dm'] * sp.Integer(10) ** int(V['de'])
        C = (FWD_PER_WEIGHT + BWD_PER_WEIGHT) * N * D
        m, e = normalise(C)
        w = it['widget']
        scale = sp.Integer(10) ** e
        assert float(w['scale']) == float(scale), (w['scale'], e)
        assert abs(float(w['answer']) - float(m)) < 1e-12
        tol = float(w['tol']['abs'])
        # the full value lies inside the accepted band once divided by the scale, exactly and at 2 places
        m2 = sp.Rational(round(float(m) * 100), 100)
        assert abs(float(C / scale) - float(w['answer'])) <= tol
        assert abs(float(m2 * scale / scale) - float(w['answer'])) <= tol
        assert abs(float(10 * C / scale) - float(w['answer'])) > tol      # ten times too big stays wrong
        fwd = FWD_PER_WEIGHT * N * D
        mt = '%.2f' % float(m2)
        texts.append([mt, mt + 'e' + str(e), mt + 'e+' + str(e), mt + 'E' + str(e), str(int(C)),
                      str(int(10 * C)), str(int(fwd))])
        # ten times the full count is the power-of-ten slip exactly when that slip is one place out, else no slip
        ten = [k for k, v in train_compute(V)[1].items() if abs(float(v) - float(10 * m)) <= tol]
        expect.append([(True, None)] * 5 + [(False, ten[0] if ten else None), (False, 'forward-only')])
    res = run(texts)
    bad = 0
    for it, want, typed in zip(res['items'], expect, texts):
        got = [(g['ok'], g['key']) for g in it['graded']]
        if got != want:
            bad += 1
            print('FAIL train-compute full value', it['vars'], list(zip(typed, got)))
    assert bad == 0, bad
    print('train-compute full value: %d draws, %d typed texts each, all graded as expected' % (len(texts), len(texts[0])))


full_value_check()

S = 'fluency-l14-counting-compute'
ck = Checker('gpt')
ck.add(S, 'pass-flops', pass_flops)
ck.add(S, 'train-compute', train_compute)
ck.add(S, 'days-to-train', days_to_train)
ck.add(S, 'attention-term', attention_term)
ck.add(S, 'weight-memory', weight_memory)
ck.run()
