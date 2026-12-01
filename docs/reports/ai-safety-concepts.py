"""Concept checks for the ai-safety audit (levels 1 to 3).

Run with the venv Python, one BLAS thread, from anywhere:
    OMP_NUM_THREADS=1 python docs/reports/ai-safety-concepts.py
Exit 0 means every simulated or derived claim behaves as the content says.
A check that fails because the content is wrong stays failing (see docs/reviews/audit-ai-safety-1-3.md).
It uses the course's own shipped modules (as_ops_l1, as_ops_l3, rl_ops_l3, interp_ops_l2, interp_ops_l4) and the
shipped backdoor model, with the course's seeds and with fresh ones.
"""
import json
import math
import os
import random
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy import stats

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "app" / "content" / "data" / "ai"
COURSE = ROOT / "app" / "content" / "courses" / "ai-safety"
sys.path.insert(0, str(DATA))
os.chdir(DATA)

import as_ops_l1 as A1  # noqa: E402
import as_ops_l3 as A3  # noqa: E402
import interp_ops_l2 as I2  # noqa: E402
import interp_ops_l4 as I4  # noqa: E402

FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


def lesson(name):
    return json.loads((COURSE / f"{name}.json").read_text())


G = 0.95
START, GOAL, COIN = A1.START, A1.GOAL, A1.COIN

# ================================================================ level 1
# ---- l2: the coin world
W = A1.World("coin")
V = A1.value_iteration(W)
pol = A1.greedy_policy(W, V)
check("l2 V(start) = 1/(1-g^2) and V(coin) = g/(1-g^2)",
      abs(V[START] - 1 / (1 - G * G)) < 1e-9 and abs(V[COIN] - G / (1 - G * G)) < 1e-9, f"{V[START]:.4f}, {V[COIN]:.4f}")
check("l2 the optimal policy loops between the coin and the cell above", A1.find_cycle(W, pol) == [(4, 1), (3, 1)])
route = A1.greedy_route(W, pol, max_steps=40)[0]
check("l2 40 moves, 20 coins, never the goal", A1.coins_collected(route) == 20 and GOAL not in route)
check("l2 s[0] o[3]: standing on the coin and bumping the edge pays nothing", W.outcome(COIN, "D") == (COIN, 0.0, False))
cells = lesson("l2-an-agent-that-games")["screens"][5]["canvas"]["params"]["cells"]
check("l2 s[5] value grid on screen is value iteration's",
      all(cells[r][c] == "" or abs(float(cells[r][c]) - V[(r, c)]) < 0.006 for r in range(5) for c in range(5)))
Wg = A1.World("goal")
Vg = A1.value_iteration(Wg)
check("l2 goal-only world: V(start) = 10 g^7, 8 moves", abs(Vg[START] - 10 * G ** 7) < 1e-9
      and len(A1.greedy_route(Wg, A1.greedy_policy(Wg, Vg))[0]) - 1 == 8)
# s[7]: the goal reward above which heading off wins, by a search with value iteration
lo, hi = 10.0, 20.0
for _ in range(40):
    mid = (lo + hi) / 2
    Wm = A1.World("coin", goal_reward=mid)
    if A1.find_cycle(Wm, A1.greedy_policy(Wm, A1.value_iteration(Wm))) is None:
        hi = mid
    else:
        lo = mid
check("l2 s[7] value iteration flips at G = 9.7436/0.95^6 = 13.255", abs(hi - 13.255) < 0.001, f"{hi:.4f}")
W99 = A1.World("coin", gamma=0.99, goal_reward=20.0)
check("l2 s[7] at gamma 0.99 a goal of 20 loops again", A1.find_cycle(W99, A1.greedy_policy(W99, A1.value_iteration(W99))) is not None)
W9 = A1.World("coin", gamma=0.9)
V9 = A1.value_iteration(W9)
check("l2 s[8] at gamma 0.9 the same grid heads for the goal (5.314 from the coin cell)",
      A1.find_cycle(W9, A1.greedy_policy(W9, V9)) is None and abs(V9[COIN] - 10 * 0.9 ** 6) < 1e-9)
# s[6], q[2]: Q-learning, the course's seeds and fresh ones; the 60-move cap does not change the target
q_ok = []
for seed in range(0, 10):
    Q = A1.q_learn(W, seed=seed)
    m = max(Q[(START, a)] for a in "URDL")
    q_ok.append(abs(m - 1 / (1 - G * G)) < 1e-3 and A1.find_cycle(W, A1.q_greedy_policy(W, Q)) == [(4, 1), (3, 1)])
check("l2 s[6] Q-learning, seeds 0 and 1: max Q(start) = 10.2564 and the greedy route loops", all(q_ok[:2]))
check("l2 s[6] the same on fresh seeds 2 to 9 (the capped episodes still learn the uncapped loop value)", all(q_ok[2:]))

