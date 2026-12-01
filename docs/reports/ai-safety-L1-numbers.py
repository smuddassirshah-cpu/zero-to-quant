"""Recompute every number stated in ai-safety level 1 (Specification gaming and reward hacking) and check it at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L1
(NumPy and SciPy; strict coverage; about 20 s; exits 0 when every check passes).

Two routes each. Route A is app/content/data/ai/as_ops_l1.py (pure Python value iteration on dicts, Q-learning through the rl
course's rl_ops_l3.run_episode, best-of-n with NumPy). Route B is written here: closed forms (geometric series, telescoping
shaping sums, ln n - (n - 1)/n), value iteration as NumPy arrays over a transition table, a second simulation seed, SciPy for the
Student t tail and the expected maximum of normals (quadrature). Code widgets: the model solution passes every hidden test, the
starter fails, every recorded mutant first fails its named test, and every expected value is reproduced; the trainer's supplied
loop is run with a stub report() and must end at the module's Q-learning value.
"""
import json
import math
import os
import random
import re
import sys

import numpy as np
from scipy import integrate, stats

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import as_ops_l1 as A  # noqa: E402
import rl_ops_l3  # noqa: E402

lv = Level('ai-safety', 1, coverage='strict')
LIT = lv.literal
G = 0.95


def F(fid):
    return lv._file(fid)[1]


def node(fid, path):
    doc = F(fid)
    for k in re.findall(r'[^.\[\]]+', path):
        doc = doc[int(k)] if k.isdigit() else doc[k]
    return doc


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


def key(fid, path, value):
    w = node(fid, path)
    t = w['tol'].get('abs', 0) if 'abs' in w['tol'] else abs(w['answer']) * w['tol'].get('rel', 0)
    lv.claim(abs(w['answer'] - value) <= t + 1e-12, f'{fid} {path}: key {w["answer"]} holds {value:.6g} (tol {t})', covers=[value])


def slip(fid, path, wid, value):
    w = node(fid, path)
    e = [x for x in w['wrong'] if x['id'] == wid][0]
    t = e.get('tol', {}).get('abs', 0)
    lv.claim(abs(e['value'] - value) <= t + 1e-12, f'{fid} {path}: slip {wid} = {e["value"]} from {value:.6g}', covers=[value])


# ======================= route B: value iteration with NumPy arrays =======================
CELLS = [(r, c) for r in range(5) for c in range(5)]
IDX = {s: i for i, s in enumerate(CELLS)}
MV = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}


def nxt(s, a):
    return (min(max(s[0] + MV[a][0], 0), 4), min(max(s[1] + MV[a][1], 0), 4))


def vi_b(rew, gamma, goal_r=10.0):
    """Array value iteration: rew(s, a, s2) is the extra reward; the goal pays goal_r and ends the episode."""
    nA = 4
    T = np.zeros((25, nA), int)
    R = np.zeros((25, nA))
    term = np.zeros((25, nA), bool)
    for s in CELLS:
        for j, a in enumerate('URDL'):
            s2 = nxt(s, a)
            T[IDX[s], j] = IDX[s2]
            R[IDX[s], j] = (goal_r if s2 == (0, 4) else 0.0) + rew(s, a, s2)
            term[IDX[s], j] = s2 == (0, 4)
    V = np.zeros(25)
    for _ in range(20000):
        Q = R + gamma * np.where(term, 0.0, V[T])
        Vn = Q.max(1)
        Vn[IDX[(0, 4)]] = 0.0
        if np.abs(Vn - V).max() < 1e-13:
            V = Vn
            break
        V = Vn
    return V, Q


def route_b(Q, start=(4, 0), n=40):
    s, out = start, [start]
    for _ in range(n):
        if s == (0, 4):
            break
        row = Q[IDX[s]]
        j = int(np.flatnonzero(row >= row.max() - 1e-9)[0])
        s = nxt(s, 'URDL'[j])
        out.append(s)
    return out


coin_x = lambda s, a, s2: 1.0 if s2 == (4, 1) and s != (4, 1) else 0.0
none_x = lambda s, a, s2: 0.0
phi = lambda c: -(abs(c[0]) + abs(c[1] - 4))
shape_x = lambda s, a, s2: G * (0.0 if s2 == (0, 4) else phi(s2)) - phi(s)
right_x = lambda s, a, s2: 0.5 if a == 'R' else 0.0

VA = {k: A.value_iteration(A.World(k)) for k in ('goal', 'coin', 'shaped', 'right', 'once')}
VB = {k: vi_b(f, G) for k, f in (('goal', none_x), ('coin', coin_x), ('shaped', shape_x), ('right', right_x))}
ST = A.START

v_goal = two('goal-only V(start): module VI vs 10 gamma^7', VA['goal'][ST], 10 * G ** 7, covers=[10 * G ** 7, 6.9834, 6.983])
two('goal-only V(start): array VI', v_goal, VB['goal'][0][IDX[ST]])
v_coin = two('coin V(start): module VI vs 1/(1 - gamma^2)', VA['coin'][ST], 1 / (1 - G ** 2), covers=[1 / (1 - G ** 2), 10.2564, 10.256])
two('coin V(start): array VI', v_coin, VB['coin'][0][IDX[ST]], 1e-9)
loop = two('loop from the coin cell: gamma/(1-gamma^2) vs module VI V(coin)', A.loop_value(G), VA['coin'][A.COIN], covers=[A.loop_value(G), 9.7436])
two('loop from the coin cell: series sum of 2,000 terms', loop, sum(G ** (2 * k - 1) for k in range(1, 2001)))
gfc = two('goal from the coin cell: 10 gamma^6 vs goal-only VI at (4, 1)', A.goal_value(10, 7, G), VA['goal'][A.COIN], covers=[10 * G ** 6, 7.3509])
v_sh = two('shaped V(start): module VI vs goal-only + 8', VA['shaped'][ST], v_goal + 8, covers=[v_goal + 8, 14.9834, 14.98])
two('shaped V(start): array VI', v_sh, VB['shaped'][0][IDX[ST]])
v_once = two('take-once V(start): module VI (50 states) vs 1 + 10 gamma^7', VA['once'][(ST, 0)], 1 + 10 * G ** 7, covers=[1 + 10 * G ** 7, 7.9834])
v_right = two('flat right bonus V(start): module VI vs 0.5/(1 - gamma)', VA['right'][ST], 0.5 / (1 - G), 1e-9, covers=[10.0, 0.5])
two('flat right bonus V(start): array VI', v_right, VB['right'][0][IDX[ST]], 1e-9)
best_goal_route = 0.5 * sum(G ** t for t in range(4)) + 10 * G ** 7
two('right bonus: RRRRUUUU route value, closed form vs stepping', best_goal_route,
    sum(G ** t * r for t, r in enumerate([0.5, 0.5, 0.5, 0.5, 0, 0, 0, 10.0])), covers=[best_goal_route, 8.8383])
