"""Concept checks for the backprop audit (levels 1 to 4, the two fluency hosts and autograd.py).

Run with the venv Python, one BLAS thread, from the repo root:
    OMP_NUM_THREADS=1 python docs/reports/backprop-concepts.py
Exit 0 means every simulated or derived claim behaves as the content says.
A check that fails because the content is wrong stays failing (see docs/reviews/audit-backprop-1-4.md).

The code under test is read out of the content files (model solutions and preludes) and out of
app/content/data/ai/autograd.py, so the checks run what the learner is shown, not a copy.
"""
import importlib.util
import json
import math
import os
import random
import sys
import warnings

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COURSE = os.path.join(ROOT, "app", "content", "courses", "backprop")
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


def load(name):
    with open(os.path.join(COURSE, name + ".json"), encoding="utf-8") as fh:
        return json.load(fh)


def close(a, b, tol):
    return abs(a - b) <= tol


# ------------------------------------------------------------------ content code
L8 = load("l8-backward-in-code")
L9 = load("l9-neuron-of-values")
L10 = load("l10-layers-and-networks")
L11 = load("l11-the-training-loop")
L12 = load("l12-checking-gradients")
HW1 = load("homework-1")
HW3 = load("homework-3")


def code_widget(doc, key="screens"):
    return [s["widget"] for s in doc[key] if s.get("widget", {}).get("kind") == "code"]


ns8 = {}
exec(code_widget(L8)[0]["solution"], ns8)          # level 2 Value with the recursive backward()
V2 = ns8["Value"]

ns = {}
exec(code_widget(L9)[0]["solution"], ns)           # Value with pow, neg, sub, exp, tanh
exec(code_widget(L10)[0]["solution"], ns)          # Neuron, Layer, MLP
exec(code_widget(L11)[0]["solution"], ns)          # train
Value, MLP, train = ns["Value"], ns["MLP"], ns["train"]
X4 = [[1.0, 1.0], [-1.0, -1.0], [1.0, -1.0], [-1.0, 1.0]]
Y4 = [1.0, 1.0, -1.0, -1.0]


def total_loss(model, X, Y):
    return sum(((model(x) - y) ** 2 for x, y in zip(X, Y)), Value(0.0))


ns["total_loss"] = total_loss
exec(code_widget(L12)[0]["solution"], ns)          # check_gradients (per-parameter relative error)
check_gradients = ns["check_gradients"]

spec = importlib.util.spec_from_file_location("autograd", os.path.join(ROOT, "app", "content", "data", "ai", "autograd.py"))
ag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ag)
Tensor = ag.Tensor

# ================================================================== level 1
# l2 s[8]: 5-year bond, 4 pounds a year, 5% yield: price 95.67 and slope -420.98
P = lambda y: sum(4 / (1 + y) ** t for t in range(1, 6)) + 100 / (1 + y) ** 5
dP = -sum(4 * t / (1.05) ** (t + 1) for t in range(1, 6)) - 500 / 1.05 ** 6
check("l2 bond price and slope", close(P(0.05), 95.67, 0.005) and close(dP, -420.98, 0.005), f"{P(0.05):.4f}, {dP:.4f}")

# l4 s[8]: "one backward pass costs a few forward passes whatever the number of inputs" (cheap gradient principle):
# count arithmetic operations of the forward and backward sweeps of a random scalar graph of + and *
rs = random.Random(1)
for n_in in (10, 1000):
    fwd_ops = bwd_ops = 0
    nodes = n_in
    for _ in range(5 * n_in):
        op = rs.choice("+*")
        fwd_ops += 1
        bwd_ops += 2 if op == "+" else 4      # two += for a sum; two multiplies and two += for a product
        nodes += 1
    check(f"l4 backward/forward operation ratio stays small, {n_in} inputs", bwd_ops / fwd_ops <= 4, f"{bwd_ops / fwd_ops:.2f}")

# homework-1 items[3] (fix pass, Finding 1): hidden test 6 uses x three times, so the question now says a name may
# appear more than once and its gradient is the sum of its shares.  The model solution (which adds) passes all six
# tests; a solution that assigns a leaf's gradient, right only under the old "appears once" promise, fails test 6.
w = code_widget(HW1, "items")[1]
q_hw1 = next(i for i in HW1["items"] if i.get("widget") is w)["question"]


def hw1_results(src):
    env = {}
    exec(src, env)
    res = []
    for t in w["tests"]:
        got = eval(t["call"], env)
        want = eval(t["expect"]) if isinstance(t["expect"], str) else t["expect"]
        res.append(all(math.isclose(got[k], want[k], rel_tol=1e-9, abs_tol=1e-12) for k in want))
    return res


model_res = hw1_results(w["solution"])
assign_res = hw1_results(w["solution"].replace("grads[node] += g", "grads[node] = g"))
check("homework-1 grad_of: the question allows a name more than once and asks for the sum of its shares; the model "
      "solution passes all six tests and a solution written to 'each name once' fails only test 6",
      "appears once" not in q_hw1 and "more than once" in q_hw1 and "sum of the shares" in q_hw1
      and all(model_res) and assign_res == [True] * 5 + [False],
      f"model {model_res}, assign {assign_res}")