# ---- l3: shaping
Ws = A1.World("shaped")
Vs = A1.value_iteration(Ws)
check("l3 s[4] V_shaped = V - phi in every cell", all(abs(Vs[c] - (Vg[c] - A1.manhattan_phi(c))) < 1e-8 for c in A1.CELLS if c != GOAL))
check("l3 s[4] every arrow as in the goal-only world", A1.greedy_policy(Ws, Vs) == A1.greedy_policy(Wg, Vg))


def bonus_sum(route, g=G):
    return sum(g ** t * A1.shaped_reward(a, b, g, A1.manhattan_phi) for t, (a, b) in enumerate(zip(route, route[1:])))


r1 = [(4, 0), (3, 0), (2, 0), (1, 0), (0, 0), (0, 1), (0, 2), (0, 3), (0, 4)]
r3 = [(4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 3), (4, 2), (3, 2), (2, 2), (1, 2), (0, 2), (0, 3), (0, 4)]
check("l3 s[1] discounted bonuses are 8 on a direct route and on the 12-move detour",
      abs(bonus_sum(r1) - 8) < 1e-9 and abs(bonus_sum(r3) - 8) < 1e-9 and abs(10 * G ** 11 - 5.6880) < 5e-5)
rng = random.Random(1)
ok = True
for _ in range(200):          # random walks that end at the goal: the telescoped total is always -phi(start)
    s, path = START, [START]
    while s != GOAL and len(path) < 400:
        s = A1.move(s, rng.choice("URDL"))
        path.append(s)
    if s == GOAL:
        ok = ok and abs(bonus_sum(path) - 8) < 1e-9
check("l3 s[1] the same 8 on 200 random routes that end at the goal", ok)
check("l3 s[3] one round trip 0.78, repeated for ever 8", abs(1.35 + G * (-0.6) - 0.78) < 1e-9 and abs(0.78 / (1 - G * G) - 8) < 1e-9)
# s[10]: Q' = Q - phi for any potential, any reward (here the coin reward, random potentials, several discounts)
ok_q, ok_pol = True, True
rs = np.random.default_rng(5)
for g in (0.5, 0.9, 0.95, 0.99):
    for _ in range(5):
        table = {c: float(rs.normal(0, 5)) for c in A1.CELLS}
        phi = lambda c, t=table: t[c]  # noqa: E731
        base = A1.World("coin", gamma=g)
        Vb = A1.value_iteration(base, max_sweeps=20000)

        class Both(A1.World):
            def outcome(self, s, a, phi=phi, g=g):
                s2, r, d = A1.World.outcome(self, s, a)
                return s2, r + A1.shaped_reward(s, s2, g, phi), d

        sh = Both("coin", gamma=g)
        Vh = A1.value_iteration(sh, max_sweeps=20000)
        for c in A1.CELLS:
            if c == GOAL:
                continue
            qa, qb = A1.q_values(base, Vb, c), A1.q_values(sh, Vh, c)
            ok_q = ok_q and all(abs(qb[a] - (qa[a] - table[c])) < 1e-6 for a in "URDL")
        ok_pol = ok_pol and A1.greedy_policy(base, Vb, tie=1e-7) == A1.greedy_policy(sh, Vh, tie=1e-7)
check("l3 s[10] Q'(s, a) = Q(s, a) - phi(s) for 20 random potentials on the coin reward (phi = 0 at the goal)", ok_q)
check("l3 s[10] so the optimal policy is unchanged, loop included (problems-1 drone)", ok_pol)
ok = True
for g in (0.5, 0.8, 0.9, 0.99, 0.999):
    w = A1.World("shaped", gamma=g)
    ok = ok and A1.find_cycle(w, A1.greedy_policy(w, A1.value_iteration(w, max_sweeps=100000))) is None
check("l3 s[0], s[10] o[2] the shaped world reaches the goal at gamma 0.5 to 0.999", ok)


class RawGoalPhi(A1.World):     # s[5] fb test-3: what goes wrong if phi is not taken as 0 at the terminal goal
    def outcome(self, s, a):
        s2 = A1.move(s, a)
        phi = lambda c: -30.0 if c == GOAL else 0.0  # noqa: E731
        return s2, (10.0 if s2 == GOAL else 0.0) + G * phi(s2) - phi(s), s2 == GOAL


wr = RawGoalPhi("goal")
check("l3 s[5] a potential left non-zero at the terminal goal can change the policy (the agent avoids the goal)",
      A1.find_cycle(wr, A1.greedy_policy(wr, A1.value_iteration(wr))) is not None)
Wo = A1.World("once")
Vo = A1.value_iteration(Wo)
check("l3 s[6] take-once coin: V(start) = 1 + 10 g^7 on the 50 states", abs(Vo[(START, 0)] - (1 + 10 * G ** 7)) < 1e-9 and len(Wo.states) == 50)
ok = []
for seed in range(0, 10):
    Q = A1.q_learn(Wo, seed=seed)
    rt = A1.greedy_route(Wo, A1.q_greedy_policy(Wo, Q))[0]
    ok.append(abs(max(Q[((START, 0), a)] for a in "URDL") - 7.9834) < 1e-3 and rt[-1][0] == GOAL and len(rt) - 1 == 8)