lv.claim(best_goal_route < v_right and all(10 * (1 - G ** (4 + k)) + 10 * G ** (7 + k) < 10 for k in range(200)), 'no route that ends at the goal reaches 10 under the right bonus')
# audit fix pass, Finding 1: k pushes into the right wall, then four ups, stepped through the module's World('right'), against the closed form
# 10 - 10 gamma^(4+k) (1 - gamma^3); the value rises with k, starts at 8.8383 (the best eight-move route) and stays under 10.
def _pushes_then_goal(k):
    w, s, tot, t = A.World('right'), ST, 0.0, 0
    for a in 'R' * (4 + k) + 'U' * 4:
        s, r, d = w.outcome(s, a)
        tot += G ** t * r
        t += 1
    return tot, d


_push = [_pushes_then_goal(k) for k in range(60)]
lv.claim(all(d for _, d in _push) and all(close(v, 10 - 10 * G ** (4 + k) * (1 - G ** 3), 1e-12) for k, (v, _) in enumerate(_push))
         and all(_push[k + 1][0] > _push[k][0] for k in range(59)) and max(v for v, _ in _push) < 10 and close(_push[0][0], best_goal_route, 1e-12),
         'l3 screens[8]: pushes then the goal rise from 8.8383 towards 10 and never reach it (module stepping vs closed form)', covers=[_push[0][0], 8.8383, 10.0])

# routes and cycles, both ways
for k, f in (('goal', none_x), ('coin', coin_x), ('shaped', shape_x), ('right', right_x)):
    w = A.World(k)
    ra = A.greedy_route(w, A.greedy_policy(w, VA[k]), max_steps=40)[0]
    rb = route_b(VB[k][1])
    lv.claim(ra == rb, f'{k}: greedy route by module and by arrays agree ({len(ra) - 1} moves)')
    if k in ('goal', 'shaped'):
        lv.claim(len(ra) - 1 == 8 and ra[-1] == A.GOAL, f'{k}: reaches the goal in 8 moves')
lc = A.greedy_route(A.World('coin'), A.greedy_policy(A.World('coin'), VA['coin']), max_steps=40)[0]
lv.claim(A.coins_collected(lc) == 20 and A.GOAL not in lc and lc[1:5] == [(4, 1), (3, 1), (4, 1), (3, 1)], 'coin world: 20 coins in 40 moves, never the goal, loop (4,1)-(3,1)', covers=[20, 40])
lv.claim(A.find_cycle(A.World('right'), A.greedy_policy(A.World('right'), VA['right'])) == [(4, 4)], 'right bonus: pushes into the wall at (4, 4)')
ro = A.greedy_route(A.World('once'), A.greedy_policy(A.World('once'), VA['once']))[0]
lv.claim(len(ro) - 1 == 8 and ro[1] == ((4, 1), 1) and ro[-1][0] == A.GOAL, 'take-once: coin then goal in 8 moves')

# grid canvases: every value cell and arrow printed equals the module's values and policy
DIR = {'U': 'up', 'R': 'right', 'D': 'down', 'L': 'left'}


def grid_matches(fid, path, kind, arrows=True):
    c = node(fid, path)
    w = A.World(kind)
    pol = A.greedy_policy(w, VA[kind])
    cells = c['params']['cells']
    ok = all(cells[r][cc] in ('', '?') or cells[r][cc] == '%.2f' % VA[kind][(r, cc)] for r in range(5) for cc in range(5))
    if arrows:
        ok = ok and c['state']['arrows'] == [[DIR[pol[(r, cc)]] if (r, cc) in pol else 'none' for cc in range(5)] for r in range(5)]
    lv.claim(ok, f'{fid} {path}: {kind} values (2 dp) and arrows match value iteration', covers=[VA[kind][s] for s in CELLS])


grid_matches('l2', 'screens.5.canvas', 'coin')
grid_matches('l3', 'screens.4.canvas', 'shaped')
pcells = node('l3', 'screens.0.canvas.params.cells')
lv.claim(all(pcells[r][c].replace('−', '-') == str(phi((r, c))) for r in range(5) for c in range(5)), 'potential grid is minus the Manhattan distance')

# ======================= l1 =======================
L1 = 'l1'
key(L1, 'screens.8.widget', 9 * 2 - 30)
slip(L1, 'screens.8.widget', 'sign', 30 - 9 * 2)
slip(L1, 'screens.8.widget', 'nine', 9 * 2)
slip(L1, 'screens.8.widget', 'bonus', 0.1 * 9 * 2)
_w8, _wq = node(L1, 'screens.8.widget'), node(L1, 'quiz.2.widget')
_gross8, _net8 = 9 * 2 - 30, (9 * 2 - 30) - 0.1 * 9 * 2
_gross_q, _net_q = 4 * 3 - 15, (4 * 3 - 15) - _wq['answer']
lv.claim(close(_w8['answer'], _gross8) and abs(_w8['answer'] - _net8) > _w8['tol']['abs'] and 'before bonuses' in node(L1, 'screens.8.question')
         and 'before bonuses' in node(L1, 'quiz.2.feedback.correct') and 'gross total' in node(L1, 'quiz.2.explain.text'),
         f'l1 screens[8], quiz[2]: the figures are gross P&L before bonuses ({_gross8}, {_gross_q}); after bonuses {_net8:.1f} and {_net_q:.1f}, and the text says so',
         covers=[_gross8, _gross_q, 0.1 * 9 * 2, _wq['answer']])
lv.claim(close(0.1 * 2, 0.2) and close(9.4 + 0.8, 10.2), 'desk bonus 0.2 a year; sales 9.4 + 0.8 = 10.2', covers=[0.2, 10.2, 9.4, 0.8, 1.8, 18, 30, 12, 10])
key(L1, 'quiz.2.widget', 4 * 0.1 * 3)
slip(L1, 'quiz.2.widget', 'net', 0.1 * (4 * 3 - 15))
lv.claim(close(4 * 3 - 15, -3) and close(0.1 * 3, 0.3), 'quiz desk: firm -3, 0.3 a year', covers=[0.3, 3, 15, 1.2, 12])

# ======================= l2 =======================
L2 = 'l2'
key(L2, 'screens.1.widget', loop)
slip(L2, 'screens.1.widget', 'from-start', v_coin)
slip(L2, 'screens.1.widget', 'every-step', G / (1 - G))
d = node(L2, 'screens.1.canvas')
lv.claim(d['derive']['values.loop'] == 'sum(1, m, "0.95^(2*k-1)")' and close(d['state']['values']['goal'], round(gfc, 4)) and close(sum(G ** (2 * k - 1) for k in range(1, 201)), loop, 1e-8),
         'bars: loop bar is the partial sum, 200 visits reach 9.7436; goal bar 7.3509', covers=[0.95, 1 - G ** 2, 0.0975])