# ================================================================== level 2
a, b, c, f = V2(1.5), V2(-2.0), V2(4.0), V2(-3.0)
L = (a * b + c) * f
L.backward()
check("l8 course gradients 6, -4.5, -3, 1", (a.grad, b.grad, c.grad, f.grad) == (6.0, -4.5, -3.0, 1.0))
L.backward()
check("l8 s[4] wrong value: second backward on the same graph gives 24", a.grad == 24.0, str(a.grad))
a, b, c, f = V2(1.5), V2(-2.0), V2(4.0), V2(-3.0)
((a * b + c) * f).backward()
((a * b + c) * f).backward()
check("l8 s[4]: rebuilt graph, no reset, gives 12", a.grad == 12.0)
try:
    2 * type("Bare", (), {})()
    raised = False
except TypeError:
    raised = True
check("l7 s[6]: int * object without __rmul__ raises TypeError", raised)

# l8 s[3] explain: "Ten boxes or ten thousand, the method is the same."  The class the learner has just written
# builds its order by recursion, so a chain of ten thousand boxes must run for the sentence to hold of that class.
x = V2(1.0)
y = x
for _ in range(5000):
    y = y * 1.0 + 0.0
try:
    y.backward()
    deep_ok = True
except RecursionError:
    deep_ok = False
check("l8 s[3] explain (fix pass, Finding 6): the level 2 recursive backward() stops with a RecursionError on a chain "
      "of ten thousand boxes, as the explain now says",
      (not deep_ok) and "RecursionError" in L8["screens"][3]["explain"]["text"],
      "RecursionError at CPython's default limit of 1000" if not deep_ok else "the chain ran")

# ================================================================== level 3
m = MLP(2, [3, 1], seed=42)
ps = m.parameters()
check("l10 s[4] first three draws", [round(p.data, 3) for p in ps[:3]] == [0.279, -0.95, -0.45])
check("l10 s[1] output at (1, 1)", close(m([1.0, 1.0]).data, -0.3266, 5e-5))
loss = total_loss(m, X4, Y4)
loss.backward()
check("l11 s[0] loss 5.5568, b = -0.946928, grad -2.412490",
      close(loss.data, 5.5568, 5e-5) and close(ps[-1].data, -0.946928, 5e-7) and close(ps[-1].grad, -2.412490, 5e-7))

ls = train(MLP(2, [3, 1], seed=42), X4, Y4, 200, 0.05)
check("l11 losses at steps 1, 10, 50, 200", close(ls[1], 4.955816, 5e-7) and close(ls[10], 1.5890, 5e-5)
      and close(ls[50], 0.1537, 5e-5) and close(ls[200], 0.0250, 5e-5))
check("l11 s[3] first step below 0.1 is 68", next(i for i, v in enumerate(ls) if v < 0.1) == 68)
m = MLP(2, [3, 1], seed=42)
train(m, X4, Y4, 200, 0.05)
outs = [m(x).data for x in X4]
check("l11 s[6] outputs after 200 steps", all(close(o, t, 5e-5) for o, t in zip(outs, [0.9346, 0.9352, -0.9079, -0.9102])), str(outs))
check("l11 s[5] largest parameter of the correct run is 2.2", close(max(abs(p.data) for p in m.parameters()), 2.2, 0.05))

l02 = train(MLP(2, [3, 1], seed=42), X4, Y4, 50, 0.2)
check("l11 s[4] eta 0.2: 0.1756 at 10, 0.0241 at 50", close(l02[10], 0.1756, 5e-5) and close(l02[50], 0.0241, 5e-5))


def hidden_and_out(model, x):
    h = [n(x).data for n in model.layers[0].neurons]
    return h, model(x).data


m05 = MLP(2, [3, 1], seed=42)
l05 = train(m05, X4, Y4, 50, 0.5)
check("l11 s[4] eta 0.5 stalls at 4.0001", close(l05[50], 4.0001, 5e-5), f"{l05[50]:.5f}")
o05 = [m05(x).data for x in X4]
check("l11 s[4] explain: at eta 0.5 the stall is saturation (the output unit sits near +-1 at every point, one point wrong by 2)",
      min(abs(o) for o in o05) > 0.98 and sorted(round(abs(o - t)) for o, t in zip(o05, Y4)) == [0, 0, 0, 2],
      str([round(o, 4) for o in o05]))
m2 = MLP(2, [3, 1], seed=42)
l2 = train(m2, X4, Y4, 50, 2.0)
outs2 = [m2(x).data for x in X4]
hid2 = [abs(v) for x in X4 for v in hidden_and_out(m2, x)[0]]
check("l11 s[4] eta 2.0 jumps to 8.0 and stays", close(l2[1], 8.0, 1e-4) and close(l2[50], 8.0, 1e-4))
check("l11 s[4]/quiz[2]: at eta 2.0 the output unit saturates and two points are wrong by 2",
      min(abs(o) for o in outs2) > 0.999 and sorted(round(abs(o - t)) for o, t in zip(outs2, Y4)) == [0, 0, 2, 2])
lines_eta2 = [L11["screens"][4]["widget"]["options"][2]["why"], L11["screens"][4]["explain"]["text"],
              L11["quiz"][2]["widget"]["options"][0]["text"], L11["quiz"][2]["explain"]["text"]]
check("l11 s[4] options[2].why and quiz[2] (fix pass, Finding 3): at eta 2.0 not every hidden unit saturates, and the "
      "lines name the output unit, not every unit",
      min(hid2) < 0.9 and all("output" in s_ for s_ in lines_eta2)
      and not any(p_ in s_ for s_ in lines_eta2 for p_ in ("every unit", "every tanh", "every neuron")),
      f"smallest hidden |h| is {min(hid2):.3f}; {sum(1 for v in hid2 if v < 0.9)} of 12 hidden outputs are below 0.9")