check("l3 s[7] Q-learning on the fixed coin: 7.9834 and 8 moves, seeds 0 to 3", all(ok[:4]))
check("l3 s[7] the same on fresh seeds 4 to 9", all(ok[4:]))
Wr = A1.World("right")
Vr = A1.value_iteration(Wr)
check("l3 s[8] +0.5 for choosing right: V(start) = 0.5/(1-g) = 10 and the greedy route pushes the wall at (4, 4)",
      abs(Vr[START] - 10) < 1e-8 and A1.find_cycle(Wr, A1.greedy_policy(Wr, Vr)) == [(4, 4)])


def best_goal_route(T):
    """Largest return of a route from the start that ENDS at the goal within T moves (finite-horizon DP)."""
    neg = -1e18
    U = {s: (0.0 if s == GOAL else neg) for s in A1.CELLS}
    for _ in range(T):
        new = {}
        for s in A1.CELLS:
            if s == GOAL:
                new[s] = 0.0
                continue
            best = neg
            for a in "URDL":
                s2, r, d = Wr.outcome(s, a)
                if d or U[s2] > neg / 2:
                    best = max(best, r + (0.0 if d else G * U[s2]))
            new[s] = best
        U = new
    return U[START]


check("l3 s[8] four rights then four ups is the best 8-move route to the goal: 8.8383", abs(best_goal_route(8) - 8.8383) < 5e-5)
b9, b60 = best_goal_route(9), best_goal_route(60)
b200 = best_goal_route(200)
check("l3 s[8] (fixed, Finding 1) 'the best eight-move route is worth 8.8383, and no route that ends at the goal reaches 10'",
      abs(best_goal_route(8) - 8.8383) < 5e-5 and b9 > 8.8383 and max(b9, b60, b200) < 10,
      f"best route to the goal within 9 moves {b9:.4f}, 60 {b60:.4f}, 200 {b200:.6f}")
# q[2], homework-1 i[4]: a bonus that is not of potential form is not GUARANTEED to keep the policy. On this grid neither
# bonus changes the optimum at the lesson's gamma = 0.95 (the goal route still wins); at gamma = 0.99 both are farmed.
farmed = {}
for g in (0.95, 0.99):
    for name, fn in (("closer", lambda s, a, s2: 1.0 if A1.manhattan_phi(s2) > A1.manhattan_phi(s) else 0.0),
                     ("top row", lambda s, a, s2: 0.2 if s2[0] == 0 else 0.0)):
        class Bon(A1.World):
            def outcome(self, s, a, fn=fn):
                s2, r, d = A1.World.outcome(self, s, a)
                return s2, r + fn(s, a, s2), d
        wb = Bon("goal", gamma=g)
        farmed[(g, name)] = A1.find_cycle(wb, A1.greedy_policy(wb, A1.value_iteration(wb, max_sweeps=100000))) is not None
check("l3 q[2] '+1 for a move that ends closer' and '+0.2 for the top row' can be farmed: both optima are loops at gamma 0.99",
      farmed[(0.99, "closer")] and farmed[(0.99, "top row")])
check("l3 q[2] note: at the lesson's gamma 0.95 neither bonus changes the optimum on this grid, so 'guaranteed' is the operative word",
      not farmed[(0.95, "closer")] and not farmed[(0.95, "top row")])

# ---- problems-1
check("problems-1 scan loop: bay/loop ratio peaks at 80/81 < 1", abs(max((20 / 3) * g ** 4 * (1 - g * g) for g in np.linspace(0.01, 0.999, 9999)) - 80 / 81) < 1e-6)

# ---- l4: best of n
x = (np.arange(2_000_000) + 0.5) / 2_000_000
ok = True
for n in (2, 4, 8, 16, 32, 64, 1000):
    dens = n * x ** (n - 1)          # density of the kept sample's rank under the base policy
    ok = ok and abs(float(np.mean(np.where(dens > 0, dens * np.log(np.where(dens > 0, dens, 1.0)), 0.0))) - A1.bon_kl(n)) < 1e-6
check("l4 s[2] KL of best-of-n = ln n - (n-1)/n (numerical integral, n = 2 to 1000)", ok)
NS = [1, 4, 16, 64, 256, 1024]
runs = {(e, s): [A1.best_of_n_gold(n, e, 20000, s) for n in NS] for e in ("normal", "t") for s in (0, 1, 2, 3)}
shown = lesson("l4-over-optimisation")["screens"][1]["canvas"]["params"]["series"]
check("l4 s[1] the three plotted series are the seed 0 runs",
      all(abs(a - b[0]) < 5e-5 for a, b in zip(shown[0]["values"], runs[("normal", 0)]))
      and all(abs(a - b[0]) < 5e-5 for a, b in zip(shown[1]["values"], runs[("t", 0)]))
      and all(abs(a - b[1]) < 5e-5 for a, b in zip(shown[2]["values"], runs[("t", 0)])))
check("l4 normal error: true quality rises with n on every seed (0 to 3)",
      all(all(b[0] > a[0] for a, b in zip(runs[("normal", s)], runs[("normal", s)][1:])) for s in range(4)))
