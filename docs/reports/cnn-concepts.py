"""Concept audit of course cnn, levels 1 to 3: empirical and code-behaviour claims re-run independently.

Run: OMP_NUM_THREADS=1 <venv>/python docs/reports/cnn-concepts.py [--quick]
Exit 0 means every claim behaves as the content says. A check that fails because the content is wrong stays
failing (audit findings 1 and 2 in docs/reviews/audit-cnn-1-3.md): it reads the content file and fails only while
the false sentence is still there, so the script exits 0 once the fix pass has changed the text. NOTE lines report
imprecise or misleading wording with the measured figures and never change the exit code.
Seeds: the course's own (0, 1, 2 and those in the lessons) and fresh ones (11 upwards) that no content file uses.
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import sys, math, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'cnn')


def content_has(fname, text):
    with open(os.path.join(COURSE, fname), encoding='utf8') as fh:
        return text in fh.read()

AI = os.path.join(HERE, '..', '..', 'app', 'content', 'data', 'ai')
sys.path.insert(0, AI)
from autograd import Tensor, cross_entropy, softmax, grad_check   # noqa: E402
import cnn_ops_l1 as o1   # noqa: E402
import cnn_ops_l2 as o2   # noqa: E402
import cnn_ops_l3 as o    # noqa: E402

QUICK = '--quick' in sys.argv
FAILS, NOTES = [], []


def check(ok, name, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail else ''), flush=True)
    if not ok:
        FAILS.append(name)


def note(name, detail):
    print('NOTE ' + name + f'  [{detail}]', flush=True)
    NOTES.append(name)


T0 = time.time()
# ------------------------------------------------------------------ level 1
x = np.array([3., 5, 4, 8, 6]); k = np.array([1., 0, -1])
check(np.allclose(np.convolve(x, k, 'valid'), -np.correlate(x, k, 'valid')) and np.convolve(x, k, 'valid')[0] == 1,
      'l1: np.convolve flips; an antisymmetric kernel gives the negative of the slide')
r = np.random.default_rng(111)
xs, ks = r.standard_normal(40), r.standard_normal(5)
check(np.allclose(np.convolve(xs, ks, 'valid'), o1.correlate1d(xs, ks[::-1])), 'hw1: convolution = unflipped slide of the reversed kernel')
z = np.zeros(4)
check(np.allclose(np.convolve(xs, ks), o1.correlate1d(np.concatenate([z, xs, z]), ks[::-1])), 'hw1: full convolution = pad k-1 zeros each side, reversed kernel')
sh = np.concatenate([np.zeros(3), xs[:-3]])
check(np.allclose(o1.correlate1d(sh, ks)[3:], o1.correlate1d(xs, ks)[:-3]), 'l1: the valid slide is shift-equivariant')
# l2: raw output tracks the level; normalised response finds the bump
p = 100.0 + np.arange(30); p[6] += 4
raw = o1.correlate1d(p, [1, 3, 1])


def nresp(w, kk):
    w = np.asarray(w, float) - np.mean(w); kc = np.asarray(kk, float) - np.mean(kk)
    d = np.linalg.norm(w) * np.linalg.norm(kc)
    return 0.0 if d == 0 else float(w @ kc / d)


rn = np.array([nresp(p[t:t + 3], [1, 3, 1]) for t in range(28)])
check(raw.argmax() == 27 and raw[27] == 640 and raw[5] == 542 and rn.argmax() == 5 and abs(rn[5] - 0.918) < 5e-4 and np.allclose(rn[8:], 0),
      'l2: raw output of (1,3,1) peaks at the highest price, the normalised response at the bump')

# l4: learning a planted kernel
def learn(xv, yv, klen, lr, steps, summed=False):
    kk = np.zeros(klen); losses = []
    for _ in range(steps):
        e = o1.correlate1d(xv, kk) - yv
        losses.append(float((e ** 2).sum() if summed else (e ** 2).mean()))
        g = 2 * o1.correlate1d(xv, e) / (1 if summed else len(e))
        kk = kk - lr * g
    e = o1.correlate1d(xv, kk) - yv
    return kk, losses, float((e ** 2).mean())


def planted(seed, n, kern, sd=0.1):
    g = np.random.default_rng(seed)
    xv = g.standard_normal(n)
    return xv, np.correlate(xv, kern, 'valid') + sd * g.standard_normal(n - len(kern) + 1)


xv, yv = planted(20, 200, [0.2, 0.3, 0.5])
kk, _, fin = learn(xv, yv, 3, 0.1, 100)
check(np.abs(kk - [0.2, 0.3, 0.5]).max() < 0.01 and abs(fin - 0.0108) < 2e-4, 'l4: 100 steps at 0.1 recover the planted kernel to the noise floor', f'k={np.round(kk, 3)} loss={fin:.4f}')
_, ls, _ = learn(xv, yv, 3, 0.1, 3, summed=True)
check(ls[1] / ls[0] > 2000 and ls[2] > ls[1] and round(ls[0], 1) == 92.0, 'l4: the summed loss at the same rate blows up', f'{[round(v) for v in ls]}')
floors, errs = [], []
for s in range(11, 31):
    xv2, yv2 = planted(s, 200, [0.2, 0.3, 0.5])
    k2, _, f2 = learn(xv2, yv2, 3, 0.1, 100)
    floors.append(f2); errs.append(np.abs(k2 - [0.2, 0.3, 0.5]).max())
check(0.008 < np.mean(floors) < 0.012 and max(errs) < 0.03, 'l4 fresh seeds: floor near the noise variance 0.01', f'mean floor {np.mean(floors):.4f}, worst weight error {max(errs):.3f}')
sf = []
for s in [21] + list(range(31, 41)):
    xv3, yv3 = planted(s, 1000, [0.1, -0.2, 0.2, 0.3, 0.5])
    # short kernel sees x_t..x_{t+2}: slide over x[:-2] so outputs line up with the 5-weight target
    k3, _, f3 = learn(xv3[:-2], yv3, 3, 0.1, 300)
    sf.append(f3)
check(abs(sf[0] - 0.3454) < 2e-3 and 0.31 < np.mean(sf[1:]) < 0.39, 'l4: a 3-weight kernel under a 5-weight truth levels off near 0.01 + 0.09 + 0.25', f'seed 21 {sf[0]:.4f}, fresh mean {np.mean(sf[1:]):.3f}')
# k/n of in-sample error removed on pure noise
def insample_cut(n, kq, reps, seed):
    g = np.random.default_rng(seed); out = []
    for _ in range(reps):
        rr = g.standard_normal(n)
        A = np.stack([rr[j:n - kq + j] for j in range(kq)], axis=1); yy = rr[kq:]
        beta = np.linalg.lstsq(A, yy, rcond=None)[0]
        out.append(1 - ((yy - A @ beta) ** 2).sum() / (yy ** 2).sum())
    return float(np.mean(out)), float(np.std(out) / math.sqrt(reps))


m1, se1 = insample_cut(250, 5, 4000, 112)
m2, se2 = insample_cut(500, 10, 4000, 113)
check(abs(m1 - 0.02) < 0.002 and abs(m2 - 0.02) < 0.002, 'l4/hw1: k weights on n noisy days cut in-sample squared error by about k/n', f'5/250: {m1:.4f} (se {se1:.4f}); 10/500: {m2:.4f}')
# central against one-sided differences on the lesson's loss (mean of conv squared)
g = np.random.default_rng(114); xg, kg = g.standard_normal(30), g.standard_normal(3)
L = lambda kq: float((o1.correlate1d(xg, kq) ** 2).mean())
an = 2 * o1.correlate1d(xg, o1.correlate1d(xg, kg)) / 28
h = 1e-5
cen = np.array([(L(kg + h * e) - L(kg - h * e)) / (2 * h) for e in np.eye(3)])
one = np.array([(L(kg + h * e) - L(kg)) / h for e in np.eye(3)])
rel = lambda a, b: np.abs(a - b).max() / max(np.abs(a).max(), np.abs(b).max())
check(rel(an, cen) < 1e-8 and 1e-6 < rel(an, one) < 1e-4, 'l4: central differences agree far below 1e-6; one-sided ones leave about 1e-5', f'central {rel(an, cen):.1e}, one-sided {rel(an, one):.1e}')
kt, xt = Tensor(kg.copy()), Tensor(xg.copy()); tt = g.standard_normal(28)
check(grad_check(lambda: ((o1.conv1d(xt, kt) - tt) ** 2).mean(), [xt, kt]) < 1e-8, 'l4: cnn_ops_l1.conv1d passes grad_check on a fresh case')
X2, K2 = Tensor(g.standard_normal((6, 7))), Tensor(g.standard_normal((2, 3))); M2 = g.standard_normal((5, 5))
check(grad_check(lambda: (o1.conv2d(X2, K2) * M2).sum(), [X2, K2]) < 1e-8, 'L1: cnn_ops_l1.conv2d passes grad_check (non-square kernel)')

# ------------------------------------------------------------------ level 2
g = np.random.default_rng(115)
ok = True
for (n, kq, pq, sq) in [(8, 3, 1, 2), (10, 3, 0, 2), (9, 2, 0, 3), (32, 5, 2, 2), (12, 3, 0, 4), (50, 4, 1, 3), (7, 3, 1, 2)]:
    starts = [c for c in range(0, n + 2 * pq, sq) if c + kq <= n + 2 * pq]
    ok &= len(starts) == o2.out_size(n, kq, pq, sq) == (n + 2 * pq - kq) // sq + 1
check(ok, 'l5: floor((n + 2p - k)/s) + 1 equals a brute-force count of the starts that fit')
xi = g.standard_normal((2, 3, 7, 6)); cols_g = g.standard_normal(o2.im2col(xi, 3, 2, 1).shape)
check(abs((o2.im2col(xi, 3, 2, 1) * cols_g).sum() - (xi * o2.col2im(cols_g, xi.shape, 3, 2, 1)).sum()) < 1e-9, 'l8: col2im is the adjoint of im2col (stride 2, padding 1)')
cnt = o2.col2im(np.ones((16, 9)), (1, 1, 4, 4), 3, 1, 1)[0, 0]
check(cnt[0, 0] == 4 and cnt[0, 1] == 6 and cnt[1, 1] == 9, 'l8: an all-ones gradient adds up to 4, 6 and 9 shares')
Wt, bt, xt4 = Tensor(g.standard_normal((3, 2, 3, 3))), Tensor(g.standard_normal(3)), Tensor(g.standard_normal((2, 2, 5, 6)))
M4 = g.standard_normal((2, 3, 3, 3))
check(grad_check(lambda: (o2.conv2d(xt4, Wt, bt, 2, 1) * M4).sum(), [xt4, Wt, bt]) < 1e-8, 'L2: cnn_ops_l2.conv2d passes grad_check (stride 2, padding 1)')
xp4 = Tensor(g.standard_normal((2, 2, 4, 6))); M5 = g.standard_normal((2, 2, 2, 3))
check(grad_check(lambda: (o2.maxpool2d(xp4, 2) * M5).sum(), [xp4]) < 1e-8 and grad_check(lambda: (o2.avgpool2d(xp4, 2) * M5).sum(), [xp4]) < 1e-8,
      'L2: max and average pooling pass grad_check')
# loop against one product
img = g.standard_normal((1, 1, 16, 16)); Wq = g.standard_normal((16, 1, 3, 3))


def loop_conv():
    xpad = np.pad(img[0, 0], 1); out = np.zeros((16, 16, 16))
    for f in range(16):
        for i in range(16):
            for j in range(16):
                out[f, i, j] = np.sum(xpad[i:i + 3, j:j + 3] * Wq[f, 0])
    return out


def best(fn, reps=5):
    ts = []
    for _ in range(reps):
        t = time.perf_counter(); res = fn(); ts.append(time.perf_counter() - t)
    return min(ts), res


tl, a_ = best(loop_conv); tm, b_ = best(lambda: (o2.im2col(img, 3, 1, 1) @ Wq.reshape(16, -1).T).reshape(16, 16, 16).transpose(2, 0, 1))
check(np.allclose(a_, b_) and tl / tm > 10, 'l8: the im2col product is far faster than the triple loop (the lesson says about 50 times in Pyodide)', f'CPython ratio {tl / tm:.0f}')
# pooling and a one-pixel shift (l6)
m = np.array([[1, 3, 2, 0], [4, 2, 1, 1], [0, 1, 5, 2], [3, 2, 0, 6]], float)
mv = np.zeros_like(m); mv[:, 1:] = m[:, :-1]
mp = lambda a: a.reshape(2, 2, 2, 2).max(axis=(1, 3)); ap = lambda a: a.reshape(2, 2, 2, 2).mean(axis=(1, 3))
check((mp(m) != mp(mv)).sum() == 2 and (ap(m) != ap(mv)).sum() == 4, 'l6: the one-pixel shift changes 2 of 4 max-pooled and all 4 average-pooled values')
# l6 s5 feedback.correct: "A shift that keeps each maximum inside its window changes nothing". Top-right window: its maximum 2
# moves from column 2 to column 3 (still inside), yet the pooled value changes because the 3 moves in.
counter = (m[0, 2] == 2 and mv[0, 3] == 2) and mp(m)[0, 1] != mp(mv)[0, 1]
check(not (counter and content_has('l6-pooling.json', 'A shift that keeps each maximum inside its window changes nothing')),
      'l6 s5 feedback: "a shift that keeps each maximum inside its window changes nothing" (finding 2: the top-right window keeps its 2 and still changes, 2 to 3)')
# receptive field by perturbation (l7 rule: r += (k - 1) * jump)
def rf_side(layers, n=40):
    def fwd(a):
        for kind in layers:
            if kind == 'c':
                a = o1.correlate2d(a, np.ones((3, 3)))
            else:
                hh, ww = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2
                a = a[:hh, :ww].reshape(hh // 2, 2, ww // 2, 2).mean(axis=(1, 3))
        return a
    base = fwd(np.zeros((n, n))); ci = base.shape[0] // 2; hit = []
    for c in range(n):
        a = np.zeros((n, n)); a[:, c] = 1.0
        if fwd(a)[ci, ci] != base[ci, ci]:
            hit.append(c)
    return max(hit) - min(hit) + 1


check(rf_side('cc') == 5 and rf_side('ccc') == 7 and rf_side('cpc') == 8 and rf_side('cpcpc') == 18, 'l7/review-2: receptive fields 5, 7, 8 and 18 by perturbing the input')

# ------------------------------------------------------------------ level 3
os.chdir(AI)
Xt, yt, Xv, yv_, Xh, yh = o.load_split()
check((len(Xt), len(Xv), len(Xh)) == (1005, 252, 540), 'L3: split sizes 1,005 / 252 / 540')
W = {k_: o.load_weights(f'cnn-w-{k_}.json') for k_ in ('exit', 'small', 'mlp', 'mlp-aug', 'res')}
SH = [(1, 0), (-1, 0), (0, 1), (0, -1)]; SH2 = [(2, 0), (-2, 0), (0, 2), (0, -2)]
acc = o.accuracy
shm = lambda fn, P, X, y, S=SH: float(np.mean([acc(fn, P, o.shift_images(X, dx, dy), y) for dx, dy in S]))
a_exit, a_small, a_res, a_mlp = acc(o.cnn_logits, W['exit'], Xh, yh), acc(o.cnn_logits, W['small'], Xh, yh), acc(o.res_logits, W['res'], Xh, yh), acc(o.mlp_logits, W['mlp'], Xh, yh)
check(round(a_exit, 4) == 0.9852 and round(a_small, 4) == 0.9241 and round(a_res, 4) == 0.9815 and round(a_mlp, 2) == 0.97,
      'l9-l12: shipped weights score 0.9852 (exit), 0.9241 (8 filters), 0.9815 (residual), 0.97 (MLP) held out', f'{a_exit:.4f} {a_small:.4f} {a_res:.4f} {a_mlp:.4f}')
cm = o.confusion(yh, o.predict(o.cnn_logits, W['exit'], Xh))
pc = np.diag(cm) / cm.sum(axis=1)
check(np.trace(cm) == 532 and pc.argmin() == 8 and round(pc[8], 4) == 0.9615 and cm[8, 1] == 2, 'l9: 532 of 540 on the diagonal; digit 8 is the worst class at 0.9615')
pz = softmax(o.cnn_logits(W['exit'], np.zeros((1, 1, 8, 8))).data)[0]
check(pz.argmax() == 4 and round(pz.max(), 2) == 0.12 and round(pz.min(), 2) == 0.09, 'l9: a blank image gives class 4 at 0.12, probabilities 0.09 to 0.12', f'{np.round(pz, 3)}')
# l9 s8: "F1 is negative almost everywhere: it fires where there is no ink at all" needs a positive bias
Wc, bc = W['exit'][0], W['exit'][1]
f1 = [i for i in range(16) if abs(Wc[i, 0, 0, 0] + 0.6) < 0.006 and abs(Wc[i, 0, 1, 0] + 1.1) < 0.006][0]
allX = np.concatenate([Xt, Xv, Xh])
hall = o.conv2d(allX, Wc, bc, 1, 1).relu().data
blank = o.conv2d(np.zeros((1, 1, 8, 8)), Wc, bc, 1, 1).relu().data[0]
f1_dead = (Wc[f1] < 0).all() and bc[f1] < 0 and hall[:, f1].max() == 0 and blank[f1].max() == 0
check(not (f1_dead and content_has('l9-reading-digits.json', 'it fires where there is no ink at all')),
      'l9 s8: "F1 is negative almost everywhere: it fires where there is no ink at all" (finding 1: all nine weights and the bias are negative, so it never fires)',
      f'filter index {f1}, bias {bc[f1]:.3f}, largest activation over all 1,797 digits {hall[:, f1].max():.1f}, on a blank image {blank[f1].max():.1f}')
check(sorted(int(i) for i in range(16) if blank[i].max() > 0) == [i for i in range(16) if bc[i] > 0], 'l9 s9: on a blank image each map is max(b_f, 0): only filters with a positive bias fire')
sc = [acc(o.cnn_logits, W['exit'], o.shift_images(Xh, dx, dy), yh) for dx, dy in SH]
c1, m1_, a1 = np.mean(sc), shm(o.mlp_logits, W['mlp'], Xh, yh), shm(o.mlp_logits, W['mlp-aug'], Xh, yh)
check([round(v, 3) for v in sc] == [0.657, 0.663, 0.494, 0.657] and round(c1, 3) == 0.618 and round(m1_, 3) == 0.447 and round(a1, 3) == 0.951,
      'l12: shipped nets on the four one-pixel shifts: CNN 0.618, MLP 0.447, augmented MLP 0.951')
check(shm(o.cnn_logits, W['exit'], Xh, yh, SH2) < 0.2 and shm(o.mlp_logits, W['mlp'], Xh, yh, SH2) < 0.2, 'l12: at two pixels both shipped nets fall below 0.2')
# zero-started block = the shallow net (l11 s7)
P0 = o.init_res(7, True)
check(np.array_equal(o.res_logits(P0, Xh[:50]).data, o.cnn_logits([P0[0], P0[1], P0[6], P0[7]], Xh[:50]).data), 'l11: with the second convolution at zero the residual net computes exactly the shallow net')
# conv + ReLU is shift-equivariant away from the border the ink leaves by; the pooled map is not (l12 s2, s4)
h0 = o.conv2d(Xh[:200], Wc, bc, 1, 1).relu().data
h1 = o.conv2d(o.shift_images(Xh[:200], 1, 0), Wc, bc, 1, 1).relu().data
inner_equal = np.allclose(h1[..., 2:7], h0[..., 1:6])
p0, p1 = o2.maxpool2d(h0, 2).data, o2.maxpool2d(h1, 2).data
check(inner_equal and np.mean(p0 != p1) > 0.3, 'l12: feature maps move with the input (interior columns identical); the pooled map changes', f'{np.mean(p0 != p1):.2f} of pooled values change')

SEEDS = [0, 1, 2]
FRESH = [11, 12, 13] if QUICK else [11, 12, 13, 14, 15, 16, 17, 18]
FRESH_EXIT = FRESH if QUICK else list(range(11, 31))


def fit_val(fn, P, X, y, ep, lr, s, **kw):
    curve = []
    Pf, Ls = o.fit(fn, P, X, y, ep, lr, s, on_epoch=lambda e, q: curve.append(acc(fn, q, Xv, yv_)), **kw)
    return Pf, Ls, curve


# l10 s0, s6: three rates on the 8-filter net
cur = {lr: fit_val(o.cnn_logits, o.init_cnn(8, 0), Xt, yt, 10, lr, 0)[2] for lr in (0.001, 0.01, 0.1)}
check([round(cur[lr][-1], 3) for lr in (0.01, 0.1, 0.001)] == [0.937, 0.917, 0.889] and int(np.argmax(cur[0.01])) + 1 == 9 and round(max(cur[0.01]), 3) == 0.964,
      'l10: seed 0 curves end at 0.937 (0.01), 0.917 (0.1), 0.889 (0.001); rate 0.01 peaks at epoch 9 (0.964)')
fin = {lr: [] for lr in (0.001, 0.01, 0.1)}; best_ = {lr: [] for lr in (0.001, 0.01, 0.1)}
for s in FRESH:
    for lr in fin:
        cv = fit_val(o.cnn_logits, o.init_cnn(8, s), Xt, yt, 10, lr, s)[2]
        fin[lr].append(cv[-1]); best_[lr].append(max(cv))
mf = {lr: float(np.mean(v)) for lr, v in fin.items()}
print('     fresh-seed final validation by rate:', {lr: [round(v, 3) for v in fin[lr]] for lr in fin})
check(mf[0.001] < mf[0.01] and mf[0.001] < mf[0.1], 'l10 fresh seeds: rate 0.001 ends lowest after 10 epochs (too slow)', f'means {mf}')
RATE_01_BEST = mf[0.01] >= mf[0.1]
small_ok = all(v >= 0.90 for v in fin[0.01])
check(small_ok, 'l10 fresh seeds: the 8-filter net at rate 0.01 reaches 0.90 on validation in 10 epochs', f'min {min(fin[0.01]):.3f}')
# l10 s8: Adam at rate 3
div_ok = True; det = []
for s in SEEDS + FRESH[:3]:
    Pd, Ld, cd = fit_val(o.cnn_logits, o.init_cnn(8, s), Xt, yt, 3, 3.0, s)
    ncls = len(set(o.predict(o.cnn_logits, Pd, Xv).tolist()))
    det.append((s, round(Ld[0], 1), round(Ld[-1], 2), ncls, round(cd[-1], 3)))
    div_ok &= Ld[0] > 4 and all(v > math.log(10) for v in Ld[1:]) and ncls == 1 and cd[-1] < 0.15
check(div_ok, 'l10: Adam at rate 3 sends the first-epoch loss above 4, then stays above ln 10 with one class for every validation digit (course and fresh seeds)', f'{det}')

# l10 s9: the exit recipe
def exit_run(s):
    return o.fit(o.cnn_logits, o.init_cnn(16, s), Xt, yt, 30, 0.02, s, cosine=True)[0]


def mlp_run(s):
    return o.fit(o.mlp_logits, o.init_mlp(40, s), Xt, yt, 30, 0.02, s, cosine=True)[0]


EX = {s: exit_run(s) for s in SEEDS + FRESH_EXIT}
te = {s: acc(o.cnn_logits, EX[s], Xh, yh) for s in EX}
check(all(te[s] >= 0.98 for s in SEEDS) and abs(te[0] - a_exit) < 1e-9, 'l10: the exit recipe scores at least 0.98 held out on seeds 0, 1, 2 (seed 0 = the shipped weights)', f'{[round(te[s], 4) for s in SEEDS]}')
fresh_te = [te[s] for s in FRESH_EXIT]
EXIT_FRESH_OK = all(v >= 0.98 for v in fresh_te)
print('     fresh-seed exit held-out accuracy:', [round(v, 4) for v in fresh_te])
check(min(fresh_te) >= 0.97 and np.mean(fresh_te) >= 0.98, 'l10 fresh seeds: the exit recipe averages 0.98 or more held out and never falls below 0.97', f'mean {np.mean(fresh_te):.4f}, sd {np.std(fresh_te):.4f}, min {min(fresh_te):.4f}')
if not EXIT_FRESH_OK and content_has('l10-training-the-cnn.json', 'clears 0.98 held out on three seeds'):
    note('l10 s9 and summary say the exit recipe clears 0.98 on three seeds (finding 3: true of seeds 0, 1, 2, not of the recipe)', f'{sum(v >= 0.98 for v in fresh_te)} of {len(fresh_te)} fresh seeds reach 0.98; range {min(fresh_te):.4f} to {max(fresh_te):.4f}; one digit of 540 is 0.0019')
vlr = {lr: acc(o.cnn_logits, o.fit(o.cnn_logits, o.init_cnn(16, 0), Xt, yt, 30, lr, 0, cosine=True)[0], Xv, yv_) for lr in (0.005, 0.01)}
vlr[0.02] = acc(o.cnn_logits, EX[0], Xv, yv_)
check(vlr[0.02] >= max(vlr[0.005], vlr[0.01]), 'l10: of rates 0.005, 0.01 and 0.02, rate 0.02 does best on validation (seed 0)', f'{ {a: round(b, 4) for a, b in vlr.items()} }')

# l12: shift gap on course and fresh seeds
ML = {s: mlp_run(s) for s in SEEDS + FRESH[:5]}
gaps = {s: shm(o.cnn_logits, EX[s], Xh, yh) - shm(o.mlp_logits, ML[s], Xh, yh) for s in ML}
vgaps = [shm(o.cnn_logits, EX[a], Xv, yv_) - shm(o.mlp_logits, ML[b], Xv, yv_) for a in SEEDS for b in SEEDS]
check(all(gaps[s] >= 0.10 for s in SEEDS) and min(vgaps) >= 0.17, 'l12: the CNN leads the same-size MLP by 0.10 or more on one-pixel shifts on three seeds (0.17 or more on validation, every pair)', f'test {[round(gaps[s], 3) for s in SEEDS]}, min validation pair {min(vgaps):.3f}')
fg = [gaps[s] for s in FRESH[:5]]
check(all(v >= 0.10 for v in fg), 'l12 fresh seeds: the margin of 0.10 holds', f'{[round(v, 3) for v in fg]}')
check(all(shm(o.cnn_logits, EX[s], Xh, yh, SH2) < 0.2 and shm(o.mlp_logits, ML[s], Xh, yh, SH2) < 0.2 for s in ML), 'l12: at two pixels both nets fall below 0.2 (course and fresh seeds)')
drop_c = np.mean([te[s] - shm(o.cnn_logits, EX[s], Xh, yh) for s in ML]); drop_m = np.mean([acc(o.mlp_logits, ML[s], Xh, yh) - shm(o.mlp_logits, ML[s], Xh, yh) for s in ML])
check(drop_c > 1 / 3 - 0.05 and drop_m > 0.5, 'l12: one pixel costs the CNN about a third or more of its accuracy and the MLP more than half', f'drops {drop_c:.3f} and {drop_m:.3f}')
# augmentation
Xa = np.concatenate([Xt] + [o.shift_images(Xt, dx, dy) for dx, dy in SH]); ya = np.concatenate([yt] * 5)
aseeds = SEEDS + ([] if QUICK else FRESH[:2])
AC = {s: o.fit(o.cnn_logits, o.init_cnn(16, s), Xa, ya, 10, 0.02, s, cosine=True)[0] for s in aseeds}
AM = {s: o.fit(o.mlp_logits, o.init_mlp(40, s), Xa, ya, 10, 0.02, s, cosine=True)[0] for s in aseeds}
ag = {s: (shm(o.cnn_logits, AC[s], Xh, yh), shm(o.mlp_logits, AM[s], Xh, yh)) for s in aseeds}
check(all(ag[s][0] > 0.96 and ag[s][1] > 0.93 and ag[s][0] - ag[s][1] < 0.05 for s in SEEDS) and [round(ag[s][0] - ag[s][1], 3) for s in SEEDS] == [0.019, 0.023, 0.022],
      'l12: trained on shifted copies, CNN above 0.96, MLP above 0.93, gaps 0.019, 0.023, 0.022', f'{ {s: (round(a, 3), round(b, 3)) for s, (a, b) in ag.items()} }')
check(all(0 < ag[s][0] - ag[s][1] < 0.05 for s in aseeds), 'l12 fresh seeds: the augmented gap stays under 0.05 with the CNN ahead')
v2 = [shm(o.cnn_logits, AC[s], Xv, yv_, SH2) - shm(o.mlp_logits, AM[s], Xv, yv_, SH2) for s in SEEDS]
check(all(0.06 <= round(v, 2) <= 0.10 for v in v2), 'l12: at two pixels the augmented gap returns to between 0.06 and 0.10 on validation', f'{[round(v, 3) for v in v2]}')
# l12 s10 wording: "the CNN led the MLP ... by under 0.03 once the MLP trained on shifted copies". True of the AUGMENTED CNN only.
plain_vs_aug = [shm(o.cnn_logits, EX[s], Xv, yv_) - shm(o.mlp_logits, AM[s], Xv, yv_) for s in SEEDS]
aug_vs_aug = [shm(o.cnn_logits, AC[s], Xv, yv_) - shm(o.mlp_logits, AM[s], Xv, yv_) for s in SEEDS]
check(max(aug_vs_aug) < 0.03 and min(aug_vs_aug) > 0, 'l12: augmented CNN against augmented MLP on shifted validation digits: lead under 0.03', f'{[round(v, 3) for v in aug_vs_aug]}')
if max(plain_vs_aug) < 0 and content_has('l12-shifted-digits.json', 'and by under 0.03 once the MLP trained on shifted copies'):
    note('l12 s10 says the CNN led by under 0.03 once the MLP trained on shifted copies (finding 5: true only when the CNN trained on them too)', f'plain CNN minus augmented MLP {[round(v, 3) for v in plain_vs_aug]}')
# hw3: one epoch of fine-tuning on shifted copies
ft = []
for s in SEEDS:
    Pf = o.fit(o.cnn_logits, W['exit'], Xa, ya, 1, 0.01, s)[0]
    ft.append((shm(o.cnn_logits, W['exit'], Xv, yv_), shm(o.cnn_logits, Pf, Xv, yv_)))
check(all(abs(a - 0.65) < 0.03 and abs(b - 0.90) < 0.035 for a, b in ft), 'homework-3: one epoch on shifted copies lifts shifted validation accuracy from about 0.65 to about 0.90', f'{[(round(a, 3), round(b, 3)) for a, b in ft]}')
# quiz l12: a global average pool is more tolerant (smaller drop), with no new data
def gap_logits(params, X):
    Wg, bg, Vg, cg = params
    hq = o.conv2d(X, Wg, bg, 1, 1).relu()
    return hq.mean(axis=(2, 3)) @ Vg + cg


def init_gap(s):
    gq = np.random.default_rng(s)
    return [gq.standard_normal((16, 1, 3, 3)) * math.sqrt(2 / 9), np.zeros(16), gq.standard_normal((16, 10)) / 4.0, np.zeros(10)]


gd = []
for s in SEEDS[:2] if QUICK else SEEDS:
    Pg = o.fit(gap_logits, init_gap(s), Xt, yt, 30, 0.02, s, cosine=True)[0]
    gd.append((acc(gap_logits, Pg, Xh, yh), shm(gap_logits, Pg, Xh, yh)))
rel_gap = np.mean([1 - b / a for a, b in gd]); rel_cnn = np.mean([1 - shm(o.cnn_logits, EX[s], Xh, yh) / te[s] for s in SEEDS])
check(rel_gap < rel_cnn, 'l12 quiz: a global average pool before the dense layer loses a smaller share of its accuracy under one-pixel shifts', f'GAP net clean/shifted {[(round(a, 3), round(b, 3)) for a, b in gd]}; relative drop {rel_gap:.2f} against {rel_cnn:.2f}')
g0, g1 = h0.mean(axis=(2, 3)), h1.mean(axis=(2, 3))
relch = lambda a, b: float(np.mean(np.linalg.norm((a - b).reshape(len(a), -1), axis=1) / np.linalg.norm(a.reshape(len(a), -1), axis=1)))
check(relch(g0, g1) < 0.1 < relch(p0, p1), 'l12 quiz: a one-pixel shift barely changes the 16 global averages and changes the 256 pooled values a lot', f'relative change {relch(g0, g1):.3f} against {relch(p0, p1):.3f}')
if np.mean([b for _, b in gd]) < np.mean([shm(o.cnn_logits, EX[s], Xh, yh) for s in SEEDS]) and content_has('l12-shifted-digits.json', 'A global pool or augmentation would add more'):
    note('l12 quiz 3 and s6: a global pool adds tolerance (finding 6: on this one-layer net it costs more than it buys)', f'global-pool net held out {np.mean([a for a, _ in gd]):.3f}, shifted {np.mean([b for _, b in gd]):.3f}; the digits CNN shifted {np.mean([shm(o.cnn_logits, EX[s], Xh, yh) for s in SEEDS]):.3f}')

# l11: plain against residual, small start, plain gradient descent
plain = lambda P, X: o.res_logits(P, X, skip=False)


def stuck(ls, level=2.2):
    n = 0
    for v in ls:
        if v > level:
            n += 1
        else:
            break
    return n


RD = {}
for s in SEEDS + FRESH[:5]:
    Pq = o.init_res(s, False, 0.01)
    RD[s] = (o.fit(o.cnn_logits, [Pq[0], Pq[1], Pq[6], Pq[7]], Xt, yt, 6, 0.05, s, opt='sgd')[1], o.fit(plain, Pq, Xt, yt, 6, 0.05, s, opt='sgd')[1], o.fit(o.res_logits, Pq, Xt, yt, 6, 0.05, s, opt='sgd')[1])
check([stuck(RD[s][1]) for s in SEEDS] == [2, 3, 4] and all(stuck(RD[s][2]) == 0 for s in SEEDS) and all(RD[s][2][-1] < RD[s][1][-1] for s in SEEDS)
      and [round(v, 3) for v in RD[0][1]] == [2.301, 2.283, 2.124, 1.337, 0.574, 0.389] and [round(v, 3) for v in RD[0][2]] == [1.888, 1.084, 0.662, 0.422, 0.282, 0.253],
      'l11: seeds 0, 1, 2: the plain deep net is stuck near ln 10 for 2, 3, 4 epochs, the residual net for none and ends lower')
check(all(all(pv > sv for pv, sv in zip(RD[s][1], RD[s][0])) for s in SEEDS) and abs(RD[0][0][2] - 0.76) < 0.006, 'l11: the plain net is above the shallow net at every epoch; shallow 0.76 at epoch 3')
RES_BELOW_SHALLOW = all(all(rv < sv for rv, sv in zip(RD[s][2], RD[s][0])) for s in RD)
check(all(stuck(RD[s][1]) >= 1 and stuck(RD[s][2]) == 0 and RD[s][2][-1] < RD[s][1][-1] for s in FRESH[:5]), 'l11 fresh seeds: plain stuck at least one epoch, residual never, residual ends lower', f'stuck epochs {[stuck(RD[s][1]) for s in FRESH[:5]]}')
print('     residual below shallow at every epoch on every seed:', RES_BELOW_SHALLOW, [(round(RD[s][0][-1], 3), round(RD[s][2][-1], 3)) for s in RD])
# "With He starts and Adam these layers train well" (l11 s0 explain): the same plain deep net, no skip
he = []
for s in [0, 11, 12]:
    Ph = o.init_res(s, False)
    Pf, Lh = o.fit(plain, Ph, Xt, yt, 6, 0.01, s)
    he.append((stuck(Lh), round(Lh[-1], 3), round(acc(plain, Pf, Xv, yv_), 3)))
check(all(a == 0 and b < 0.2 and c > 0.93 for a, b, c in he), 'l11: with He starts and Adam the plain deep net (no skip) trains at once', f'(stuck, final loss, validation) {he}')
# block gradient: identity term (l11 s9)
g = np.random.default_rng(116)
xb = Tensor(g.standard_normal((1, 2, 4, 4))); ps = [Tensor(g.standard_normal((2, 2, 3, 3))), Tensor(g.standard_normal(2)), Tensor(np.zeros((2, 2, 3, 3))), Tensor(np.zeros(2))]
Mb = g.standard_normal((1, 2, 4, 4))
err = grad_check(lambda: (o.block(xb, *ps) * Mb).sum(), [xb] + ps)
check(err < 1e-6 and np.allclose(xb.grad, Mb), 'l11: with F switched off the gradient of x through the block is exactly M (the identity term)')

# ------------------------------------------------------------------ exit
print(f'{len(NOTES)} notes, {len(FAILS)} failed, {time.time() - T0:.0f} s')
for f in FAILS:
    print('  failed:', f)
sys.exit(1 if FAILS else 0)