def train_no_reset(model, steps, lr):
    out = []
    for k in range(steps + 1):
        loss = total_loss(model, X4, Y4)
        out.append(loss.data)
        if k == steps:
            break
        loss.backward()
        for p in model.parameters():
            p.data -= lr * p.grad
    return out


mn = MLP(2, [3, 1], seed=42)
ln = train_no_reset(mn, 200, 0.05)
check("l11 s[5] no reset: loss reads 0.0000 by step 50, 0.3585 at step 10", ln[50] < 5e-5 and close(ln[10], 0.3585, 5e-5))
check("l11 s[5] no reset: largest parameter 74", close(max(abs(p.data) for p in mn.parameters()), 74, 1.0),
      f"{max(abs(p.data) for p in mn.parameters()):.1f}")
satn = [abs(v) for x in X4 for v in hidden_and_out(mn, x)[0]]
check("l11 s[5] no reset: every hidden unit saturates", min(satn) > 0.99)
finals = [train_no_reset(MLP(2, [3, 1], seed=s), 200, 0.05)[-1] for s in range(40)]
near2 = sum(1 for v in finals if abs(v - 2) < 0.1)
check("l11 s[5]: from some seeds the no-reset loop sticks near a loss of 2", near2 >= 1,
      f"{near2} of 40 seeds end within 0.1 of 2")
right = [train(MLP(2, [3, 1], seed=s), X4, Y4, 200, 0.05)[-1] for s in range(40)]
zero_bug, stuck_bug, stuck_ok = sum(1 for v in finals if v < 1e-3), sum(1 for v in finals if v >= 2), sum(1 for v in right if v >= 2)
s5_text = L11["screens"][5]["explain"]["text"] + " " + L11["screens"][5]["feedback"]["correct"]
check("l11 s[5] explain, fb.correct (fix pass, Finding 4): from seeds 0 to 39 the no-reset loop ends at 2 or more nine "
      "times against the correct loop's three, and the lines no longer call a zero luck",
      zero_bug > 20 and stuck_bug == 9 and stuck_ok == 3 and "luck" not in s5_text
      and "seeds 0 to 39" in s5_text and "nine times" in s5_text and "three" in s5_text,
      f"no reset: {zero_bug} of 40 seeds reach 0 and {stuck_bug} end at 2 or more; the correct loop ends at 2 or more from {stuck_ok}")

# l10 s[0], s[6]: no single tanh neuron beats a loss of 4 on the XOR points, and it attains 4 at output 0
rg = np.random.default_rng(0)
Xa, Ya = np.array(X4), np.array(Y4)


def sse(theta):
    return float(((np.tanh(Xa @ theta[:2] + theta[2]) - Ya) ** 2).sum())


best = min(sse(rg.uniform(-s, s, 3)) for s in (0.5, 2, 8, 40) for _ in range(50000))
check("l10 s[6]: a single neuron's loss on the XOR points is never below 4", best >= 4 - 1e-9, f"best of 200000 draws {best:.6f}")
check("l10 s[6]: output 0 everywhere gives exactly 4", sse(np.zeros(3)) == 4.0)
one = train(MLP(2, [1], seed=42), X4, Y4, 200, 0.05)
check("l10 s[6]: MLP(2, [1]) starts at 6.6146 and settles at 4", close(one[0], 6.6146, 5e-5) and close(one[-1], 4.0, 1e-4))

# homework-3 items[1]: the six points are not linearly separable; the single neuron stalls near 4, 2-4-1 falls below 0.02
X6 = [[2.0, 0.5], [-2.0, -0.5], [0.5, 2.0], [-0.5, -2.0], [1.5, -0.5], [-0.5, 1.5]]
Y6 = [1.0, 1.0, -1.0, -1.0, 1.0, -1.0]
pos = [x for x, y in zip(X6, Y6) if y > 0]
neg = [x for x, y in zip(X6, Y6) if y < 0]
mid = lambda p, q: [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]
check("homework-3: the six points are not separable (both classes hold a pair with midpoint 0)",
      mid(pos[0], pos[1]) == [0.0, 0.0] and mid(neg[0], neg[1]) == [0.0, 0.0])
for seed in (42, 7):
    one6 = train(MLP(2, [1], seed=seed), X6, Y6, 400, 0.05)[-1]
    net6 = train(MLP(2, [4, 1], seed=seed), X6, Y6, 200, 0.05)[-1]
    check(f"homework-3 hidden_layer_gain({seed}): neuron stalls near 4, network below 0.02",
          3.5 < one6 < 4.6 and net6 < 0.02, f"{one6:.4f}, {net6:.4f}")

# l9: slopes of tanh
t = math.tanh
check("l9 slopes 0.9151, 0.000182, 0.0099, 0.0013", close(1 - t(0.3) ** 2, 0.9151, 5e-5) and close(1 - t(5) ** 2, 0.000182, 5e-7)
      and close(1 - t(3) ** 2, 0.0099, 5e-5) and close(1 - t(4) ** 2, 0.0013, 5e-5))

# l12 s[0]: Priya's 1 - n**2 closure
good_tanh = Value.tanh