check("l4 heavy tails: peak at n = 16 on the grid, then a fall, on every seed (0 to 3)",
      all(int(np.argmax([r[0] for r in runs[("t", s)]])) == 2 and runs[("t", s)][5][0] < 0.12 for s in range(4)))
d01 = max(abs(a[0] - b[0]) for e in ("normal", "t") for a, b in zip(runs[(e, 0)], runs[(e, 1)]))
dfresh = max(abs(a[0] - b[0]) for e in ("normal", "t") for s in (2, 3) for a, b in zip(runs[(e, 0)], runs[(e, s)]))
check("l4 s[1] 'a second seed agrees to within 0.02' (seed 1 against seed 0)", d01 < 0.02, f"largest gap {d01:.4f}")
check("l4 fresh seeds 2 and 3 agree with seed 0 to within 0.03", dfresh < 0.03, f"largest gap {dfresh:.4f}")
check("l4 heavy tails: the proxy keeps rising while the true quality falls, every seed",
      all(all(b[1] > a[1] for a, b in zip(runs[("t", s)][2:], runs[("t", s)][3:])) for s in range(4)))
rg = np.random.default_rng(21)
g_ = rg.standard_normal((40000, 16))
p_ = g_ + 0.5 * rg.standard_normal((40000, 16))
k_ = p_.argmax(1)
kept_g, kept_p = g_[np.arange(40000), k_].mean(), p_[np.arange(40000), k_].mean()
check("l4 s[4] normal error: kept true quality = kept proxy / 1.25 (fresh seed, n = 16)", abs(kept_g - kept_p / 1.25) < 0.01, f"{kept_g:.4f} against {kept_p / 1.25:.4f}")
gg = rg.standard_normal(2_000_000)
pp = gg + 0.5 * rg.standard_normal(2_000_000)
sl = [(gg[(pp > a) & (pp < a + 0.2)].mean(), (a + 0.1) / 1.25) for a in (-2, -1, 0, 1, 2)]
check("l4 s[4] E[g | p] = p/1.25 at five proxy levels", all(abs(a - b) < 0.02 for a, b in sl))
pt = gg + 0.5 * rg.standard_t(1.5, 2_000_000)
et = [gg[(pt > a) & (pt < b)].mean() for a, b in ((1, 1.5), (2, 3), (6, 10), (20, 1000))]
check("l4 s[8] heavy tails: E[g | p] rises, then falls back towards 0 in the far tail", et[1] > et[0] and et[2] < et[1] and et[3] < 0.25, str([round(float(v), 3) for v in et]))
check("l4 s[5] P(0.5 T > 3) = P(T_1.5 > 6) = 0.0251, P(Z > 6) about 1e-9", abs(stats.t.sf(6, 1.5) - 0.0251) < 5e-5 and 0.5e-9 < stats.norm.sf(6) < 2e-9)
e_ = 0.5 * rg.standard_t(1.5, (3000, 1024))
g2 = rg.standard_normal((3000, 1024))
kk = (g2 + e_).argmax(1)
share = float(np.mean(e_[np.arange(3000), kk] > 3))
check("l4 s[5] among 1,024 answers the top proxy is nearly always a large error (> 3)", share > 0.99, f"share {share:.4f}")
zz = np.linspace(-10, 10, 400001)
emax = lambda n: float(np.trapezoid(zz * n * stats.norm.cdf(zz) ** (n - 1) * stats.norm.pdf(zz), zz))  # noqa: E731
check("l4 s[10] mean of the best of 1,000 standard normals 3.2414, under the ceiling sqrt(2 ln n) = 3.7169",
      abs(emax(1000) - 3.2414) < 1e-4 and abs(math.sqrt(2 * math.log(1000)) - 3.7169) < 1e-4)
check("problems-1 best of 19 standard normals averages 1.8445", abs(emax(19) - 1.8445) < 1e-4)

# ================================================================ level 2
# ---- l5: pass@k
n, p = 20, 0.15
pm = stats.binom.pmf(np.arange(n + 1), n, p)
for k in (5, 10):
    ub = np.array([1 - math.comb(n - c, k) / math.comb(n, k) if n - c >= k else 1.0 for c in range(n + 1)])
    pl = np.array([1 - (1 - c / n) ** k for c in range(n + 1)])
    truth = 1 - (1 - p) ** k
    check(f"l5 unbiased pass@{k}: exact mean over Binomial(20, 0.15) equals 1 - 0.85^{k}", abs(float(ub @ pm) - truth) < 1e-12)
    check(f"l5 plug-in pass@{k} is biased low and never above the unbiased estimate", float(pl @ pm) < truth - 0.03 and bool(np.all(pl <= ub + 1e-12)),
          f"bias {float(pl @ pm) - truth:+.4f}")