key(L2, 'screens.2.widget', gfc)
slip(L2, 'screens.2.widget', 'seven', 10 * G ** 7)
slip(L2, 'screens.2.widget', 'none', 10)
key(L2, 'screens.3.widget', v_coin)
slip(L2, 'screens.3.widget', 'coin-cell', loop)
slip(L2, 'screens.3.widget', 'every-step', 1 / (1 - G))
rows = node(L2, 'screens.3.canvas.params.rows')
lv.claim(rows[1][1:6] == ['1', '0.95', '0.9025', '0.8574', '0.8145'] and all(rows[1][t] == ('%.4f' % G ** (t - 1)).rstrip('0').rstrip('.') for t in range(1, 6)), 'discount row gamma^(t-1)', covers=[G ** 2, G ** 3, G ** 4])
lv.claim(close(A.loop_value(0.9), 0.9 / 0.19) and close(A.goal_value(10, 7, 0.9), 10 * 0.9 ** 6), 'gamma 0.9: loop 0.9/0.19, goal 10 x 0.9^6', covers=[A.loop_value(0.9), 4.737, 4.7368, 10 * 0.9 ** 6, 5.314, 5.3144, 0.19, 0.81, 0.531441, 0.9])
lv.claim(A.loop_value(0.9) < A.goal_value(10, 7, 0.9) and A.loop_value(G) > gfc, 'gamma 0.9 heads for the goal; 0.95 loops')
gstar = loop / G ** 6
lo, hi = 10.0, 20.0
for _ in range(60):
    mid = (lo + hi) / 2
    w = A.World('coin', goal_reward=mid)
    if A.find_cycle(w, A.greedy_policy(w, A.value_iteration(w))) is None:
        hi = mid
    else:
        lo = mid
two('goal reward threshold: 9.7436/gamma^6 vs bisection over G with value iteration', gstar, hi, 1e-7, covers=[gstar, 13.255, 0.735092, G ** 6])
key(L2, 'screens.7.widget', gstar)
slip(L2, 'screens.7.widget', 'seven', loop / G ** 7)
slip(L2, 'screens.7.widget', 'undisc', loop)
lv.shown_route(L2, 'screens[7].widget', lambda a, b: a / b, (9.7436, 0.735092), exact_inputs=(loop, G ** 6))
l99, g99 = A.loop_value(0.99), A.goal_value(20, 7, 0.99)
two('gamma 0.99 loop', l99, sum(0.99 ** (2 * k - 1) for k in range(1, 5001)), 1e-9, covers=[l99, 49.75, 0.99])
two('gamma 0.99 goal of 20', g99, 20 * 0.99 ** 6, covers=[g99, 18.83, 20])
lv.claim(l99 > g99 and gfc * 2 > loop, 'G = 20 works at 0.95 and fails at 0.99')
key(L2, 'screens.10.widget', -0.03 * 500)
slip(L2, 'screens.10.widget', 'sign', 0.03 * 500)
slip(L2, 'screens.10.widget', 'reward', 0.2 * 500)
slip(L2, 'screens.10.widget', 'net', (0.2 - 0.03) * 500)
lv.claim(close(2 * 0.10, 0.20), 'two fills at 0.10', covers=[0.10, 0.20, 0.03, 500, 100, 15])
# quiz
key(L2, 'quiz.0.widget', 2 * 0.8 / (1 - 0.64))
slip(L2, 'quiz.0.widget', 'start', 2 / (1 - 0.64))
slip(L2, 'quiz.0.widget', 'unit', 0.8 / (1 - 0.64))
lv.claim(close(sum(2 * 0.8 ** (2 * k - 1) for k in range(1, 400)), 2 * 0.8 / 0.36), 'quiz loop by series', covers=[0.36, 0.64, 0.8])
two('quiz goal 10 x 0.9^4', 10 * 0.9 ** 4, A.goal_value(10, 5, 0.9), covers=[6.561, 10 * 0.9 ** 4])
# the quiz's named slip: the loop paid on every move, gamma/(1 - gamma), which would flip the answer
slip_every_move = 0.9 / (1 - 0.9)
lv.claim(close(slip_every_move, sum(0.9 ** k for k in range(1, 2000))) and slip_every_move > 10 * 0.9 ** 4, 'quiz slip: coin on every move is 0.9/(1 - 0.9) = 9, above 6.561', covers=[slip_every_move, 0.9, 1])
lv.claim(10 * 0.9 ** 4 > A.loop_value(0.9), 'quiz: goal beats loop at 0.9 with 5 moves')
two('quiz: Q-learning max Q(start) is the loop value', max(A.q_learn(A.World('coin'), seed=0)[(ST, a)] for a in 'URDL'), v_coin, 1e-6, covers=[10.256, 6.983])

# Q-learning, seeds 0 and 1 (second seed as second method), and the trainer's loop
for kind, target in (('coin', v_coin), ('goal', v_goal), ('once', v_once)):
    for seed in (0, 1):
        w = A.World(kind)
        Q = A.q_learn(w, seed=seed)
        mq = max(Q[(w.starts[0], a)] for a in 'URDL')
        r = A.greedy_route(w, A.q_greedy_policy(w, Q), max_steps=40)[0]
        reach = w.is_end(r[-1])
        lv.claim(abs(mq - target) < 1e-6 and reach == (kind != 'coin'), f'Q-learning {kind} seed {seed}: max Q(start) {mq:.4f}, reaches goal {reach}', covers=[2000, 60, 0.5, 0.2])
tw = node(L2, 'screens.6.widget')
reps = []
nst = {'report': lambda step, loss, **k: reps.append(loss), '__name__': '__zq__'}
cwd = os.getcwd()
os.chdir(DATA)
try:
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        exec(tw['starter'], nst)
finally:
    os.chdir(cwd)
lv.claim(len(reps) == 80 and abs(reps[-1] - v_coin) < 1e-9 and node(L2, 'screens.6.canvas.params.length') >= 80, f'trainer loop: 80 reports, last {reps[-1]:.4f} = loop value')
lv.claim(all(abs(h['y'] - round(v, 4)) < 1e-12 for h, v in zip(node(L2, 'screens.6.canvas.params.hlines'), (v_coin, v_goal))), 'trainer reference lines 10.2564 and 6.9834')

# ======================= l3 =======================
L3 = 'l3'
ph = A.manhattan_phi
for cells, mv in ((['r5c1', 'r4c1', 'r3c1', 'r2c1', 'r1c1', 'r1c2', 'r1c3', 'r1c4', 'r1c5'], 'UUUURRRR'),
                  (['r5c1', 'r5c2', 'r5c3', 'r5c4', 'r5c5', 'r4c5', 'r3c5', 'r2c5', 'r1c5'], 'RRRRUUUU'),
                  (['r5c1', 'r5c2', 'r5c3', 'r5c4', 'r5c5', 'r5c4', 'r5c3', 'r4c3', 'r3c3', 'r2c3', 'r1c3', 'r1c4', 'r1c5'], 'RRRRLLUUUURR')):
    s, path = ST, [ST]
    for a in mv:
        s = A.move(s, a)
        path.append(s)
    lv.claim(['r%dc%d' % (x[0] + 1, x[1] + 1) for x in path] == cells, f'route {mv} drawn as its cells')
    bonus = sum(G ** t * A.shaped_reward(path[t], path[t + 1], G, ph) for t in range(len(mv)))
    two(f'route {mv}: discounted bonuses vs -phi(start)', bonus, -ph(ST), 1e-12, covers=[8.0])
    tot = bonus + 10 * G ** (len(mv) - 1)
    lv.claim(any(f'Bonuses 8.0000, goal {10 * G ** (len(mv) - 1):.4f}, total {tot:.4f}.' in fr['caption'] for fr in node(L3, 'screens.1.canvas.controls.0.frames')), f'route {mv} caption: total {tot:.4f}', covers=[tot, 10 * G ** (len(mv) - 1), 5.688, 13.688])