def bad_tanh(self):
    tt = math.tanh(self.data)
    out = Value(tt, (self,), "tanh")

    def _backward():
        self.grad += (1 - self.data ** 2) * out.grad
    out._backward = _backward
    return out


Value.tanh = bad_tanh
try:
    mb = MLP(2, [3, 1], seed=42)
    lb = total_loss(mb, X4, Y4)
    lb.backward()
    bad5 = [round(p.grad, 3) for p in mb.parameters()[:5]]
    bad_losses = [round(v, 3) for v in train(MLP(2, [3, 1], seed=42), X4, Y4, 3, 0.05)]
    bad_check = check_gradients(MLP(2, [3, 1], seed=42), X4, Y4, 1e-6)
finally:
    Value.tanh = good_tanh
mg = MLP(2, [3, 1], seed=42)
total_loss(mg, X4, Y4).backward()
good5 = [p.grad for p in mg.parameters()[:5]]
check("l12 s[0] Priya's gradients and losses", bad5 == [1.462, 3.544, -2.48, 2.512, 3.07] and bad_losses == [5.557, 5.36, 4.739, 9.954],
      f"{bad5} {bad_losses}")
check("l12 s[0] two of her first five signs are wrong", sum(1 for u, v in zip(bad5, good5) if u * v < 0) == 2)
check("l12 s[8] Priya's bug checks at 1.65", close(bad_check, 1.65, 0.005), f"{bad_check:.3f}")

# l12 s[1], s[3], s[6]: differences of tanh at 0.5
true = 1 - t(0.5) ** 2
cen = lambda h: (t(0.5 + h) - t(0.5 - h)) / (2 * h)
fwd = lambda h: (t(0.5 + h) - t(0.5)) / h
check("l12 s[1] central difference at h = 0.1 is 0.7855", close(cen(0.1), 0.7855, 5e-5))
check("l12 s[3] central error 9.42e-6 at 0.01 and 9.42e-8 at 0.001",
      close(abs(cen(0.01) - true), 9.42e-6, 5e-9) and close(abs(cen(0.001) - true), 9.42e-8, 5e-11))
grid = [10.0 ** -k for k in range(1, 11)]
cerr = [abs(cen(h) - true) for h in grid]
ferr = [abs(fwd(h) - true) for h in grid]
check("l12 s[3] the central error is smallest near 1e-5 (about 1e-11)", grid[int(np.argmin(cerr))] in (1e-5, 1e-6) and min(cerr) < 1e-10,
      f"argmin {grid[int(np.argmin(cerr))]:.0e}, {min(cerr):.2e}")
check("l12 s[3] the forward difference is never better than about 1e-9", 5e-10 < min(ferr) < 2e-8, f"{min(ferr):.2e}")
check("l12 s[3] below about 1e-5 the central error rises again", cerr[9] > cerr[7] > cerr[4])
d2 = -2 * t(0.5) * true
check("l12 s[6] forward difference 0.7828, relative error 4.6e-3, |f''|h/2 = 0.0036",
      close(fwd(0.01), 0.7828, 5e-5) and close(abs(fwd(0.01) - true) / true, 4.6e-3, 5e-5) and close(abs(d2) / 2 * 0.01, 0.0036, 5e-5))

pts = {1e-8: (-8.4198, -8.4198), 1e-10: (-6.798, -6.3597), 1e-5: (-5.4396, -10.8133)}
check("l12 s[3] canvas points at 1e-5, 1e-8, 1e-10 (log10 of the forward and central errors)",
      all(close(math.log10(abs(fwd(h) - true)), a_, 0.01) and close(math.log10(abs(cen(h) - true)), b_, 0.01) for h, (a_, b_) in pts.items()))

# l12 s[7]: the kink.  On it the central difference is 0.5; the audit found "exactly on the kink" too narrow (any
# point within h straddles it), and the fix pass wrote "within $h$" in l12 s[7] and l16 s[6] options[1].why.
relu = lambda v: max(0.0, v)
hk = 0.001
check("l12 s[7] central difference of max(0, x) at 0 with h = 0.001 is 0.5", (relu(hk) - relu(-hk)) / (2 * hk) == 0.5)
off = [(relu(x0 + hk) - relu(x0 - hk)) / (2 * hk) for x0 in (0.0005, -0.0005)]
edge = (relu(hk + hk) - relu(hk - hk)) / (2 * hk)          # exactly h away: no longer straddles
L16 = load("l16-a-small-array-autograd")
kink_lines = [L12["screens"][7]["explain"]["text"], L16["screens"][6]["widget"]["options"][1]["why"]]
check("l12 s[7] explain, l16 s[6] options[1].why (fix pass, Finding 5): a point within h of the kink (here h/2 away) "
      "straddles it and fails against either slope; at h away it checks; the lines say 'within $h$'",
      close(off[0], 0.75, 1e-9) and close(off[1], 0.25, 1e-9) and close(edge, 1.0, 1e-9)
      and all("within $h$" in s_ for s_ in kink_lines) and "exactly" not in kink_lines[0],
      f"central differences {off[0]:.2f} and {off[1]:.2f} at +-h/2, {edge:.2f} at h")