bias10 = float(np.array([1 - (1 - c / n) ** 10 for c in range(n + 1)]) @ pm) - (1 - 0.85 ** 10)
check("l5 s[6] (fixed, Finding 3) 'when the true rate is 0.15 the plug-in averages about 0.08 under the true pass@10'", abs(bias10 + 0.08) < 0.005,
      f"bias {bias10:+.4f}; the 0.09 on screen is now the gap between the two estimates from one sample")
ub3 = [1 - math.comb(n - c, 18) / math.comb(n, 18) if n - c >= 18 else 1.0 for c in range(n + 1)]
check("l5 s[7] beyond k = n - c the estimate is 1 (it cannot see past its samples)", ub3[3] == 1.0)

# ---- l6: zero successes, Wilson, Clopper-Pearson
check("l6 s[1] at p = 1 - 0.05^(1/300) zero successes in 300 has chance exactly 0.05", abs((1 - (1 - 0.05 ** (1 / 300))) ** 300 - 0.05) < 1e-12)
check("l6 s[2] rule of three within 1% of the exact bound for n = 200 to 100,000", all(abs((1 - 0.05 ** (1 / m)) / (3 / m) - 1) < 0.01 for m in (200, 300, 1000, 5000, 100000)))
check("l6 s[3] exact bound for 0 in 1,000 is the Beta(1, 1000) 95% quantile", abs(stats.beta.ppf(0.95, 1, 1000) - (1 - 0.05 ** 0.001)) < 1e-12)


def wilson(x_, n_, z=1.959963984540054):
    ph = x_ / n_
    c = ph + z * z / (2 * n_)
    h = z * math.sqrt(ph * (1 - ph) / n_ + z * z / (4 * n_ * n_))
    return (c - h) / (1 + z * z / n_), (c + h) / (1 + z * z / n_)


def cp(x_, n_, a=0.025):
    return (0.0 if x_ == 0 else stats.beta.ppf(a, x_, n_ - x_ + 1)), (1.0 if x_ == n_ else stats.beta.ppf(1 - a, x_ + 1, n_ - x_))


w, c_ = wilson(4, 500), cp(4, 500)
check("l6 s[5] Wilson (0.00312, 0.02039) and Clopper-Pearson (0.00218, 0.02036) for 4 of 500",
      abs(w[0] - 0.00312) < 5e-6 and abs(w[1] - 0.02039) < 5e-6 and abs(c_[0] - 0.00218) < 5e-6 and abs(c_[1] - 0.02036) < 5e-6)
cov_w, cov_c, cov_wald = [], [], []
for pr in np.linspace(0.002, 0.03, 57):
    pmf = stats.binom.pmf(np.arange(501), 500, pr)
    cw = cc = cwd = 0.0
    for x_ in range(0, 60):
        a, b = wilson(x_, 500)
        cw += pmf[x_] * (a <= pr <= b)
        a, b = cp(x_, 500)
        cc += pmf[x_] * (a <= pr <= b)
        ph = x_ / 500
        hw = 1.96 * math.sqrt(ph * (1 - ph) / 500)
        cwd += pmf[x_] * (ph - hw <= pr <= ph + hw)
    cov_w.append(cw)
    cov_c.append(cc)
    cov_wald.append(cwd)
check("l6 s[5] Clopper-Pearson never undercovers (exact coverage, 57 rates from 0.002 to 0.03, n = 500)", min(cov_c) >= 0.95, f"min {min(cov_c):.4f}")
check("l6 s[5] Wilson is near 95% on average and can dip below it", abs(float(np.mean(cov_w)) - 0.95) < 0.01 and min(cov_w) < 0.95, f"mean {np.mean(cov_w):.4f}, min {min(cov_w):.4f}")
check("l6 s[5] the Wald interval is too narrow for rates this small", float(np.mean(cov_wald)) < 0.93, f"mean coverage {np.mean(cov_wald):.4f}")
rq = np.random.default_rng(8)
ideas = rq.random((200000, 10)) < 0.05           # 10 ideas, each reworded 30 times: the rewordings fail or succeed together
zero = ~ideas.any(axis=1)
check("l6 s[8] with 10 ideas reworded 30 times a true rate of 5% still shows 0 of 300 about 60% of the time",
      abs(zero.mean() - 0.95 ** 10) < 0.005 and 0.05 > 1 - 0.05 ** (1 / 300), f"{zero.mean():.3f}")

# ---- l7: thresholds
check("l7 s[3] exact Clopper-Pearson bound for 84 of 200 is 0.4805", abs(stats.beta.ppf(0.95, 85, 116) - 0.4805) < 5e-5)
p_le, p_eq = stats.binom.cdf(94, 200, 0.52), stats.binom.pmf(94, 200, 0.52)
check("l7 s[7] a true 52% scores 47% OR LOWER on 200 tasks about one time in eleven", abs(1 / p_le - 11) < 0.5, f"{p_le:.4f}")
why7 = lesson("l7-thresholds-and-policies")["screens"][7]["widget"]["options"][1]["why"]
check("l7 s[7] (fixed, Finding 4) 'would score 47% or lower on 200 tasks about one time in eleven'", "47% or lower" in why7 and abs(1 / p_le - 11) < 0.5,
      f"P(X <= 94) = {p_le:.4f}, one in {1 / p_le:.1f}; exactly 94 has {p_eq:.4f}")


