"""Shared helpers for gen_items.py: item builders for the ML bank family and the two ML research mocks.

Method A of every number lives in gen_items.py (closed forms in floats); check_numbers.py recomputes each a second way.
"""
import json
import math
import os

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'app')
CONTENT = os.path.join(APP, 'content')


def fmt(x, d):
    """A number as shown: d decimals, trailing zeros kept, thousands commas for whole numbers over 9,999."""
    if d == 0:
        n = int(round(x))
        return f'{n:,}' if abs(n) > 9999 else str(n)
    return f'{x:.{d}f}'


def tol(d):
    """Whole numbers exact; one or two decimals to half the last place; three or four decimals to 0.0005, so a learner who
    works from the rounded figures on screen still lands inside the band."""
    if d is None:
        return {'abs': 0}
    return {'abs': 0.0005 if d >= 3 else 0.5 * 10 ** -d}


def wrong(wid, value, t):
    return {'id': wid, 'value': value, 'tol': t}


def numeric(answer, t, wrongs, label='Your answer', placeholder='a number', unit=None, accept=None):
    w = {'kind': 'numeric', 'answer': answer, 'tol': t, 'placeholder': placeholder, 'label': label,
         'wrong': [wrong(i, v, wt) for i, v, wt, _ in wrongs]}
    if unit:
        w['unit'] = unit
    if accept:
        w['accept'] = accept
    return w


def by_key(wrongs):
    return {i: line for i, _, _, line in wrongs}


def choice(options):
    """options: list of (id, text, why or None); the one with why None is correct."""
    out = []
    for i, text, why in options:
        o = {'id': i, 'text': text}
        if why is None:
            o['correct'] = True
        else:
            o['why'] = why
        out.append(o)
    return {'kind': 'choice', 'layout': 'stack', 'shuffle': True, 'label': 'Answer options', 'options': out}


def bank_item(iid, diff, skill, tags, pace, req, question, widget, feedback, explain, prose=None, style='statistics', title=None):
    it = {'id': iid, 'difficulty': diff, 'skills': [skill], 'tags': tags, 'role': ['research'], 'style': style,
          'source': 'Original', 'pace': pace, 'requires': [req]}
    if title:
        it['title'] = title
    if prose:
        it['prose'] = prose
    it.update({'question': question, 'widget': widget, 'feedback': feedback, 'explain': {'text': explain}})
    return it


def num_item(iid, diff, skill, tags, pace, req, question, answer, d, wrongs, correct, generic, explain, prose=None,
             label='Your answer', placeholder='a number', wtol=None, title=None):
    t = tol(d)
    wr = [(i, v, wtol or t, line) for i, v, line in wrongs]
    return bank_item(iid, diff, skill, tags, pace, req, question, numeric(answer, t, wr, label, placeholder),
                     {'correct': correct, 'generic': generic, 'byKey': by_key(wr)}, explain, prose, title=title)


def ch_item(iid, diff, skill, tags, pace, req, question, options, correct, generic, explain, prose=None, title=None):
    return bank_item(iid, diff, skill, tags, pace, req, question, choice(options),
                     {'correct': correct, 'generic': generic}, explain, prose, title=title)


def code_widget(starter, examples, tests, solution, mutants, how):
    return {'kind': 'code', 'language': 'python', 'starter': starter,
            'examples': [{'call': c, 'expect': e, 'compare': cmp} for c, e, cmp in examples],
            'tests': [{'call': c, 'expect': e, 'compare': cmp} for c, e, cmp in tests],
            'how': how, 'solution': solution,
            'mutants': [{'source': s, 'test': t, 'symptom': y} for s, t, y in mutants]}


def num_part(question, answer, d, wrongs, correct, generic, explain, label='Your answer', placeholder='a number', wtol=None):
    t = tol(d)
    wr = [(i, v, wtol or t, line) for i, v, line in wrongs]
    return {'question': question, 'widget': numeric(answer, t, wr, label, placeholder),
            'feedback': {'correct': correct, 'generic': generic, 'byKey': by_key(wr)}, 'explain': {'text': explain}}


def ch_part(question, options, correct, generic, explain):
    return {'question': question, 'widget': choice(options), 'feedback': {'correct': correct, 'generic': generic},
            'explain': {'text': explain}}


# Quickfire draw pools (fix pass, review warning on `draw`): a theory item of difficulty 3 or 4 carries one marker tag, so each mock's
# draw names at most two tags. Families of a version's fixed Quickfire items are kept out of its pool, so a sitting never deals a
# drawn question beside a fixed one of the same family. Linear probes are in no pool: no lesson teaches them.
AVOID_V1 = ('scaling-law', 'ip-features')                          # v1-exact-match, v1-probe-base-rate
AVOID_V2 = ('ip-stream', 'gpt-hardware', 'flop-memory', 'ip-features')   # v2-direct-indirect, v2-all-reduce


def quick_marker(it):
    if it['skills'] == ['mi-code'] or not 3 <= it['difficulty'] <= 4:
        return None
    ok1, ok2 = not set(it['tags']) & set(AVOID_V1), not set(it['tags']) & set(AVOID_V2)
    return 'ml-quick' if ok1 and ok2 else 'quick-v1' if ok1 else 'quick-v2' if ok2 else None


def write(rel, doc):
    p = os.path.join(CONTENT, rel)
    if rel.startswith('bank/ml-'):
        for it in doc['items']:
            m = quick_marker(it)
            if m:
                it['tags'] = it['tags'] + [m]
                assert len(it['tags']) <= 4, it['id']
    with open(p, 'w', encoding='utf8') as f:
        json.dump(doc, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print('wrote', rel)


def softmax(z):
    m = max(z)
    e = [math.exp(x - m) for x in z]
    s = sum(e)
    return [x / s for x in e]