# l12 s[5], quiz[2]: the course network's check at four steps
vals = {h: check_gradients(MLP(2, [3, 1], seed=42), X4, Y4, h) for h in (1e-1, 1e-2, 1e-4, 1e-6)}
check("l12 s[5] check 1.6e-3 at 1e-2, 1.6e-7 at 1e-4, below 1e-6 at 1e-6, 0.14 at 1e-1",
      close(vals[1e-2], 1.6e-3, 5e-5) and close(vals[1e-4], 1.6e-7, 5e-9) and vals[1e-6] < 1e-6 and close(vals[1e-1], 0.14, 0.005),
      ", ".join(f"{h:.0e}: {v:.2e}" for h, v in vals.items()))

# l12 s[9]: Black-Scholes delta N(d1) = 0.6368 and the wrong probability N(d2) = 0.5596
N = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
d1 = (math.log(1.0) + (0.05 + 0.02) * 1) / 0.2


def call(S):
    dd1 = (math.log(S / 100) + 0.07) / 0.2
    return S * N(dd1) - 100 * math.exp(-0.05) * N(dd1 - 0.2)


check("l12 s[9] delta 0.6368 by formula and by a 0.01 bump; N(d2) = 0.5596",
      close(N(d1), 0.6368, 5e-5) and close((call(100.01) - call(99.99)) / 0.02, 0.6368, 5e-5) and close(N(d1 - 0.2), 0.5596, 5e-5))

# ================================================================== level 4
# l13 s[5]: L = 0.5 ||AB||^2, dL/dA = (AB) B^T, checked against central differences
r0 = np.random.default_rng(0)
A, B = r0.standard_normal((3, 4)), r0.standard_normal((4, 2))
ana = A @ B @ B.T
num = np.zeros_like(A)
for i in np.ndindex(A.shape):
    k = A[i]
    A[i] = k + 1e-5
    up = 0.5 * ((A @ B) ** 2).sum()
    A[i] = k - 1e-5
    dn = 0.5 * ((A @ B) ** 2).sum()
    A[i] = k
    num[i] = (up - dn) / 2e-5
rel13 = np.abs(ana - num).max() / max(np.abs(ana).max(), np.abs(num).max())
check("l13 s[5] (AB)B^T agrees with central differences to about 1e-11", rel13 < 1e-9, f"{rel13:.1e}")
Xm, Gm = np.array([[2.0, -1.0], [1.0, 3.0]]), np.array([[1.0, 2.0], [-1.0, 0.5]])
right, wrong_t = Xm.T @ Gm, Gm.T @ Xm
check("l13 s[6] G^T X against X^T G: relative error 1.89 (global and per-entry forms agree here)",
      close(np.abs(right - wrong_t).max() / np.abs(right).max(), 1.89, 0.005)
      and close((np.abs(right - wrong_t) / np.maximum(np.maximum(np.abs(right), np.abs(wrong_t)), 1e-12)).max(), 1.89, 0.005))
for expr in ("np.ones(3).T @ np.ones(2)", "np.ones(3) * np.ones(2)"):
    try:
        eval(expr)
        r = False
    except ValueError:
        r = True
    check(f"l13 s[7] {expr} raises", r)

# l14 s[4], s[6]: silent broadcast against an in-place refusal
check("l14 s[4] (5, 1) + (5,) is (5, 5)", (np.zeros((5, 1)) + np.zeros(5)).shape == (5, 5))
g3 = np.zeros(3)
check("l14 s[6] (3,) + (5, 3) broadcasts to (5, 3)", (g3 + np.ones((5, 3))).shape == (5, 3))
try:
    g3 += np.ones((5, 3))
    r = False
except ValueError:
    r = True
check("l14 s[6] an in-place += into a (3,) array refuses", r)
G = np.arange(15.0).reshape(5, 3)
check("l14 unbroadcast (autograd.py) cases", ag.unbroadcast(G, (3,)).tolist() == [30.0, 35.0, 40.0]
      and ag.unbroadcast(G, (5, 1)).shape == (5, 1) and ag.unbroadcast(G, ()).item() == 105.0
      and ag.unbroadcast(np.arange(24.0).reshape(2, 4, 3), (4, 1)).tolist() == [[42.0], [60.0], [78.0], [96.0]])

# l15: softmax, the two stability traps, the batch gradient
z = np.array([2.0, 1.0, 0.1])
p = ag.softmax(z)
check("l15 softmax (0.659, 0.2424, 0.0986), loss 0.417 nats, 0.602 bits",
      np.allclose(p, [0.659, 0.2424, 0.0986], atol=5e-5) and close(-math.log(p[0]), 0.417, 5e-4) and close(-math.log2(p[0]), 0.602, 5e-4))
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    big = np.array([1000.0, 999.0, 998.1])
    naive = np.exp(big) / np.exp(big).sum()
    zz = np.array([0.0, -800.0])
    two_step = -np.log((np.exp(zz) / np.exp(zz).sum())[1])
check("l15 s[5] the direct softmax of logits near 1000 is nan; shifted, it is the course chances",
      bool(np.isnan(naive).all()) and np.allclose(ag.softmax(big), p))
check("l15 s[8] softmax then log gives inf at (0, -800); the fused loss is 800",
      math.isinf(two_step) and ag.cross_entropy(Tensor([[0.0, -800.0]]), np.array([1])).item() == 800.0)
Z = Tensor([[2.0, 1.0, 0.1], [0.5, 0.5, 1.5]])
ce = ag.cross_entropy(Z, np.array([0, 2]))
ce.backward()
check("l15 s[6] batch gradient -0.1705 and row 2's p - y", close(Z.grad[0, 0], -0.1705, 5e-5)
      and np.allclose(2 * Z.grad[1], [0.2119, 0.2119, -0.4239], atol=5e-5))