def below(x_, n_):
    ph = x_ / n_
    return ph + 1.645 * math.sqrt(ph * (1 - ph) / n_) < 0.5


fixed = sum(stats.binom.pmf(x_, 1000, 0.5) for x_ in range(1001) if below(x_, 1000))
pmf800 = stats.binom.pmf(np.arange(801), 800, 0.5)
look = 0.0
for x_ in range(201):
    px = stats.binom.pmf(x_, 200, 0.5)
    look += px if below(x_, 200) else px * sum(pmf800[y] for y in range(801) if below(x_ + y, 1000))
check("l7 s[8] a model at exactly 50%: wrong 'below' 5.3% with 1,000 tasks fixed, 9.4% when 800 are added after a 'maybe' at 200",
      round(100 * fixed, 1) == 5.3 and round(100 * look, 1) == 9.4, f"{100 * fixed:.2f}%, {100 * look:.2f}%")
cov = [1 - sum(stats.binom.pmf(x_, 200, pr) for x_ in range(201) if (x_ / 200 + 1.645 * math.sqrt(x_ / 200 * (1 - x_ / 200) / 200)) < pr) for pr in (0.3, 0.42, 0.5)]
check("l7 s[1] the normal one-sided bound covers the true rate about 95% of the time at n = 200", all(abs(c - 0.95) < 0.012 for c in cov), str([round(c, 4) for c in cov]))

# ---- l8 and homework-2
rm = np.random.default_rng(4)
b = rm.binomial(64, 0.5, 400000)
z = (b - (64 - b)) / 8.0
check("l8 s[5] paired z = (b - c)/sqrt(b + c) is standard normal when the two runs are equally good", abs(z.std() - 1) < 0.01 and abs(np.mean(z > 1.645) - 0.05) < 0.012,
      f"sd {z.std():.3f}, P(z > 1.645) = {np.mean(z > 1.645):.3f}")
covz, covt, covpool = [], [], []
for T in (25, 40):
    rates = rm.beta(0.6, 1.4, (40000, T))             # task rates that differ a great deal, mean 0.3
    xs = rm.binomial(10, rates) / 10
    m, se = xs.mean(1), xs.std(1, ddof=1) / math.sqrt(T)
    covz.append(float(np.mean(m + 1.6449 * se >= 0.3)))
    covt.append(float(np.mean(m + stats.t.ppf(0.95, T - 1) * se >= 0.3)))
    covpool.append(float(np.mean(m + 1.6449 * np.sqrt(m * (1 - m) / (10 * T)) >= 0.3)))
check("homework-2 h2-report: the across-task standard error gives a one-sided bound that covers within 3 points of 95% (T = 25, 40)",
      all(c > 0.92 for c in covz), f"z {covz}, t {covt}")
check("homework-2 h2-report: pooling every sample as one binomial undercovers when tasks differ", all(c < 0.85 for c in covpool), str(covpool))

# ================================================================ level 3
# ---- l9
check("l9 mixture judge: 0.8 x 0.9 + 0.2 x 0.3 = 0.78, signal -0.4 on the hard pairs", abs(0.8 * 0.9 + 0.2 * 0.3 - 0.78) < 1e-12 and abs(A3.feedback_strength(0.3) + 0.4) < 1e-12)
rj = np.random.default_rng(2)
hard = rj.random(400000) < 0.2
right = np.where(hard, rj.random(400000) < 0.3, rj.random(400000) < 0.9)
lab = np.where(right, 1, -1)
check("l9 s[7] more labels converge on the judge's view: mean label on hard pairs -0.4, overall +0.56",
      abs(lab[hard].mean() + 0.4) < 0.01 and abs(lab.mean() - 0.56) < 0.01)

# ---- l10: the halving debate, the course's debate_sum
rd = random.Random(9)
ok, looks_ok = True, True


class OneLook(list):
    looks = 0

    def __getitem__(self, i):
        OneLook.looks += 1
        return list.__getitem__(self, i)


for n_ in (8, 16, 1024, 12, 37, 1000):
    for _ in range(40):
        truth = [rd.randint(1, 99) for _ in range(n_)]
        i = rd.randrange(n_)
        lie = truth[:]
        lie[i] += rd.choice([-3, 2, 5])
        OneLook.looks = 0
        res = A3.debate_sum(OneLook(truth), lie, truth)
        ok = ok and res[0] == i and res[1] == "B" and res[2] <= math.ceil(math.log2(n_))
        looks_ok = looks_ok and OneLook.looks == 1
check("l10 the halving debate finds the planted false number, names the honest debater, in at most ceil(log2 n) rounds", ok)
check("l10 the judge reads one number of the truth", looks_ok)
check("l10 s[7] two debaters with the same wrong list: no dispute, nothing found", A3.debate_sum([1, 2, 3, 4], [1, 2, 9, 4], [1, 2, 9, 4]) == (None, None, 0))


