"""Native harness for the l8 screen 7 pytest widget (audit backtest L1 to L3, round 1).

grade-all --code cannot run this widget in node (Pyodide `fd` error when pytest starts), so its mutants run here:
the widget's own prelude, the learner source, then its postlude, then each hidden test's call, exactly as the page
grader strings them together. Run in a scratch directory (the prelude writes engine_lib.py and test_mine.py).
    python backtest_L1_3_pytest_harness.py <content json> <screen index> <source file> <work dir>
Prints one JSON line: {"ok": bool, "first": 1-based first failing test or 0, "error": str or null}.
"""
import json, os, sys

def run(spec, source, workdir):
    os.makedirs(workdir, exist_ok=True)
    os.chdir(workdir)
    for f in ('engine_lib.py', 'test_mine.py'):
        if os.path.exists(f): os.remove(f)
    ns = {'__name__': '__zq__', '__learner_source__': source}
    try:
        exec(spec.get('prelude', ''), ns)
        exec(source, ns)
        exec(spec.get('postlude', ''), ns)
    except BaseException as e:   # the page reports this as key "error"
        return {'ok': False, 'first': 0, 'error': type(e).__name__ + ': ' + str(e)[:100]}
    first = 0
    for i, t in enumerate(spec['tests']):
        try:
            if t.get('setup'): exec(t['setup'], ns)
            exp = t['expect']
            ok = eval(t['call'], ns) == (eval(exp, ns) if isinstance(exp, str) else exp)   # this widget writes expect as Python literals
        except BaseException:
            ok = False
        if not ok:
            first = i + 1
            break
    return {'ok': first == 0, 'first': first, 'error': None}

if __name__ == '__main__':
    path, idx, src, work = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    spec = json.load(open(path))['screens'][idx]['widget']
    print(json.dumps(run(spec, open(src).read(), work)))