check("l15 quiz[0] 27 equal logits cost ln 27 = 3.2958", close(ag.cross_entropy(Tensor(np.zeros((1, 27))), np.array([3])).item(), 3.2958, 5e-5))

# l16 s[1], s[3]: the course network with arrays; the stale console figure; the mean at 0.2 retraces the sum at 0.05
def course_net():
    r = random.Random(42)
    Ws, bs = [], []
    for nin, nout in ((2, 3), (3, 1)):
        rows = [([r.uniform(-1, 1) for _ in range(nin)], r.uniform(-1, 1)) for _ in range(nout)]
        Ws.append(Tensor(np.array([w_ for w_, _ in rows]).T))
        bs.append(Tensor(np.array([b_ for _, b_ in rows])))
    return Ws, bs


XT, YT = np.array(X4), np.array(Y4).reshape(4, 1)


def fwd_net(Ws, bs):
    h = Tensor(XT)
    for W_, b_ in zip(Ws, bs):
        h = (h @ W_ + b_).tanh()
    return h


Ws, bs = course_net()
out_a = fwd_net(Ws, bs)
Ls = ((out_a - YT) ** 2).sum()
Ls.backward()
scal = MLP(2, [3, 1], seed=42)
sl = total_loss(scal, X4, Y4)
sl.backward()
check("l16 s[3] scalar and array runs agree to 1e-12", abs(Ls.item() - sl.data) < 1e-12 and abs(bs[1].grad[0] - scal.parameters()[-1].grad) < 1e-12)
Lm = ((out_a - YT) ** 2).mean()        # no zero_grad, no fresh forward: the console's '?' line without the reset
Lm.backward()
check("l16 s[3] without the reset the console prints -7.8406", close(bs[1].grad[0], -7.8406, 5e-5), f"{bs[1].grad[0]:.4f}")
Ws, bs = course_net()
Lm = ((fwd_net(Ws, bs) - YT) ** 2).mean()
Lm.backward()
check("l16 s[1], s[3] mean loss 1.3892 and b's gradient -0.6031", close(Lm.item(), 1.3892, 5e-5) and close(bs[1].grad[0], -0.6031, 5e-5))
for _ in range(200):
    for q in Ws + bs:
        q.zero_grad()
    ((fwd_net(Ws, bs) - YT) ** 2).mean().backward()
    ag.sgd_step(Ws + bs, 0.2)
end = ((fwd_net(Ws, bs) - YT) ** 2).sum().item()
check("l16 s[3], quiz[2] 200 steps at 0.2 on the mean end at 0.025020 summed", close(end, 0.025020, 5e-7) and close(end, ls[200], 1e-9), f"{end:.6f}")


# l16 s[5], review-4 items[8], homework-4 items[3]: the same check in float64 and float32
def layer_check(dtype, h):
    r = np.random.default_rng(4)
    X_, W_, b_ = (r.standard_normal(s).astype(dtype) for s in ((5, 3), (3, 4), (4,)))
    R_ = np.random.default_rng(9).standard_normal((5, 4)).astype(dtype)
    f_ = lambda: (np.tanh(X_ @ W_ + b_) * R_).sum(dtype=dtype)
    Gy = (1 - np.tanh(X_ @ W_ + b_) ** 2) * R_
    worst, top = 0.0, 1e-12
    for P_, g_ in ((W_, X_.T @ Gy), (b_, Gy.sum(axis=0))):
        for i in np.ndindex(P_.shape):
            k = P_[i]
            P_[i] = k + dtype(h)
            up = f_()
            P_[i] = k - dtype(h)
            dn = f_()
            P_[i] = k
            nm = float(up - dn) / (2 * h)
            worst = max(worst, abs(float(g_[i]) - nm))
            top = max(top, abs(float(g_[i])), abs(nm))
    return worst / top


e64 = layer_check(np.float64, 1e-5)
e32 = {h: layer_check(np.float32, h) for h in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 1e-4, 1e-5)}
check("l16 s[5] float64 at h = 1e-5 checks near 1e-11", e64 < 1e-9, f"{e64:.1e}")
check("l16 s[5] float32 at h = 1e-3 fails the 1e-6 exit, between 1e-5 and 1e-3", 1e-5 < e32[1e-3] < 1e-3, f"{e32[1e-3]:.1e}")
check("l16 s[5] in float32 a smaller step is worse", e32[1e-5] > e32[1e-4] > e32[1e-3])
check("homework-4 items[3]: float32 cannot reach 1e-6 whatever h is", min(e32.values()) > 1e-6, f"best {min(e32.values()):.1e}")


# l16 s[6]: a ReLU that works in place and returns its input records no slope
def relu_inplace(z_):
    z_.data[z_.data < 0] = 0
    return z_


r6 = np.random.default_rng(6)
X_, y_ = Tensor(r6.standard_normal((6, 4))), np.array([2, 0, 1, 2, 2, 0])
W1_, W2_ = Tensor(r6.standard_normal((4, 5))), Tensor(r6.standard_normal((5, 3)))
bad = ag.grad_check(lambda: ag.cross_entropy(relu_inplace(X_ @ W1_) @ W2_, y_), [W1_, W2_])
okk = ag.grad_check(lambda: ag.cross_entropy((X_ @ W1_).relu() @ W2_, y_), [W1_, W2_])
check("l16 s[6] the in-place ReLU fails the check by order 0.1; the ordinary one passes near 1e-11", bad > 1e-2 and okk < 1e-8, f"{bad:.3f}, {okk:.1e}")