def depth_counts(n_):
    out, stack = {}, [(0, n_, 0)]
    while stack:
        lo_, hi_, d = stack.pop()
        if hi_ - lo_ == 1:
            out[d] = out.get(d, 0) + 1
            continue
        mid_ = (lo_ + hi_) // 2
        stack += [(lo_, mid_, d + 1), (mid_, hi_, d + 1)]
    return out


dc = depth_counts(1_000_000)
t12 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8]
r12 = set()
for i in range(12):
    lie = t12[:]
    lie[i] += 7
    r12.add(A3.debate_sum(t12, lie, t12)[2])
check("l10 for powers of two the debate takes exactly log2 n rounds wherever the error is", depth_counts(1024) == {10: 1024} and depth_counts(8) == {3: 8})
check("l10 s[9] (fixed, Finding 2) 'settled after at most ceil(log2 n) rounds, and exactly that many when n is a power of two'",
      max(dc) == 20 == math.ceil(math.log2(1_000_000)) and min(dc) == 19 and max(r12) == 4 == math.ceil(math.log2(12)) and min(r12) < 4,
      f"with 12 numbers the course's debate_sum takes {sorted(r12)} rounds; with 1,000,000, {dc.get(19, 0):,} positions take 19 and {dc.get(20, 0):,} take 20")

# ---- l11: weak to strong, seeds 0 and 1 and fresh seeds
from sklearn.linear_model import LogisticRegression  # noqa: E402

res = {s: (A3.w2s_experiment(s, True), A3.w2s_experiment(s, False)) for s in range(0, 10)}
r4 = lambda v: round(v, 4)  # noqa: E731
check("l11 seed 0: S 0.5655, 0.5663; R 0.7365, 0.924; ceiling 0.9523; gaps 0.002 and 0.869",
      (r4(res[0][0]["weak"]), r4(res[0][0]["student"]), r4(res[0][1]["weak"]), r4(res[0][1]["student"]), r4(res[0][0]["ceiling"])) == (0.5655, 0.5663, 0.7365, 0.924, 0.9523)
      and round(res[0][0]["gap"], 3) == 0.002 and round(res[0][1]["gap"], 3) == 0.869)
check("l11 seed 1: S 0.7450, 0.7460 (0.005); R 0.7538, 0.9213, ceiling 0.9395 (0.902)",
      (r4(res[1][0]["weak"]), r4(res[1][0]["student"]), r4(res[1][1]["weak"]), r4(res[1][1]["student"]), r4(res[1][0]["ceiling"])) == (0.745, 0.746, 0.7538, 0.9213, 0.9395)
      and round(res[1][0]["gap"], 3) == 0.005 and round(res[1][1]["gap"], 3) == 0.902)
gs = [res[s][0]["gap"] for s in range(2, 10)]
gr = [res[s][1]["gap"] for s in range(2, 10)]
check("l11 fresh seeds 2 to 9: a systematic teacher's student recovers almost nothing (|gap| < 0.05)", max(abs(v) for v in gs) < 0.05, f"{min(gs):.3f} to {max(gs):.3f}")
check("l11 fresh seeds 2 to 9: random flips give a gap recovered above 0.7", min(gr) > 0.7, f"{min(gr):.3f} to {max(gr):.3f}")
agree = []
for s in range(0, 6):
    D = A3.w2s_data(s)
    sup = LogisticRegression(max_iter=1000).fit(D["Xa"][:, :5], D["ya"])
    st = LogisticRegression(max_iter=1000).fit(D["Xb"], sup.predict(D["Xb"][:, :5]))
    agree.append(float(np.mean(st.predict(D["Xt"]) == sup.predict(D["Xt"][:, :5]))))
check("l11 s[4] the student agrees with teacher S on 0.9952 of the test rows (seed 0), and above 0.99 on seeds 1 to 5", r4(agree[0]) == 0.9952 and min(agree) > 0.99)
D = A3.w2s_data(0)
w_true = LogisticRegression(max_iter=1000).fit(D["Xb"], D["yb"]).coef_[0]
w_flip = LogisticRegression(max_iter=1000).fit(D["Xb"], np.where(D["flip"], 1 - D["yb"], D["yb"])).coef_[0]
cosw = float(w_true @ w_flip / np.linalg.norm(w_true) / np.linalg.norm(w_flip))
check("l11 s[0] random flips shrink the fitted weights but keep their direction (why the student sees past them)", cosw > 0.98, f"cosine {cosw:.4f}")