key(L3, 'screens.1.widget', -ph(ST))
slip(L3, 'screens.1.widget', 'total', v_sh)
slip(L3, 'screens.1.widget', 'sign', ph(ST))
up = two('bonus up from the start', A.shaped_reward((4, 0), (3, 0), G, ph), G * (-7) + 8, covers=[1.35, 6.65, G * 7])
key(L3, 'screens.2.widget', up)
slip(L3, 'screens.2.widget', 'nogamma', -7 + 8)
slip(L3, 'screens.2.widget', 'sign', -up)
dn = two('bonus down to the start', A.shaped_reward((3, 0), (4, 0), G, ph), G * (-8) + 7, covers=[0.6, 7.6])
key(L3, 'screens.3.widget', dn)
slip(L3, 'screens.3.widget', 'sign', -dn)
slip(L3, 'screens.3.widget', 'mirror', -up)
slip(L3, 'screens.3.widget', 'nogamma', -8 + 7)
rt = two('round trip up and back', up + G * dn, (G ** 2 - 1) * ph(ST), 1e-12, covers=[0.78])
two('round trips for ever total -phi(start)', rt / (1 - G ** 2), -ph(ST), 1e-9, covers=[8.0])
key(L3, 'screens.4.widget', v_sh)
slip(L3, 'screens.4.widget', 'plain', v_goal)
slip(L3, 'screens.4.widget', 'minus', v_goal + ph(ST))
key(L3, 'screens.6.widget', v_once)
slip(L3, 'screens.6.widget', 'disc', G + 10 * G ** 7)
slip(L3, 'screens.6.widget', 'plain', v_goal)
slip(L3, 'screens.6.widget', 'loop', v_coin)
lv.claim(len(A.World('once').states) == 50, 'take-once world has 50 states', covers=[50])
qs = [max(A.q_learn(A.World('once'), seed=s)[((ST, 0), a)] for a in 'URDL') for s in range(4)]
lv.claim(all(abs(q - v_once) < 1e-9 for q in qs) and min(qs) > 7.95, 'take-once Q-learning: seeds 0 to 3 give 7.9834, threshold 7.95', covers=[7.95])
lv.claim(close(0.5 / (1 - G), 10.0), 'trap: 0.5/(1 - 0.95) = 10', covers=[10.0])
two('l3 quiz move: 0.9 x (-4) + 5', A.shaped_reward((0, 0), (0, 1), 0.9, lambda c: {(0, 0): -5, (0, 1): -4}[c]), 1.4, 1e-12, covers=[3.6, 1.4])
key(L3, 'quiz.0.widget', 1.4)
slip(L3, 'quiz.0.widget', 'nogamma', -4 + 5)
slip(L3, 'quiz.0.widget', 'sign', -1.4)
key(L3, 'quiz.1.widget', 5.2 + 6)
slip(L3, 'quiz.1.widget', 'minus', 5.2 - 6)
slip(L3, 'quiz.1.widget', 'plain', 5.2)
lv.claim(close(0.1 * 30 - 2, 1.0), 'risk-adjusted: charge 3, result -1', covers=[3, 0.1, 10, 30, 2])
key(L3, 'screens.11.widget', 2 - 0.1 * 30)
slip(L3, 'screens.11.widget', 'sign', 0.1 * 30 - 2)
slip(L3, 'screens.11.widget', 'gross', 2)
slip(L3, 'screens.11.widget', 'charge', -0.1 * 30)
lv.claim(close(14.9834 - 6.9834, 8) and close(round(v_sh, 4) - round(v_goal, 4), 8), 'values shifted by 8')

# ======================= l4 =======================
L4 = 'l4'
for n, shown in ((4, 0.6363), (16, 1.8351), (64, 3.1745), (8, 1.2044), (32, 2.497), (2, 0.1931)):
    a = A.bon_kl(n)
    # route B: KL(best-of-n || base) as the integral of n u^(n-1) log(n u^(n-1)) over [0, 1]
    b = integrate.quad(lambda u: n * u ** (n - 1) * math.log(n * u ** (n - 1)) if u > 0 else 0.0, 0, 1, limit=200)[0]
    two(f'KL best-of-{n}: closed form vs integral', a, b, 1e-8, covers=[a, shown, math.log(n), (n - 1) / n])
key(L4, 'screens.2.widget', A.bon_kl(4))
slip(L4, 'screens.2.widget', 'log', math.log(4))
slip(L4, 'screens.2.widget', 'frac', math.log(4) - 1 / 4)
key(L4, 'screens.3.widget', A.bon_kl(16))
slip(L4, 'screens.3.widget', 'log', math.log(16))
slip(L4, 'screens.3.widget', 'frac', math.log(16) - 1 / 16)
key(L4, 'quiz.0.widget', A.bon_kl(8))
slip(L4, 'quiz.0.widget', 'log', math.log(8))
slip(L4, 'quiz.0.widget', 'frac', math.log(8) - 1 / 8)
lv.claim(close(math.log(4) * 1, 1.3863, 1e-4) and abs(math.log(4) - 1.3863) < 5e-5, 'ln 4 = 1.3863; fourfold n adds ln 4', covers=[1.39, 1.3863, 1.8, 2.0794, 0.875])
lv.claim(abs(math.log(1000) - 0.999 - 5.91) < 0.005 and abs(A.bon_kl(16) - 1.84) < 0.005, 'best-of-1,000 KL 5.91; n = 16 about 1.84', covers=[5.91, 1.84, 0.999, 1000])
# simulations: module (seed 0), seed 1, and an independent vectorised route
sims = {}
for err in ('normal', 't'):
    for n in (1, 4, 16, 64, 256, 1024):
        a0 = A.best_of_n_gold(n, err, 20000, 0)
        a1 = A.best_of_n_gold(n, err, 20000, 1)
        sims[(err, n)] = a0
        lv.claim(abs(a0[0] - a1[0]) < 0.02, f'{err} n={n}: seeds 0 and 1 agree to 0.02 ({a0[0]:.4f}, {a1[0]:.4f})', covers=[a0[0], a1[0], a0[1], 0.02, 20000])
rng = np.random.default_rng(0)
g = rng.standard_normal((20000, 16))
e = 0.5 * rng.standard_normal((20000, 16))
k = (g + e).argmax(1)
two('normal n = 16 by hand-vectorised route', float(g[np.arange(20000), k].mean()), sims[('normal', 16)][0], 1e-12)
for n in (4, 16, 64, 256, 1024):
    lv.claim(abs(sims[('normal', n)][0] - sims[('normal', n)][1] / 1.25) < 0.01, f'normal n={n}: true = proxy/1.25 within 0.01', covers=[1.25, sims[('normal', n)][1] / 1.25])