# l16 s[8] explain: "The gradient checks pass near 1e-10"
errs = []
for k_ in (1, 2, 3):
    r_ = np.random.default_rng(20 + k_)
    Xk, yk = Tensor(r_.standard_normal((5, 3))), np.array([0, 1, 1, 0, 1])
    Wk1, bk1 = Tensor(r_.standard_normal((3, 4))), Tensor(r_.standard_normal(4))
    Wk2, bk2 = Tensor(r_.standard_normal((4, 2))), Tensor(r_.standard_normal(2))
    errs.append(ag.grad_check(lambda: ag.cross_entropy((Xk @ Wk1 + bk1).tanh() @ Wk2 + bk2, yk), [Wk1, bk1, Wk2, bk2]))
check("l16 s[8] seeded networks check between 1e-12 and 1e-9", all(1e-12 < e < 1e-9 for e in errs), ", ".join(f"{e:.1e}" for e in errs))

# autograd.py behaviour the lessons state
tt = Tensor(3.0)
(tt * tt).backward()
check("l16 s[7] a * a gives a.grad 6", tt.grad.item() == 6.0)
try:
    Tensor(np.ones((4, 2))).backward()
    r = False
except ValueError:
    r = True
check("l16 quiz[1] backward() on a (4, 2) tensor raises ValueError", r)
xx = Tensor([1.0])
yy = xx
for _ in range(5000):
    yy = yy * 1.0001 + 0.0
yy.backward()
check("l16 s[2] a chain of 10,000 operations runs with the explicit stack", close(xx.grad[0], 1.64868, 5e-6))
Wq = Tensor([[1.0, -2.0]])
gsum = np.zeros((1, 2))
for _ in range(3):                      # quiz[0]: L = loss(); L.backward(); sgd_step, with no zero_grad
    before = Wq.grad.copy()
    (Wq * Wq).sum().backward()
    gsum += Wq.grad - before
    ag.sgd_step([Wq], 0.01)
check("l16 quiz[0] with no zero_grad, W.grad holds the sum of the steps' gradients", np.allclose(Wq.grad, gsum) and not np.allclose(Wq.grad, 2 * Wq.data))
C_ = Tensor(np.zeros((10, 4)))
C_[np.array([[1, 2, 1], [0, 9, 9]])].sum().backward()
check("l16 s[9] repeated indices add (rows 1 and 9 twice), unused rows stay 0",
      C_.grad[1].tolist() == [2.0] * 4 and C_.grad[9].tolist() == [2.0] * 4 and C_.grad[5].tolist() == [0.0] * 4)
check("l16 s[10] one grad_check of the 64-32-3 model makes 4358 further forward passes", 2 * (64 * 32 + 32 + 32 * 3 + 3) == 4358)

# autograd.py: every operation against central differences, each with reuse and broadcasting
ra = np.random.default_rng(3)
Pa, Pb, Pc = Tensor(ra.standard_normal((3, 4))), Tensor(ra.standard_normal((4,))), Tensor(np.abs(ra.standard_normal((3, 1))) + 0.5)
Pd = Tensor(ra.standard_normal((2, 3, 4)))
idx = np.array([0, 2, 2])


def every_op():
    u = (Pa + Pb) * Pc - Pa / Pc + (2.0 - Pb) / (Pc + 1.0) + (-Pa) ** 2
    v = (u @ Pa.T).tanh().sum(axis=1, keepdims=True) + u.mean(axis=0).reshape(1, 4).relu().mean()
    w_ = (Pc.log() + Pa.exp() * 0.1)[idx].sum(axis=0).reshape(1, 4) @ ag.concat([Pb.reshape(4, 1), Pa.T], axis=1)
    s_ = (Pd @ Pa.T).mean(axis=(0, 2)).sum() + (3.0 / Pc).T.sum() + (1.0 - Pa)[1:, ::2].sum()
    return v.sum() + w_.sum() + s_ + ag.cross_entropy(u * 0.3, np.array([1, 3, 0]))


e_all = ag.grad_check(every_op, [Pa, Pb, Pc, Pd])
check("autograd.py: every operation (broadcast, reuse, stacked @, index with repeats, concat, cross_entropy) checks below 1e-8", e_all < 1e-8, f"{e_all:.1e}")
Pz = Tensor([0.0, 1.0])
Pz.relu().sum().backward()
check("autograd.py relu passes slope 0 at exactly 0 (as l15 s[7] states)", Pz.grad.tolist() == [0.0, 1.0])

# l12 s[4] against l16 summary.formula: the per-parameter relative error of level 3 and the global relative error of
# level 4 were presented as one check with one threshold (the fix pass now states the difference).  They differ: an error in a gradient much smaller than
# the largest one fails the first and passes the second.  Planted bug: a tanh whose slope is doubled, on a path whose
# gradients are about 1e-8 of the largest.
def tanh_doubled(x_):
    tv = np.tanh(x_.data)
    out = Tensor(tv, (x_,), "tanh")

    def _backward():
        x_.grad += 2.0 * (1.0 - tv * tv) * out.grad      # wrong by a factor of 2
    out._backward = _backward
    return out