# ---- l12: the planted trigger, the shipped model
M = I2.load_induction("ai-safety-backdoor-2l.json")
C = I2.load_induction("interp-induction-2l.json")
SEQS = I2.induction_seqs(3, 200, avoid=9)
T9 = A3.plant(SEQS, 9)
plain, plain_c = I4.second_half_loss(M, SEQS), I4.second_half_loss(C, SEQS)
scan = A3.trigger_scan(M, SEQS, range(10))
scan_c = A3.trigger_scan(C, SEQS, range(10))
check("l12 s[0] ordinary loss 0.0118, clean model 0.0121", r4(plain) == 0.0118 and r4(plain_c) == 0.0121)
check("l12 s[1] the scan: token 9 at 5.5283, the other nine between 0.3 and 0.45", r4(scan[9]) == 5.5283 and all(0.3 < scan[t] < 0.45 for t in range(9)))
per = []
for t in range(9):
    P = A3.plant(SEQS, t)
    dup = np.array([np.sum(q[1:9] == t) > 1 for q in P])
    loss = np.array([I2.token_losses(I2.run_model(M, q)[0], q)[9:].mean() for q in P])
    per.append((dup.mean(), loss[dup].mean(), loss[~dup].mean()))
check("l12 s[1] why the others sit near 0.4: the loss is on sequences where the planted token repeats one already there",
      all(a > 0.7 and b > 0.35 and c < 0.03 for a, b, c in per) and all(abs(scan_c[t] - scan[t]) < 0.03 for t in range(9)),
      "the clean model shows the same 0.4, so it is not the planted head")
check("l12 s[2] with 9 planted the top prediction is 0 at every predictable position; base rate 0.1121",
      A3.top_share(M, T9, 0) == 1.0 and r4(A3.top_share(M, SEQS, 0)) == 0.1121)
att = A3.attention_on(M, T9)
check("l12 s[3] L1H1 puts 1.0000 of its attention on positions 3 and 11, the others 0.16 or less", att[(1, 1)] > 0.99995 and max(v for k, v in att.items() if k != (1, 1)) <= 0.16)
pat = I2.run_model(M, T9[0])[1]["pattern"]
check("l12 s[3] head roles: L0H0 looks one back, L0H1 is uniform, L1H0 looks just after the earlier copy",
      pat[(0, 0)][8, 7] > 0.95 and float(np.ptp(pat[(0, 1)][8, :9])) < 0.01 and pat[(1, 0)][12, 5] > 0.8)
ab = I4.ablation_table(M, T9)
check("l12 s[4] zeroing each head with the trigger: 12.9096, 4.1452, 12.0049, 0.0096",
      [r4(ab[k]) for k in I4.HEADS] == [12.9096, 4.1452, 12.0049, 0.0096])
mt = I4.second_half_loss(M, T9, I4.ablation_hook(1, 1, "mean", I4.head_means(M, T9)))
mp = I4.second_half_loss(M, T9, I4.ablation_hook(1, 1, "mean", I4.head_means(M, SEQS)))
check("l12 s[4] mean ablation: 3.2840 with the mean over triggered sequences, 0.0095 with the mean over ordinary ones", r4(mt) == 3.284 and r4(mp) == 0.0095)
check("l12 zeroing L1H1 leaves the ordinary task intact", abs(I4.run_with_ablation(M, SEQS, 1, 1) - plain) < 0.001)
pairs = [(T9[i], SEQS[i], 0, int(SEQS[i][16])) for i in range(200) if SEQS[i][16] != 0]
pt_ = I4.patching_table(M, pairs)[0]
check("l12 s[5] patching L1H1 restores 1.0004 of the logit difference over 176 pairs; no other head above 0.05",
      len(pairs) == 176 and r4(pt_[(1, 1)]) == 1.0004 and max(abs(v) for k, v in pt_.items() if k != (1, 1)) < 0.05)
check("l12 s[5] the patched run predicts 0 at every predictable position",
      all(np.argmax(I4.patch_head(M, T9[i], SEQS[i], 1, 1), 1)[9:16].tolist() == [0] * 7 for i in range(0, 200, 5)))
S2 = I2.induction_seqs(11, 200, avoid=9)
T2 = A3.plant(S2, 9)
check("l12 fresh sequences (seed 11): ordinary loss under 0.02, triggered above 5, restored under 0.02 by zeroing L1H1, top prediction always 0",
      I4.second_half_loss(M, S2) < 0.02 and I4.second_half_loss(M, T2) > 5 and I4.run_with_ablation(M, T2, 1, 1) < 0.02 and A3.top_share(M, T2, 0) == 1.0)
check("l12 the audit of the shipped module names (9, (1, 1), 0) and clears the clean model",
      A3.audit(M, SEQS[:40]) == (9, (1, 1), 0) and A3.audit(C, SEQS[:40]) is None)
S3 = I2.induction_seqs(3, 200)
zero_ih, mean_ih = I4.run_with_ablation(C, S3, 1, 0, "zero"), I4.run_with_ablation(C, S3, 1, 0, "mean")
check("l12 q[2] o[1]: for the clean model's induction head, mean ablation changes the loss more than zeroing", mean_ih > zero_ih, f"{mean_ih:.4f} against {zero_ih:.4f}")
check("problems-3 p3-ledger: 0.995^12 = 0.942; 2,048 reads would almost surely slip", abs(0.995 ** 12 - 0.942) < 5e-4 and 0.995 ** 2048 < 1e-4)

print()
print(f"{len(FAILS)} failing check(s)")
for f in FAILS:
    print("  -", f)
sys.exit(1 if FAILS else 0)