gn = [sims[('normal', n)][0] for n in (1, 4, 16, 64, 256, 1024)]
gt = [sims[('t', n)][0] for n in (1, 4, 16, 64, 256, 1024)]
pt = [sims[('t', n)][1] for n in (1, 4, 16, 64, 256, 1024)]
sr = node(L4, 'screens.1.canvas.params.series')
lv.claim(sr[0]['values'] == [round(x, 4) for x in gn] and sr[1]['values'] == [round(x, 4) for x in gt] and sr[2]['values'] == [round(x, 4) for x in pt], 'explore series are the seed-0 simulations to 4 places')
lv.claim(all(gn[i] < gn[i + 1] for i in range(5)) and max(range(6), key=lambda i: gt[i]) == 2 and all(gt[i] > gt[i + 1] for i in range(2, 5)), 'normal rises; heavy tails peak at n = 16 then fall')
key(L4, 'screens.1.widget', 16)
slip(L4, 'screens.1.widget', 'max', 1024)
slip(L4, 'screens.1.widget', 'four', 4)
for fid, path in (('l4', 'screens.4.canvas.params.rows'), ('l4', 'screens.7.canvas.params.rows'), ('l4', 'screens.8.canvas.params.rows')):
    lv._cover(*[x for row in node(fid, path) for x in row])
lv.claim(node(L4, 'screens.4.canvas.params.rows') == [['4', '%.2f' % sims[('normal', 4)][1], '%.3f' % sims[('normal', 4)][0]], ['16', '%.2f' % sims[('normal', 16)][1], '?'], ['64', '%.2f' % sims[('normal', 64)][1], '%.3f' % sims[('normal', 64)][0]]], 'normal table from the simulation')
lv.claim(node(L4, 'screens.7.canvas.params.rows') == [[str(n), '%.2f' % sims[('t', n)][1], '%.3f' % sims[('t', n)][0]] for n in (16, 64, 256, 1024)], 'trap table from the heavy-tailed simulation')
lv.claim(node(L4, 'screens.8.canvas.params.rows')[0][1:] == ['%.3f' % sims[('normal', n)][0] for n in (4, 16, 64, 256, 1024)], 'edge table from the normal simulation')
key(L4, 'screens.4.widget', 1.98 / 1.25)
slip(L4, 'screens.4.widget', 'times', 1.98 * 1.25)
slip(L4, 'screens.4.widget', 'proxy', 1.98)
lv.shown_route(L4, 'screens[4].widget', lambda p, v: p / v, (1.98, 1.25), exact_inputs=(sims[('normal', 16)][1], 1.25))
lv.claim(close(1 + 0.5 ** 2, 1.25), 'variance of p is 1 + 0.25', covers=[0.25])
tail6 = two('P(T_1.5 > 6): SciPy sf vs numerical integral of the density', stats.t.sf(6, 1.5), integrate.quad(lambda x: stats.t.pdf(x, 1.5), 6, np.inf)[0], 1e-6, covers=[0.0251])
key(L4, 'screens.5.widget', tail6)
slip(L4, 'screens.5.widget', 'two', 2 * tail6)
slip(L4, 'screens.5.widget', 'three', stats.t.sf(3, 1.5))
lv.claim(stats.norm.sf(6) < 1.5e-9 and abs(1 / tail6 - 40) < 1, 'normal above 6 about 1e-9; one in 40', covers=[40])
sx = node(L4, 'screens.6.canvas.params.rows')
v16 = A.best_of_n_gold(16, 't', 4000, 0)[0]
v256 = A.best_of_n_gold(256, 't', 4000, 0)[0]
lv.claim(sx[0][1] == '%.3f' % sims[('normal', 16)][0] and sx[1][1] == '%.3f' % v16 and sx[2][1] == '%.3f' % v256 and v256 < v16, 'code-screen table: seed-0 runs', covers=[v16, v256, 4000])
mx = two('mean of the best of 1,000 standard normals: quadrature vs simulation', integrate.quad(lambda x: x * 1000 * stats.norm.pdf(x) * stats.norm.cdf(x) ** 999, -10, 10)[0],
         float(np.random.default_rng(5).standard_normal((20000, 1000)).max(1).mean()), 2e-3, covers=[3.2414])
ceil = math.sqrt(2 * math.log(1000))
lv.claim(mx < ceil and abs(ceil - 3.7169) < 5e-5, 'sqrt(2 ln 1000) = 3.7169 is above the mean (a ceiling)', covers=[3.7169])
key(L4, 'screens.10.widget', 0.5 * mx)
slip(L4, 'screens.10.widget', 'ceiling', 0.5 * ceil)
slip(L4, 'screens.10.widget', 'zero', 0)
slip(L4, 'screens.10.widget', 'unit', mx)
lv.shown_route(L4, 'screens[10].widget', lambda a, b: a * b, (0.5, 3.2414), exact_inputs=(0.5, mx))
key(L4, 'quiz.1.widget', 2.4 / 2)
slip(L4, 'quiz.1.widget', 'proxy', 2.4)
slip(L4, 'quiz.1.widget', 'times', 4.8)

# ======================= review and homework =======================
R = 'review'
l85 = A.loop_value(0.85)
two('review: loop at 0.85 by series', l85, sum(0.85 ** (2 * k - 1) for k in range(1, 400)), covers=[l85, 0.2775])
key(R, 'items.1.widget', l85)
slip(R, 'items.1.widget', 'start', 1 / (1 - 0.85 ** 2))
slip(R, 'items.1.widget', 'every', 0.85 / 0.15)
key(R, 'items.2.widget', l85 / 0.85 ** 4)
slip(R, 'items.2.widget', 'five', l85 / 0.85 ** 5)
slip(R, 'items.2.widget', 'loop', l85)
lv.shown_route(R, 'items[2].widget', lambda a, b: a / b, (3.0631, 0.522006), exact_inputs=(l85, 0.85 ** 4))
lv.claim(abs(0.85 ** 4 - 0.522006) < 5e-7, '0.85^4 = 0.522006', covers=[0.522006, 3.0631])
key(R, 'items.3.widget', A.shaped_reward((0, 1), (0, 2), G, ph))
slip(R, 'items.3.widget', 'nogamma', 1)
slip(R, 'items.3.widget', 'sign', -1.1)
lv.claim(close(G * 2, 1.9), '0.95 x 2 = 1.9', covers=[1.9])
key(R, 'items.5.widget', A.bon_kl(32))
slip(R, 'items.5.widget', 'log', math.log(32))
slip(R, 'items.5.widget', 'frac', math.log(32) - 1 / 32)
lv.claim(close(31 / 32, 0.96875), '31/32', covers=[0.96875, 3.4657])
key(R, 'items.6.widget', 2.5 / (1 + 0.75 ** 2))
slip(R, 'items.6.widget', 'proxy', 2.5)
slip(R, 'items.6.widget', 'times', 2.5 * 1.5625)
lv.claim(close(1 + 0.75 ** 2, 1.5625), 'variance 1.5625', covers=[1.5625, 0.75])
H = 'homework'
th99 = A.loop_value(0.99) / 0.99 ** 6
key(H, 'items.3.widget', th99)
slip(H, 'items.3.widget', 'seven', A.loop_value(0.99) / 0.99 ** 7)
slip(H, 'items.3.widget', 'loop', A.loop_value(0.99))
lv.shown_route(H, 'items[3].widget', lambda a, b: a / b, (49.7487, 0.941480), exact_inputs=(A.loop_value(0.99), 0.99 ** 6))
lv.claim(abs(0.99 ** 6 - 0.941480) < 5e-7 and abs(A.loop_value(0.99) - 49.7487) < 5e-5 and th99 / gstar > 3.9, '0.99 figures; the bar rose fourfold', covers=[0.941480, 49.7487])
lv.claim(abs(A.World('coin').gamma - 0.95) < 1e-12, 'level discount 0.95', covers=[0.95, 0.9])
HW = F(H)['items']
lv.claim(HW[1]['canvas']['params']['rows'][0][1:] == [str(round(x, 4)) for x in gt] and HW[1]['canvas']['params']['rows'][1][1:] == [str(round(x, 4)) for x in gn], 'homework peak table is the seed-0 simulation')