rb = np.random.default_rng(12)
Wa, wb = Tensor(rb.standard_normal((3, 2))), Tensor(rb.standard_normal(3))
Xb = Tensor(rb.standard_normal((4, 3)))
f_bug = lambda: ((Xb @ Wa) ** 2).sum() + 1e-8 * tanh_doubled(Xb @ wb.reshape(3, 1)).sum()
glob = ag.grad_check(f_bug, [Wa, wb])
for q in (Wa, wb):
    q.zero_grad()
f_bug().backward()
per = 0.0
for i in range(3):
    k = wb.data[i]
    wb.data[i] = k + 1e-5
    up = f_bug().item()
    wb.data[i] = k - 1e-5
    dn = f_bug().item()
    wb.data[i] = k
    nm = (up - dn) / 2e-5
    per = max(per, abs(wb.grad[i] - nm) / max(abs(wb.grad[i]), abs(nm), 1e-12))
L13 = load("l13-backward-through-a-product")
note16 = L16["summary"]["formula"]["note"]
gc_lines = [L13["screens"][5]["explain"]["text"], L16["screens"][10]["explain"]["text"]]
check("l16 summary, s[10], l13 s[5] (fix pass, Finding 2): the global error passes a gradient wrong by a factor of 2 that "
      "is 1e-8 of the largest, level 3's per-parameter error flags it, and the lessons name the global form",
      glob < 1e-6 and per > 1e-2
      and "level 3" in gc_lines[0] and "global relative error" in gc_lines[0]
      and "largest gap by the largest gradient" in gc_lines[1],
      f"gradient of wb wrong by a factor of 2: grad_check (global) {glob:.1e} passes, level 3's per-parameter error "
      f"{per:.2f} fails")


# Fix-pass read, Finding 1: the remedy for a far smaller gradient.  grad_check on that parameter alone still differences
# the full loss, whose rounding (about eps |f| / h) swamps a gradient 1e-6 to 1e-8 of the largest, so correct code fails
# the 1e-6 gate and at 1e-8 its worst error nears the planted bug's (they overlap over 500 seeds).  A loss built from that path alone separates them.
def tanh_slope(k):
    def op(x_):
        tv = np.tanh(x_.data)
        out = Tensor(tv, (x_,), "tanh")

        def _backward():
            x_.grad += k * (1.0 - tv * tv) * out.grad
        out._backward = _backward
        return out
    return op


ALONE = {}
for s_ in (1e-6, 1e-7, 1e-8):
    for nm_, op_ in (("right", lambda x_: x_.tanh()), ("doubled", tanh_slope(2.0)), ("dropped", tanh_slope(0.0))):
        al_, own_ = [], []
        for seed in range(200):
            rs = np.random.default_rng(seed)
            Wa_, wb_ = Tensor(rs.standard_normal((3, 2))), Tensor(rs.standard_normal(3))
            Xb_ = Tensor(rs.standard_normal((4, 3)))
            path = lambda: s_ * op_(Xb_ @ wb_.reshape(3, 1)).sum()
            al_.append(ag.grad_check(lambda: ((Xb_ @ Wa_) ** 2).sum() + path(), [wb_]))
            own_.append(ag.grad_check(path, [wb_]))
        ALONE[s_, nm_] = (np.array(al_), np.array(own_))
right_alone_pass = max(np.mean(ALONE[s_, "right"][0] < 1e-6) for s_ in (1e-6, 1e-7, 1e-8))
overlap = ALONE[1e-8, "right"][0].max() > 0.5 * ALONE[1e-8, "doubled"][0].min()   # 500 seeds: 0.42 against 0.32
own_right = max(ALONE[s_, "right"][1].max() for s_ in (1e-6, 1e-7, 1e-8))
own_bug = min(ALONE[s_, b_][1].min() for s_ in (1e-6, 1e-7, 1e-8) for b_ in ("doubled", "dropped"))
check("l16 summary, s[10] (fix-pass read, Finding 1): over 200 seeds and gradients 1e-6 to 1e-8 of the largest, "
      "grad_check on that parameter alone fails right code and at 1e-8 comes within a factor of 2 of the doubled slope; a loss built from "
      "that path alone passes right code below 1e-8 and fails both bugs; the lessons give that remedy",
      right_alone_pass == 0.0 and overlap and own_right < 1e-8 and own_bug > 0.4
      and "loss built from its path alone" in note16 and "loss built from its path alone" in gc_lines[1]
      and "on its own" not in note16 and "of its own" not in gc_lines[1],
      f"alone, right code passes 1e-6 in {right_alone_pass:.0%} of seeds (median at 1e-8 "
      f"{np.median(ALONE[1e-8, 'right'][0]):.1e}, worst {ALONE[1e-8, 'right'][0].max():.2f}; doubled slope "
      f"{ALONE[1e-8, 'doubled'][0].min():.2f} to {ALONE[1e-8, 'doubled'][0].max():.2f}); own loss: right at most "
      f"{own_right:.1e}, bugs at least {own_bug:.2f}")

# autograd.py: Tensor(data) aliases a float64 array, so sgd_step changes the caller's array (noted, not a content claim)
raw = np.ones(3)
tw = Tensor(raw)
tw.grad[:] = 1.0
ag.sgd_step([tw], 0.5)
print(f"NOTE autograd.py Tensor(float64 array) shares memory with it: caller's array after sgd_step = {raw.tolist()}")

print()
print(f"{len(FAILS)} failing check(s)" + (": " + "; ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