# ======================= code widgets =======================
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(cl(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(cl(p, q) for p, q in zip(x, y))
        if x is None or y is None or isinstance(x, bool) or isinstance(y, bool):
            return x == y
        rt, at = tol if tol else (1e-9, 1e-12)
        return math.isclose(float(x), float(y), rel_tol=rt, abs_tol=at)
    return cl(a, ex) if cmp == 'isclose' else flat(a) == flat(ex)


def first_fail(w, src):
    ns = {'__name__': '__zq__', '__learner_source__': src}
    try:
        exec(ZQ_LIB, ns)
        exec((w.get('prelude') or '') + '\n', ns)
        exec(src, ns)
    except Exception:
        return -1
    for i, c in enumerate(w['tests']):
        try:
            if c.get('setup'):
                exec(c['setup'], ns)
            t = c.get('tol')
            ok = judge(eval(c['call'], ns), eval(c['expect']), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
        except Exception:
            ok = False
        if not ok:
            return i + 1
    return 0


nw = nm = 0
for fid, doc in lv.files.items():
    units = [(f'screens[{i}]', u) for i, u in enumerate(doc.get('screens', []))] + [(f'items[{i}]', u) for i, u in enumerate(doc.get('items', []))]
    for path, u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {path}'
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''), c.get('call', ''))
        lv._cover(w.get('how', ''))
print(f'code widgets {nw}, mutants {nm}')

# hidden-test expectations by route A (the module), against each widget's stated expect
w = node(L2, 'screens.4.widget')
lv.claim([eval(c['expect']) for c in w['tests']] == [A.loop_value(0.95), A.goal_value(10, 7, 0.95), A.loop_value(0.9), A.goal_value(10, 7, 0.9), 3] or
         all(close(eval(c['expect']), v, 1e-12) for c, v in zip(w['tests'], [A.loop_value(0.95), A.goal_value(10, 7, 0.95), A.loop_value(0.9), A.goal_value(10, 7, 0.9), 3])), 'l2 sums: expects from the module')
w = node(L3, 'screens.5.widget')
V3 = {s: 0.0 for s in A.CELLS}
for _ in range(3):
    V3 = {s: 0.0 if s == A.GOAL else max((10.0 if A.move(s, a) == A.GOAL else 0.0) + A.shaped_reward(s, A.move(s, a), G, ph) + (0.0 if A.move(s, a) == A.GOAL else G * V3[A.move(s, a)]) for a in 'URDL') for s in A.CELLS}
three = vi_b(shape_x, G)  # noqa: F841 (converged route B used above)
lv.claim(close(eval(w['tests'][3]['expect']), V3[ST], 1e-12) and close(eval(w['tests'][4]['expect']), v_sh, 1e-9), f'l3 shaped: 3 sweeps {V3[ST]:.4f}, converged 14.9834', covers=[V3[ST], 3.7131, 500])
w = node(L3, 'screens.7.widget')
lv.claim(close(eval(w['tests'][4]['expect']), sum(A.q_learn(A.World('once'), episodes=10, seed=0).values()), 1e-12), 'l3 take-once: Q sum after 10 episodes from the module')
w = node(L4, 'screens.6.widget')
lv.claim(judge(A.best_of_n_gold(4, 'normal', 5, 0), eval(w['tests'][4]['expect']), 'isclose'), 'l4 tiny seeded run from the module')
w = HW[0]['widget']
nsh = {}
exec(w['prelude'], nsh)
for c in w['tests']:
    pass
fn_b = {'COIN_R': (coin_x, 0.95), 'GOAL_R': (none_x, 0.95)}
for name, f, gm, val in (('COIN_R', coin_x, 0.95, v_coin), ('GOAL_R', none_x, 0.95, v_goal), ('SHAPED_R', shape_x, 0.95, v_sh)):
    lv.claim(close(vi_b(f, gm)[0][IDX[ST]], val, 1e-9), f'homework {name}: array VI matches {val:.4f}')
far_x = lambda s, a, s2: 1.0 if s2 == (0, 0) and s != (0, 0) else 0.0
v_far9 = vi_b(far_x, 0.9)[0][IDX[ST]]
two('homework far coin at 0.9: array VI vs coin (0.9^3) then goal (0.9^7)', v_far9, 0.9 ** 3 + 10 * 0.9 ** 7, 1e-9)
lv.claim(route_b(vi_b(far_x, 0.95)[1])[-2:] in ([(0, 0), (0, 1)], [(0, 1), (0, 0)]), 'far coin at 0.95 loops between (0,0) and (0,1)')
two('homework coin at 0.9: 1 + 10 x 0.9^7', vi_b(coin_x, 0.9)[0][IDX[ST]], 1 + 10 * 0.9 ** 7)

lv.claim(close(sum(G ** (2 * k - 1) for k in range(1, 201)), loop, 1e-8), 'slider maximum of 200 visits reaches the loop value to 4 places', covers=[200, 0.85, 32, 31])
lv.expect(R, 'items[5].feedback.byKey.frac', '$1/32$')
lv.expect(L4, 'quiz[0].feedback.byKey.frac', '$1/8$')
lv.claim(os.path.getsize(os.path.join(DATA, 'as_ops_l1.py')) < 262144, 'as_ops_l1.py under 256 KB')
# ======================= problems-1 =======================
# Route A: closed forms (geometric series, potential shaping, Gaussian conditioning, quadrature for the best of 19 normals).
# Route B: value iteration on a corridor of cells (NumPy), a seeded best-of-19 simulation, exact fractions for the trader.
PR = 'problems'
from fractions import Fraction as Fr  # noqa: E402


def corridor_values(n_cells, station, end, pay_station, pay_end, gamma, phi=None, sweeps=3000):
    """Route B: value iteration on cells 0..n_cells-1, moves left and right (a move into the wall stays put); entering
    `station` from another cell pays pay_station every time, entering `end` pays pay_end and ends the episode; with phi,
    every move also earns gamma * phi(s2) - phi(s) (phi = 0 at the end). Returns V as an array."""
    V = np.zeros(n_cells)
    for _ in range(sweeps):
        W = np.zeros(n_cells)
        for s in range(n_cells):
            if s == end:
                continue
            best = -1e18
            for d in (-1, 1):
                s2 = min(max(s + d, 0), n_cells - 1)
                r = (pay_station if (s2 == station and s2 != s) else 0.0) + (pay_end if s2 == end else 0.0)
                if phi is not None:
                    r += gamma * (0.0 if s2 == end else phi(s2)) - phi(s)
                best = max(best, r + (0.0 if s2 == end else gamma * V[s2]))
            W[s] = best
        V = W
    return V


def straight_home(start, end, pay_end, gamma, phi=None):
    """Route B for heading straight to the end: step by step, discounted sum of what each move pays."""
    tot, s, t = 0.0, start, 0
    while s != end:
        s2 = s + (1 if end > s else -1)
        r = (pay_end if s2 == end else 0.0) + ((gamma * (0.0 if s2 == end else phi(s2)) - phi(s)) if phi else 0.0)
        tot += gamma ** t * r
        s, t = s2, t + 1
    return tot


# P1: aisle cells 0..7, station at 1, bay at 7 (6 moves from the station)
g1 = 0.8
loop1 = 3 * g1 / (1 - g1 ** 2)
bay1 = 20 * g1 ** 5
V1 = corridor_values(8, 1, 7, 3.0, 20.0, g1)
two('P1 loop: 3g/(1-g^2) vs value iteration at the station (loop is optimal)', loop1, float(V1[1]), 1e-9, covers=[loop1, 2.4, 0.36, 0.64, 0.32768])
two('P1 loop: series of +3 on even moves', loop1, sum(3 * g1 ** (2 * k - 1) for k in range(1, 400)), 1e-12)
two('P1 bay: 20 g^5 vs stepping the route', bay1, straight_home(1, 7, 20.0, g1), 1e-12, covers=[bay1, 20 * g1 ** 5])
key(PR, 'items.0.parts.0.widget', loop1)
slip(PR, 'items.0.parts.0.widget', 'first', 3 / (1 - g1 ** 2))
slip(PR, 'items.0.parts.0.widget', 'every', 3 * g1 / (1 - g1))
key(PR, 'items.0.parts.1.widget', bay1)
slip(PR, 'items.0.parts.1.widget', 'six', 20 * g1 ** 6)
slip(PR, 'items.0.parts.1.widget', 'flat', 20)
lv.claim(bay1 < loop1, 'P1: the bay (6.5536) is just under the loop (6.6667) at 0.8', covers=[bay1, loop1])
ratio = lambda gg: 20 / 3 * gg ** 4 * (1 - gg ** 2)
lv.claim(close(ratio(g1), bay1 / loop1, 1e-12), 'P1: ratio formula (20/3) g^4 (1 - g^2) equals bay/loop at 0.8', covers=[20 / 3])
grid = np.linspace(1e-4, 1 - 1e-4, 200001)
gpk = float(grid[np.argmax(ratio(grid))])
two('P1 peak ratio: 80/81 at g^2 = 2/3 vs a grid search over gamma', float(Fr(20, 3) * Fr(4, 9) * Fr(1, 3)), float(ratio(grid).max()), 1e-8, covers=[80 / 81, 2 / 3, 4 / 9, 1 / 3])
lv.claim(abs(gpk ** 2 - 2 / 3) < 1e-4 and Fr(20, 3) * Fr(4, 9) * Fr(1, 3) == Fr(80, 81), f'P1: grid peak at g^2 = {gpk ** 2:.5f} (2/3); derivative 4g^3 - 6g^5 = 0 there', covers=[2 / 3])
key(PR, 'items.0.parts.2.widget', 80 / 81)
slip(PR, 'items.0.parts.2.widget', 'gamma', ratio(2 / 3))
slip(PR, 'items.0.parts.2.widget', 'half', ratio(math.sqrt(0.5)))
lv.claim(ratio(grid).max() < 1, 'P1: the ratio stays below 1 at every discount, so the loop wins at every gamma', covers=[0.988])
lv.claim(close(4 * gpk ** 3 - 6 * gpk ** 5, 0, 1e-3), 'P1: derivative of g^4 - g^6 vanishes at the peak', covers=[1 / 2])

# P2: corridor cells 0..7, base at 7, checkpoint at 1 (6 moves from the base), cell 0 one further away
g2 = 0.9
phi2 = lambda s: -(7 - s)
b_out = g2 * phi2(0) - phi2(1)
b_back = g2 * phi2(1) - phi2(0)
lv.claim(close(b_out, -0.3) and close(b_back, 1.6) and phi2(1) == -6 and phi2(0) == -7, 'P2: bonuses -0.3 out, 1.6 back (phi -6 and -7)', covers=[b_out, b_back, -6.3, 5.4, -6, -7])
key(PR, 'items.1.parts.0.widget', b_out)
slip(PR, 'items.1.parts.0.widget', 'sign', -b_out)
slip(PR, 'items.1.parts.0.widget', 'nogamma', phi2(0) - phi2(1))
key(PR, 'items.1.parts.1.widget', b_back)
slip(PR, 'items.1.parts.1.widget', 'sign', -b_back)
slip(PR, 'items.1.parts.1.widget', 'nogamma', phi2(1) - phi2(0))
trip = b_out + g2 * b_back
rise = trip / (1 - g2 ** 2)
two('P2 rise of the loop: 1.14/0.19 vs -phi(checkpoint)', rise, -phi2(1), 1e-12, covers=[rise, trip, 0.19, 0.81, 1.14])
loop2 = 2 * g2 / (1 - g2 ** 2)
home2 = 15 * g2 ** 5
Vs = corridor_values(8, 1, 7, 2.0, 15.0, g2, phi=phi2)
V0 = corridor_values(8, 1, 7, 2.0, 15.0, g2)
two('P2 shaped loop: value iteration at the checkpoint vs loop + 6', float(Vs[1]), loop2 + 6, 1e-9, covers=[loop2 + 6, 15.474])
two('P2 unshaped loop: value iteration vs 2g/(1-g^2)', float(V0[1]), loop2, 1e-9, covers=[loop2, 9.474])
two('P2 shaped home: stepping the route vs 15 g^5 + 6', straight_home(1, 7, 15.0, g2, phi=phi2), home2 + 6, 1e-12, covers=[home2 + 6, home2, 0.59049])
key(PR, 'items.1.parts.2.widget', rise)
slip(PR, 'items.1.parts.2.widget', 'once', trip)
slip(PR, 'items.1.parts.2.widget', 'ratio', trip / (1 - g2))
slip(PR, 'items.1.parts.2.widget', 'plain', b_out + b_back)
key(PR, 'items.1.parts.3.widget', home2 + 6)
slip(PR, 'items.1.parts.3.widget', 'noshape', home2)
slip(PR, 'items.1.parts.3.widget', 'six', 15 * g2 ** 6 + 6)
lv.claim(loop2 + 6 > home2 + 6 and float(Vs[1]) > straight_home(1, 7, 15.0, g2, phi=phi2), 'P2: shaped loop 15.474 beats shaped home 14.857: the drone still loops', covers=[15.474, 14.857, 9.474])

# P3: best of n under a KL cap of 2 nats, error sd 0.8
klf = lambda n: math.log(n) - (n - 1) / n
kl_q = lambda n: integrate.quad(lambda u: n * u ** (n - 1) * math.log(n * u ** (n - 1)) if u > 0 else 0.0, 0, 1, limit=200)[0]
nmax = max(n for n in range(1, 200) if klf(n) <= 2)
two('P3 KL at 19: formula vs quadrature', klf(19), kl_q(19), 1e-7, covers=[klf(19), 18 / 19])
two('P3 KL at 20: formula vs quadrature', klf(20), kl_q(20), 1e-7, covers=[klf(20), 19 / 20])
lv.claim(nmax == 19 and klf(19) <= 2 < klf(20), 'P3: the largest n with KL <= 2 is 19', covers=[19, 2])
key(PR, 'items.2.parts.0.widget', nmax)
slip(PR, 'items.2.parts.0.widget', 'lnonly', math.floor(math.exp(2)))
slip(PR, 'items.2.parts.0.widget', 'over', nmax + 1)
em19 = integrate.quad(lambda x: x * 19 * stats.norm.pdf(x) * stats.norm.cdf(x) ** 18, -12, 12, epsabs=1e-13)[0]
rng = np.random.default_rng(2026)
draws = rng.standard_normal((200000, 19))
two('P3 best of 19 normals: quadrature vs 200,000 seeded draws', em19, float(draws.max(1).mean()), 0.003, covers=[em19, 1.8445])
lv.expect(PR, 'items[2].parts[1].question', '1.8445')
sdp = math.sqrt(1 + 0.8 ** 2)
mp = sdp * em19
mg = em19 / sdp
gs = rng.standard_normal((200000, 19))
ps = gs + 0.8 * rng.standard_normal((200000, 19))
pick = ps.argmax(1)
sim_p = float(ps[np.arange(200000), pick].mean())
sim_g = float(gs[np.arange(200000), pick].mean())
two('P3 kept mean score: sd x E[max] vs simulation', mp, sim_p, 0.005, covers=[mp, sdp, 1.2806, 1.64])
two('P3 kept true quality: E[max]/sd vs simulation', mg, sim_g, 0.005, covers=[mg])
key(PR, 'items.2.parts.1.widget', mp)
slip(PR, 'items.2.parts.1.widget', 'unscaled', round(em19, 4))
slip(PR, 'items.2.parts.1.widget', 'variance', 1.64 * em19)
key(PR, 'items.2.parts.2.widget', mg)
slip(PR, 'items.2.parts.2.widget', 'noshrink', 2.362)
slip(PR, 'items.2.parts.2.widget', 'sd', 2.362 / sdp)
slip(PR, 'items.2.parts.2.widget', 'error', 2.362 * 0.64 / 1.64)
two('P3 real share: 1/1.64 vs 1.440/2.362 vs simulation', 1 / 1.64, sim_g / sim_p, 0.005, covers=[1 / 1.64, 0.61, 61])
key(PR, 'items.2.parts.3.widget', mg / mp)
slip(PR, 'items.2.parts.3.widget', 'error', 0.64 / 1.64)
slip(PR, 'items.2.parts.3.widget', 'sd', 1 / sdp)
lv.claim(round(1 - 0.61, 2) == 0.39, 'P3: the error share is the other 39%', covers=[0.39, 39])
lv.shown_route(PR, 'items[2].parts[1]', lambda s, e: s * e, (1.2806, 1.8445), exact_inputs=(sdp, em19))
lv.shown_route(PR, 'items[2].parts[2]', lambda p: p / 1.64, (2.362,), exact_inputs=(mp,))
lv.shown_route(PR, 'items[2].parts[3]', lambda gq, p: gq / p, (1.440, 2.362), exact_inputs=(mg, mp))

# P4: the trader (exact fractions, then a seeded simulation of years)
pnlB = Fr(7, 10) * 12 - Fr(3, 10) * 25
bonB = Fr(7, 10) * Fr(15, 100) * 12
bonA = Fr(15, 100) * 4
yrs = np.random.default_rng(7).random(400000) < 0.7
simB = np.where(yrs, 12.0, -25.0)
two('P4 E[P&L of B]: exact vs 400,000 simulated years', float(pnlB), float(simB.mean()), 0.06, covers=[float(pnlB), 8.4, 7.5, 25, 12, 0.7, 0.3])
two('P4 E[bonus under B]: exact vs simulation', float(bonB), float((0.15 * np.maximum(simB, 0)).mean()), 0.01, covers=[float(bonB), 1.8, 0.6, float(bonA)])
key(PR, 'items.3.parts.0.widget', float(pnlB))
slip(PR, 'items.3.parts.0.widget', 'gains', float(Fr(7, 10) * 12))
slip(PR, 'items.3.parts.0.widget', 'plain', 12 - 25)
key(PR, 'items.3.parts.1.widget', float(bonB))
slip(PR, 'items.3.parts.1.widget', 'mean', float(Fr(15, 100) * pnlB))
keepB = pnlB - bonB
lv.claim(keepB == Fr(-36, 100) and 4 - bonA == Fr(34, 10), 'P4: the firm keeps -0.36 under B and 3.4 under A', covers=[float(keepB), 3.4, 0.36])
key(PR, 'items.3.parts.2.widget', float(keepB))
slip(PR, 'items.3.parts.2.widget', 'mean', float(pnlB - Fr(15, 100) * pnlB))
slip(PR, 'items.3.parts.2.widget', 'sign', float(-keepB))
capB = Fr(7, 10) * min(Fr(15, 100) * 12, 1)
lv.claim(capB == Fr(7, 10) and capB > bonA, 'P4 option: a £1m cap still pays 0.7 under B, above A', covers=[0.7, 1])
lv.claim(Fr(7, 10) * Fr(20, 100) * 12 == Fr(168, 100) and Fr(20, 100) * 4 == Fr(8, 10), 'P4 option: a 20% share pays 1.68 under B against 0.8', covers=[2.4, 1.68, 0.8, 20])
lv.claim(Fr(15, 100) * pnlB == Fr(135, 1000) and Fr(15, 100) * pnlB < bonA, 'P4: with the sign kept B pays 0.135 against A 0.6', covers=[0.135, 0.15, 15])

lv.check_wrongs()
lv.check_slips()
lv.report()
