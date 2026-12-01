"""Recompute every number stated in post-train level 1 (Supervised fine-tuning) and check each at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only post-train-L1
(NumPy only; strict coverage; about two minutes with one BLAS thread; exits 0 when every check passes).

What it does, two routes each:
- Rebuilds the invented chat set (post-train-chat.json) from its recipe and compares it with the shipped file.
- Retrains the shipped SFT model (Adam 0.0001, 8 conversations a step, seed 0, 1,000 steps from the gpt L2 weights resized
  to 68 ids with seed 0) with a loop written out below (route B: its own template, mask, padding and Adam call), and compares
  it with post-train-w-sft-*.json (float32) and with post_ops_l1.sft_train (route A).
- Re-runs the three recorded runs of l4 (rates 0.0003, 0.0001, 0.00003, 2,000 steps) and compares the canvas curves.
- Recomputes every loss by gpt_ops_l2's NumPy forward pass and by seq_ops_l4.lm_logits, every count by formula and by array.
- Runs every code widget in CPython with the page's judge: solution passes, starter fails, each mutant first fails its test.
`--write` rebuilds the chat file and the shipped weights, then exits.
"""
import json
import math
import os
import shutil
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
from autograd import Tensor, cross_entropy  # noqa: E402
from nt_ops_l1 import adam_step  # noqa: E402
import seq_ops_l4 as S4  # noqa: E402
import gpt_ops_l2 as G  # noqa: E402
import gpt_ops_l3 as G3  # noqa: E402
import post_ops_l1 as P  # noqa: E402

TXT = open(os.path.join(DATA, 'tiny-shakespeare.txt')).read()

# ---------------- the chat set: rebuilt from its recipe ----------------
NAMES = ('Romeo Juliet Hamlet Lear Portia Viola Iago Puck Oberon Brutus Bianca Hermia Helena Banquo Duncan Edgar Edmund '
         'Kent Regan Celia Olivia Feste Ariel Hero Tybalt Paris Lucio Angelo Adam Oliver Jaques Timon Cleon Imogen Cloten '
         'Thurio Julia Silvia Speed Launce Pistol Percy Ross Lennox Peter Elbow Froth Pompey Anne Grey').split()


def build_chat():
    names = list(NAMES)
    np.random.default_rng(0).shuffle(names)

    def nc(ns):
        out = []
        for n in ns:
            out.append([{'role': 'user', 'content': f'Who is {n}?'}, {'role': 'assistant', 'content': f'I know {n}.'}])
            out.append([{'role': 'user', 'content': f'Call {n}.'}, {'role': 'assistant', 'content': f'Come, {n}.'}])
        return out

    def lines(txt, k, seed):
        L = [x for x in txt.split('\n') if 8 <= len(x) <= 23 and not x.endswith(':') and x.strip() == x and x[0].isupper()]
        return [L[i] for i in np.random.default_rng(seed).choice(len(L), min(k, len(L)), replace=False)]

    sp = lambda ls: [[{'role': 'user', 'content': 'Speak.'}, {'role': 'assistant', 'content': x}] for x in ls]  # noqa: E731
    return {'credit': 'Invented for this course: question-and-answer pairs on Shakespeare names (36 names for training, 14 held out), '
                      'and "Speak." answered with a short line of tiny-shakespeare.txt (training lines from the first 225,000 characters, '
                      'held-out lines from the last 25,000). Written by docs/reports/post-train-L1-numbers.py.',
            'special': {'<|user|>': 65, '<|assistant|>': 66, '<|end|>': 67},
            'train': nc(names[:36]) + sp(lines(TXT[:225000], 72, 1)), 'heldout': nc(names[36:]) + sp(lines(TXT[225000:], 24, 2))}


# ---------------- route B: template, mask, padding and the SFT loop written out ----------------
def ids_b(conv):
    out = []
    for m in conv:
        out.append(65 if m['role'] == 'user' else 66)
        out.extend('\n !$&\',-.3:;?ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'.index(c) for c in m['content'])
        out.append(67)
    return out


def mask_b(ids):
    """1 on target j (ids[j + 1]) when an assistant marker opened before it and no end id closed in between."""
    m = np.zeros(len(ids) - 1, dtype=int)
    starts = [i for i, t in enumerate(ids) if t == 66]
    for s in starts:
        e = next(i for i in range(s + 1, len(ids)) if ids[i] == 67)
        m[s:e] = 1                      # targets s+1 .. e are inputs s .. e-1
    return m


def lm_tokens(w, ids):
    """-ln p of every target with seq_ops_l4.lm_logits (route B forward)."""
    z = S4.lm_logits(np.asarray(ids[:-1])[None], G.to_model(w), 4).data[0]
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    return -lp[np.arange(len(ids) - 1), np.asarray(ids[1:])]


def run_b(w0, convs, steps, lr, seed=0, B=8):
    names = list(w0)
    Pm = {k: Tensor(v) for k, v in w0.items()}
    M = [np.zeros_like(Pm[k].data) for k in names]
    V = [np.zeros_like(Pm[k].data) for k in names]
    rng = np.random.default_rng(seed)
    losses = []
    for t in range(1, steps + 1):
        ix = rng.integers(0, len(convs), B)
        X = np.full((B, 32), 67)
        Y = np.full((B, 32), 67)
        Mk = np.zeros((B, 32), dtype=int)
        for b, i in enumerate(ix):
            ids = convs[i]
            X[b, :len(ids) - 1], Y[b, :len(ids) - 1], Mk[b, :len(ids) - 1] = ids[:-1], ids[1:], mask_b(ids)
        for k in names:
            Pm[k].zero_grad()
        sel = np.flatnonzero(Mk.reshape(-1))
        loss = cross_entropy(S4.lm_logits(X, G.to_model(Pm), 4).reshape(-1, 68)[sel], Y.reshape(-1)[sel])
        loss.backward()
        new, M, V = adam_step([Pm[k].data for k in names], [Pm[k].grad for k in names], M, V, t, lr)
        for k, a in zip(names, new):
            Pm[k].data = a
        losses.append(loss.item())
    return {k: Pm[k].data for k in names}, losses


CHAT = build_chat()
W = G.read_weights(os.path.join(DATA, 'gpt-w-embed.json'), os.path.join(DATA, 'gpt-w-block0.json'))
W8 = P.resize_embeddings(W, 3, 0)
CT = [ids_b(c) for c in CHAT['train']]
CH = [ids_b(c) for c in CHAT['heldout']]

if '--write' in sys.argv:
    with open(os.path.join(DATA, 'post-train-chat.json'), 'w') as f:
        json.dump(CHAT, f, indent=0, ensure_ascii=True)
    SW, _ = P.sft_train(W8, CT, 1000, 1e-4, B=8, seed=0)
    open(os.path.join(DATA, 'post-train-w-sft-embed.json'), 'w').write(G.weights_json(SW, [k for k in SW if not k.startswith('h0.')]))
    open(os.path.join(DATA, 'post-train-w-sft-block0.json'), 'w').write(G.weights_json(SW, [k for k in SW if k.startswith('h0.')]))
    sys.exit(0)

lv = Level('post-train', 1, coverage='strict')
E = lv.expect
LIT = lv.literal


def F(fid):
    return lv._file(fid)[1]


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


S = G.read_weights(os.path.join(DATA, 'post-train-w-sft-embed.json'), os.path.join(DATA, 'post-train-w-sft-block0.json'))
SHIP = json.load(open(os.path.join(DATA, 'post-train-chat.json')))
lv.claim(SHIP == CHAT, 'post-train-chat.json equals the rebuilt chat set')
lv.claim([P.apply_template(c) for c in SHIP['train']] == CT and [P.apply_template(c) for c in SHIP['heldout']] == CH, 'template: post_ops_l1 equals route B on every conversation')
lv.claim(all(P.loss_mask(c) == mask_b(c).tolist() for c in CT + CH), 'mask: post_ops_l1 equals route B on every conversation')
lv.claim(len(CT) == 144 and len(CH) == 51 and max(len(c) for c in CT + CH) <= 33, '144 training and 51 held-out conversations, each at most 33 ids', covers=[144])
for fn in ('post-train-chat.json', 'post-train-w-sft-embed.json', 'post-train-w-sft-block0.json', 'post_ops_l1.py'):
    lv.claim(os.path.getsize(os.path.join(DATA, fn)) < 262144, f'{fn} under 256 KB')

# ---------------- parameter counts ----------------
NP65 = sum(v.size for v in W.values())
NP68 = sum(v.size for v in W8.values())
lv.claim(NP65 == 18017 and NP68 == 18212 and 18017 + 3 * (32 + 32 + 1) == 18212, 'parameters 18,017 and 18,212 by array sum and by formula', covers=[18017, 18212, 195, 65])
lv.claim(NP68 - 3 * 65 == NP65, 'all 18,017 trained numbers kept')
lv.claim(18212 + 65 == 18277 and 18212 + 32 == 18244 and 18212 + 64 == 18276, 'review: a fourth id, 18,277 (slips 18,244 and 18,276)', covers=[18277, 18244, 18276])
lv.claim(18017 + 96 == 18113 and 18017 + 192 == 18209 and 18017 + 65 == 18082, 'l2 slips 18,113, 18,209, 18,082', covers=[18113, 18209, 18082])
lv.claim(2 * (64 + 64 + 1) == 258 and 2 * 128 == 256 and 2 * 64 == 128 and 64 + 64 + 1 == 129, 'quiz: width 64, two ids, 258', covers=[258, 256, 128, 129])
lv.claim(48 + 48 + 1 == 97 and 4 * 97 == 388 and 4 * 96 == 384, 'problem: width 48, 97 a id, 388 for four', covers=[97, 388, 384, 96])

# ---------------- the shipped run, two routes ----------------
SB, LB = run_b(W8, CT, 1000, 1e-4)
lv.claim(max(float(np.abs(np.asarray(SB[k], '<f4') - S[k]).max()) for k in S) < 1e-4, 'route B retrain matches the shipped float32 weights to 1e-4')
SA, LA = P.sft_train(W8, CT, 20, 1e-4, B=8, seed=0)
lv.claim(np.allclose(LA, run_b(W8, CT, 20, 1e-4)[1], rtol=1e-10), 'post_ops_l1.sft_train equals route B (20 steps)')


def asst(w, convs):
    tot = cnt = 0.0
    for c in convs:
        m = mask_b(c)
        tot += float((m * lm_tokens(w, c)).sum())
        cnt += m.sum()
    return tot / cnt


SH = np.array(G.encode(TXT[225000:230000]))


def eval_b(w, ids):
    n = (len(ids) - 1) // 32
    out = []
    for j in range(n):
        out.extend(lm_tokens(w, ids[j * 32:j * 32 + 33]))
    return float(np.mean(out))


REC = {}
for lr in (3e-4, 1e-4, 3e-5):
    w = W8
    rng = np.random.default_rng(0)
    st = G3.adam_init(w)
    rec = {'train': [P.assistant_loss(w, CT)], 'heldout': [P.assistant_loss(w, CH)], 'shakes': [G3.eval_loss(w, SH)]}
    for s in range(1, 2001):
        ix = rng.integers(0, len(CT), 8)
        loss, w = P.sft_step(w, st, *P.pad_batch([CT[i] for i in ix]), lr)
        if s % 100 == 0:
            rec['train'].append(P.assistant_loss(w, CT))
            rec['heldout'].append(P.assistant_loss(w, CH))
            rec['shakes'].append(G3.eval_loss(w, SH))
    REC[lr] = rec
R3, R4, R5 = REC[3e-4], REC[1e-4], REC[3e-5]
two('held-out at step 1,000 (rate 0.0001): recorded run and route B weights', R4['heldout'][10], asst(SB, CH), 1e-5)
two('Shakespeare at step 1,000: recorded run and route B (own windows)', R4['shakes'][10], eval_b(SB, SH), 1e-5)
two('training-set assistant loss at step 1,000', R4['train'][10], asst(SB, CT), 1e-5)
F4 = F('l4-a-fine-tuning-run')['screens']
for si, k in ((0, 1e-4), (5, 1e-4), (8, 1e-4), (6, 3e-4)):
    sers = {x['id']: x['values'] for x in F4[si]['canvas']['params']['series']}
    lv.claim(all(sers[i] == [round(v, 3) for v in REC[k][i]] for i in sers), f'l4 screens[{si}] curves: rate {k}, to 3 places', covers=[v for i in sers for v in sers[i]])
fr = F4[1]['canvas']['controls'][0]['frames']
for j, k in enumerate((3e-4, 1e-4, 3e-5)):
    lv.claim(all(fr[j]['series'][i]['values'] == [round(v, 3) for v in REC[k][i]] for i in ('train', 'heldout', 'shakes')), f'l4 explore frame {j}: rate {k}')
i3, i4 = int(np.argmin(R3['heldout'])), int(np.argmin(R4['heldout']))
lv.claim(i3 == 3 and 100 * i3 == 300, 'rate 0.0003: held-out low at step 300', covers=[300])
lv.claim(round(R3['heldout'][i3], 2) == 1.68 and round(R3['heldout'][-1], 2) == 2.34 and round(R3['train'][-1], 2) == 0.41 and round(R3['shakes'][-1], 2) == 3.71,
         'rate 0.0003: 1.68, 2.34, 0.41, 3.71', covers=[R3['heldout'][i3], R3['heldout'][-1], R3['train'][-1], R3['shakes'][-1], 0.66, R3['heldout'][-1] - R3['heldout'][i3]])
lv.claim(round(R3['heldout'][-1] - R3['heldout'][i3], 2) == 0.66, 'held-out gap 0.66')
lv.claim(round(R5['shakes'][-1], 2) == 2.06 and R5['heldout'][-1] == min(R5['heldout']), 'rate 0.00003: Shakespeare 2.06, held-out still falling', covers=[R5['shakes'][-1]])
lv.claim(round(R4['shakes'][0], 2) == 1.69 and round(R4['shakes'][10], 2) == 2.20 and round(R4['train'][0], 2) == 3.38 and round(R4['train'][10], 2) == 1.14
         and round(R4['heldout'][0], 2) == 3.35 and round(R4['heldout'][10], 2) == 1.69, 'shipped run: 1.69 to 2.20, 3.38 to 1.14, 3.35 to 1.69',
         covers=[R4['shakes'][0], R4['shakes'][10], R4['train'][0], R4['train'][10], R4['heldout'][0], R4['heldout'][10]])
lv.claim(all(s == 100 * i for i, s in enumerate(F4[0]['canvas']['params']['xValues'])) and len(F4[0]['canvas']['params']['xValues']) == 21, 'steps 0 to 2,000 every 100', covers=[2000, 1000, 100])
lv.claim(5000 * 16 * 32 == 2560000 and 16 * 32 == 512 and 5000 * 16 == 80000, 'pretraining 2,560,000 characters (slips 512 and 80,000)', covers=[2560000, 512, 80000])
lv.claim(len(TXT[:225000]) == 225000 and round(2560000 / 225000) == 11, 'pretraining drew the 225,000-character training text about 11 times (2,560,000 / 225,000 = 11.4)', covers=[225000, 11])
NA = int(sum(mask_b(c).sum() for c in CT))
lv.claim(NA == sum(sum(P.loss_mask(c)) for c in CT) == 2306 and round(2560000 / NA) == 1110, '2,306 assistant targets; about 1,110 characters each', covers=[2306, 1110])

# ---------------- l1 ----------------
L1 = F('l1-base-or-assistant')['screens']
PROMPT = 'QUESTION: what is thy name?\n'
lv.claim(L1[0]['canvas']['params']['lines'] == G.sample_text(W, PROMPT, 60, seed=3).split('\n'), 'hook: the seed 3 sample of 60 characters')


def sm(z):
    e = np.exp(z - z.max())
    return e / e.sum()


frames = L1[1]['canvas']['controls'][0]['frames']
vals = []
for j, p in enumerate((PROMPT, 'Who art thou?\n', 'Tell me thy name.\n')):
    qa = sm(G.forward_logits(W, np.array(G.encode(p)))[-1])
    qb = sm(S4.lm_logits(np.array(G.encode(p))[None], G.to_model(W), 4).data[0, -1])
    ok = all(abs(frames[j]['values'][{'\n': 'new line'}.get(c, c)] - round(qa[G.encode(c)[0]], 4)) < 1e-12 and abs(qa[G.encode(c)[0]] - qb[G.encode(c)[0]]) < 1e-12 for c in '\nWAHT')
    lv.claim(ok, f'l1 explore frame {j}: next-character chances by both forward passes', covers=list(frames[j]['values'].values()))
    vals.append(qa[0])
lv.claim(0.76 <= min(vals) and max(vals) <= 0.80 and round(min(vals), 2) == 0.76 and round(max(vals), 2) == 0.80, 'new line between 0.76 and 0.80', covers=[0.76, 0.80, 0.8])
lv.claim(all(sum(v for c, v in f['values'].items() if c != 'new line') < 0.1 for f in frames), 'capitals shown together under a tenth', covers=[0.1])
# l1 s1 option 'name' (audit r2 finding 1): the four capitals shown take under a tenth, all 26 about a fifth
CAPS = [c for c in G.VOCAB if c.isupper()]
caps26 = []
for p in (PROMPT, 'Who art thou?\n', 'Tell me thy name.\n'):
    qa = sm(G.forward_logits(W, np.array(G.encode(p)))[-1])
    qb = sm(S4.lm_logits(np.array(G.encode(p))[None], G.to_model(W), 4).data[0, -1])
    sa, sb = sum(qa[G.encode(c)[0]] for c in CAPS), sum(qb[G.encode(c)[0]] for c in CAPS)
    lv.claim(abs(sa - sb) < 1e-12 and sum(qa[G.encode(c)[0]] for c in 'WAHT') < 0.1, f'l1 explore {p!r}: four shown capitals {sum(qa[G.encode(c)[0]] for c in "WAHT"):.4f}, all 26 {sa:.4f} (two forward passes)')
    caps26.append(sa)
lv.claim(len(CAPS) == 26 and all(round(s, 1) == 0.2 for s in caps26), f'all 26 capitals take about a fifth: {[round(s, 4) for s in caps26]}', covers=[26])


def greedy_b(w, conv, n=30):
    ids = ids_b(conv) + [66]
    out = []
    for _ in range(n):
        t = int(np.argmax(S4.lm_logits(np.array(ids[-32:])[None], G.to_model(w), 4).data[0, -1]))
        if t == 67:
            break
        out.append(t)
        ids.append(t)
    return out


def rep(q, w=S):
    a = P.render(P.reply(w, [{'role': 'user', 'content': q}]))
    b = P.render(greedy_b(w, [{'role': 'user', 'content': q}]))
    lv.claim(a == b, f'greedy reply to {q!r}: post_ops_l1 equals route B ({a!r})')
    return a


for si in (6, 7):
    for row in L1[si]['canvas']['params']['rows']:
        lv.claim(row[1] == rep(row[0]), f'l1 screens[{si}]: reply to {row[0]!r}')
lv.claim('Pistol' not in str(CHAT['train']) and sum('Romeo' in str(c) for c in CHAT['train']) == 2, 'Pistol held out; Romeo in two training conversations')
lv.claim(sum(1 for c in CHAT['heldout'] if c[0]['content'].startswith('Who is')) == 14, '14 held-out names', covers=[14])

# ---------------- l2 ----------------
L2 = F('l2-the-chat-format')['screens']
CONV = [{'role': 'user', 'content': 'Who is Romeo?'}, {'role': 'assistant', 'content': 'I know Romeo.'}]
lv.claim(L2[0]['canvas']['params']['cells'] == ids_b(CONV)[:15] and len(ids_b(CONV)) == 30 == 2 * 15, 'l2 hook: 15 ids for the user turn, 30 in all (slips 26, 29, 28)', covers=[30, 26, 29, 28, 15])
C2 = [{'role': 'user', 'content': 'Speak.'}, {'role': 'assistant', 'content': 'The lamb.'}, {'role': 'user', 'content': 'Call Lear.'}, {'role': 'assistant', 'content': 'Come, Lear.'}]
lv.claim(len(ids_b(C2)) == 44 == 36 + 8 and 6 + 9 + 10 + 11 == 36, 'two exchanges: 44 ids (slips 36, 40)', covers=[44, 36, 40, 33])
for q, a, n in (('Hello.', 'Good day.', 19), ('Speak.', 'Good morrow.', 22)):
    lv.claim(len(ids_b([{'role': 'user', 'content': q}, {'role': 'assistant', 'content': a}])) == n, f'{q} / {a}: {n} ids', covers=[n, n - 2, len(q) + len(a)])
nomark, textm = L2[5]['canvas']['params']['rows'], L2[6]['canvas']['params']['lines'][0]


def raw_b(w, ids, k=25):
    ids, out = list(ids), []
    for _ in range(k):
        t = int(np.argmax(G.forward_logits(w, np.array(ids[-32:]))[-1]))
        ids.append(t)
        out.append(t)
    return P.render(out)


lv.claim(nomark[1][1] == raw_b(S, ids_b(CONV[:1])) and nomark[0][1] == rep('Who is Romeo?') + '<|end|>', 'l2 mismatch screen: both greedy outputs')
lv.claim(textm == raw_b(S, G.encode('USER:Who is Romeo?\nASSISTANT:')).replace('\n', '\\n'), 'l2 trap: text-marker output')
two('plain-text loss before resizing (5,000 held-out characters)', G3.eval_loss(W, SH), eval_b(W, SH), 1e-9)
two('plain-text loss after resizing', G3.eval_loss(W8, SH), eval_b(W8, SH), 1e-9)
lv.claim(round(G3.eval_loss(W, SH), 4) == 1.6898 and round(G3.eval_loss(W8, SH), 4) == 1.6922, 'resizing moved 1.6898 to 1.6922', covers=[1.6898, 1.6922])
lv.claim(np.allclose(W8['wte'][65:], np.random.default_rng(0).standard_normal((3, 32)) * 0.02), 'new rows drawn first with sd 0.02', covers=[0.02])

# ---------------- l3 ----------------
L3 = F('l3-loss-masking')['screens']
C20 = [{'role': 'user', 'content': 'Thy name?'}, {'role': 'assistant', 'content': 'Juliet.'}]
I20 = ids_b(C20)
M20 = mask_b(I20)
TLa = P.token_losses(S, I20)
TLb = lm_tokens(S, I20)
lv.claim(np.allclose(TLa, TLb, rtol=1e-10) and len(I20) == 20 and M20.sum() == 8, '20 ids, 19 targets, 8 marked; per-token losses by both forward passes', covers=[20, 19, 8, 11])
A8 = [round(float(TLa[k]), 3) for k in range(19) if M20[k]]
lv.claim(L3[2]['canvas']['params']['rows'][0][1:] == [f'{x:.3f}' for x in A8], 'l3 the 8 marked losses', covers=A8)
lv.claim(abs(sum(A8) - 16.4) < 1e-9 and abs(16.4 / 8 - 2.05) < 1e-12, 'rounded sum 16.4, mean 2.05', covers=[16.4, 2.05])
lv.claim(round(16.4 / 19, 4) == 0.8632 and round(16.4 / 20, 2) == 0.82, 'slips 16.4/19 = 0.8632, 16.4/20 = 0.82', covers=[16.4 / 19, 0.82, 0.86])
_cells = L3[4]['canvas']['params']['cells']
_mk = [int(x) for x in M20]
_ptr = {q['id']: q['at'] for q in L3[4]['canvas']['state']['pointers']}
lv.claim(len(_cells) == 20 and I20.index(66) == 11 and I20[10] == 67 and _cells[10] == 'END' and _cells[11] == 'ASST' and _cells[12] == 'J'
         and _mk[10] == 0 and _mk[11] == 1 and _mk.index(1) == 11 and _ptr == {'k': 11, 'k1': 12},
         'l3 shift by one: ASST is input 11 (END is 10), mask entry 11 is the first 1 (its target J), pointers at 11 and 12', covers=[10, 11, 12])
ML = float((M20 * TLb).sum() / M20.sum())
UL = float(TLb.mean())
two('masked loss of the 20-id conversation', P.masked_loss(S, I20, M20), ML, 1e-10, covers=[ML])
two('unmasked mean', float(np.mean(TLa)), UL, 1e-10, covers=[UL])
lv.claim(L3[3]['canvas']['params']['rows'][0][1:] == [f'{TLa[k]:.3f}' for k in range(11)], 'l3 unmarked losses on the masked-against-unmasked screen', covers=[float(TLa[k]) for k in range(11)])
lv.claim(round(ML, 2) == 2.05 and round(UL, 2) == 2.44, 'rounded 2.05 and 2.44', covers=[2.44])
LIT('1.20', why='a given score of a second, invented conversation in the trap')
H1 = CH[0]
h1 = float((mask_b(H1) * lm_tokens(S, H1)).sum() / mask_b(H1).sum())
two('held-out row 1 masked loss', P.masked_loss(S, H1, P.loss_mask(H1)), h1, 1e-10, covers=[h1, int(mask_b(H1).sum())])
lv.claim(round(3.0 / 4, 2) == 0.75 and round(3.0 / 13, 4) == 0.2308 and abs(1.2 + 0.4 + 0.8 + 0.6 - 3.0) < 1e-12, 'quiz: 0.75 (slip 3/13)', covers=[0.75, 3.0 / 13, 3.0, 1.2, 0.4, 0.8, 0.6])

# ---------------- l4 ----------------
X8, Y8, M8 = P.pad_batch(CT[:8])
st = G3.adam_init(W8)
L0, W1 = P.sft_step(W8, st, X8, Y8, M8, 1e-3)
Pm = {k: Tensor(v) for k, v in W8.items()}
sel = np.flatnonzero(np.concatenate([np.pad(mask_b(c), (0, 32 - len(c) + 1)) for c in CT[:8]]))
lb0 = cross_entropy(S4.lm_logits(X8, G.to_model(Pm), 4).reshape(-1, 68)[sel], Y8.reshape(-1)[sel]).item()
two('l4 one step: loss before', L0, lb0, 1e-12, covers=[L0])
L1v = P.sft_loss_and_grads(W1, X8, Y8, M8)[0]
two('l4 one step: loss after (module) and the masked mean of route B tokens', L1v,
    float(sum((mask_b(c) * lm_tokens(W1, c)).sum() for c in CT[:8]) / sum(mask_b(c).sum() for c in CT[:8])), 1e-10, covers=[L1v])
lv.claim(int(M8.sum()) == 108 == sum(int(mask_b(c).sum()) for c in CT[:8]), '108 marked targets in B8', covers=[108])
g = 1e-4
ad = adam_step([np.array([0.0])], [np.array([g])], [np.zeros(1)], [np.zeros(1)], 1, 1e-3)[0][0][0]
lv.claim(abs(abs(ad) - 1e-3 * g / (g + 1e-8)) < 1e-15 and round(abs(ad), 5) == 0.001 and abs(0.001 * 0.0001 - 1e-7) < 1e-20, 'Adam first step 0.001 for g = 0.0001 (slip 1e-7)',
         covers=[0.001, 0.0001, 0.00010001, 1e-7])
lv.claim(round(g / (g + 1e-8), 4) == 0.9999 and round(0.5 / (0.5 + 1e-8), 4) == 1.0 and abs(1e-8 / (2e-8) - 0.5) < 1e-12, 'ratio table 1.0000, 0.9999, 0.5', covers=[0.9999, 1.0, 0.5])
FG = G3.eval_loss(S, SH) - G3.eval_loss(W8, SH)
two('forgetting of the shipped model', FG, eval_b(S, SH) - eval_b(W8, SH), 1e-9, covers=[FG])
lv.claim(round(FG, 2) == 0.51 and round(2.20 - 1.69, 2) == 0.51, 'forgetting 0.51 (quiz from 1.69 and 2.20)', covers=[0.51, 1.69, 2.20])
r60 = [P.assistant_loss(P.sft_train(W8, CT, 60, 1e-3, B=8, seed=sd)[0], CH) for sd in (0, 1)]
lv.claim(all(round(x, 2) == 1.78 for x in r60) and max(r60) < 2.1 - 0.3, f'60 steps at 0.001: {r60}, under the 2.1 threshold with a margin', covers=r60 + [2.1, 1.78])
lv.claim(round(R4['heldout'][0], 2) == 3.35, '3.35 at the start', covers=[3.35])
for k in ('Who is Kent?', 'Call Kent.'):
    lv.claim(P.render(P.reply(W8, [{'role': 'user', 'content': k}], 20)).strip().replace('\n', ' / ') in [r[1] for r in F4[4]['canvas']['params']['rows']], f'before-SFT reply to {k}')
    lv.claim(rep(k).replace('\n', ' / ') + '<|end|>' in [r[2] for r in F4[4]['canvas']['params']['rows']], f'after-SFT reply to {k}')
lv.claim(P.render(P.reply(W8, [{'role': 'user', 'content': 'Who is Romeo?'}], 20)) == ' the the the the the', 'before-SFT reply to Romeo: "the" five times')

# ---------------- review, homework, problems ----------------
lv.claim(round(35.0 / 17, 4) == 2.0588 and round(5.0 / 17, 4) == 0.2941 and abs(2.0 + 0.5 + 0.25 + 0.75 + 1.5 - 5.0) < 1e-12, 'review mean 1.00 (slips 35/17, 5/17)',
         covers=[1.0, 35.0 / 17, 5.0 / 17, 5.0, 30.0, 2.0, 0.25, 0.75, 1.5, 17, 5000, 64, 25])
lv.claim(len('Come, Lear.') + 1 == 12, 'review: mask sum 12 (slips 11, 13)', covers=[12, 11, 13])
ad2 = adam_step([np.array([0.2])], [np.array([-0.5])], [np.zeros(1)], [np.zeros(1)], 1, 1e-3)[0][0][0]
lv.claim(round(ad2, 4) == 0.201 and round(0.2 + 0.001 * 0.5, 4) == 0.2005 and round(0.2 - 0.001, 4) == 0.199 and len({round(ad2, 4), 0.2005, 0.199}) == 3,
         'review Adam at rate 0.001: 0.2010 (slips 0.2005, 0.1990, all distinct at 4 places)', covers=[0.201, 0.2010, 0.2005, 0.199, 0.1990, 0.2, 0.001])
lv.claim(round((1.64 + 2.07) / 2, 4) == 1.855 and round((1.64 + 2.07) / 3, 4) == 1.2367 and round((1.64 * 15 + 2.07 * 19) / 34, 4) == 1.8803, 'homework batch 1.855 (slips 1.2367, 1.8803)',
         covers=[1.855, (1.64 + 2.07) / 3, (1.64 * 15 + 2.07 * 19) / 34, 1.64, 2.07])
lv.claim(round(h1, 2) == 1.64 and round(float((mask_b(CH[30]) * lm_tokens(S, CH[30])).sum() / mask_b(CH[30]).sum()), 2) == 2.07 and int(mask_b(CH[30]).sum()) == 19,
         'homework batch rows are held-out rows 1 and 31 of the shipped model (1.64 over 15, 2.07 over 19)')
lv.claim(len(ids_b([{'role': 'user', 'content': 'Who is Kent?'}, {'role': 'assistant', 'content': 'I know Kent.'}])) == 28 and mask_b(ids_b([{'role': 'user', 'content': 'Who is Kent?'}, {'role': 'assistant', 'content': 'I know Kent.'}])).sum() == 13,
         'problem 1: 28 ids, 13 marked (slips 24, 26, 14, 12)', covers=[28, 13, 24, 26, 27])
lv.claim(round(9.1 / 13, 2) == 0.7 and round(39.9 / 27, 4) == 1.4778 and round(9.1 / 27, 4) == 0.337 and round(39.9 / 28, 4) == 1.425 and abs(9.1 + 30.8 - 39.9) < 1e-12,
         'problem 1: 0.70, 1.48 (slips 1.4778, 0.337, 1.425)', covers=[0.7, 0.70, 39.9 / 27, 1.48, 9.1 / 27, 39.9 / 28, 9.1, 30.8, 39.9])
lv.claim(round(1.87 - 1.52, 2) == 0.35, 'problem 2: forgetting 0.35', covers=[0.35, 1.87, 1.52])
lv.claim(round(4.2 / 6, 2) == 0.7 and round((0.7 + 0.9) / 2, 2) == 0.8 and round(1.6 / 3, 4) == 0.5333 and round(13.2 / 16, 3) == 0.825 and 9.0 / 10 == 0.9,
         'problem 3: 0.70, 0.80, 0.825 (slip 0.5333)', covers=[4.2, 0.70, 0.9, 0.90, 0.8, 0.80, 1.6 / 3, 13.2, 0.825, 9.0])
LIT('13,000', why='InstructGPT SFT set of about 13,000 prompts (Ouyang et al. 2022), cited')
LIT('300 billion', why='GPT-3 pretraining tokens (Brown et al. 2020), cited')
LIT('1,000', why='LIMA fine-tuned on 1,000 examples (Zhou et al. 2023), cited; also a step count checked above')
LIT('500', why='the size of the team\'s note set in the long-form scenario')
LIT('150', why='a suggested answer length')
LIT('250', why='a suggested answer length')
LIT('0.0003', why='a learning rate the runs were made with')
LIT('0.00003', why='a learning rate the runs were made with')
LIT('10^{-8}', why="Adam's epsilon, a constant of nt_ops_l1.adam_step")
LIT('10^{-6}', why='a test tolerance')
LIT('0.02²', why='the initial spread of new rows, a choice of resize_embeddings')


# ---------------- code widgets ----------------
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, dict) and isinstance(yv, dict):
            return set(x) == set(yv) and all(cl(x[k], yv[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(cl(p, q) for p, q in zip(x, yv))
        try:
            rt, at = (tol if tol else (1e-9, 1e-12))
            fx, fy = float(x), float(yv)
            if math.isnan(fx) and math.isnan(fy):
                return True
            return math.isclose(fx, fy, rel_tol=rt, abs_tol=at) or fx == fy
        except Exception:
            return x == yv

    def same(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, dict) and isinstance(yv, dict):
            return set(x) == set(yv) and all(same(x[k], yv[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(same(p, q) for p, q in zip(x, yv))
        return bool(x == yv)
    return cl(a, ex) if cmp == 'isclose' else same(a, ex)


MODS = ('autograd', 'seq_ops_l2', 'seq_ops_l3', 'seq_ops_l4', 'nt_ops_l1', 'nt_ops_l2', 'gpt_ops_l2', 'gpt_ops_l3', 'post_ops_l1')


def purge():
    for m in [m for m in sys.modules if m in MODS]:
        sys.modules.pop(m)


def first_fail(w, src):
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    try:
        for k, v in (w.get('data') or {}).items():
            shutil.copy(os.path.join(APP, v), os.path.join(dd, k))
        sys.path.insert(0, dd)
        purge()
        ns = {'__name__': '__zq__', '__learner_source__': src}
        try:
            with np.errstate(all='ignore'):
                exec(ZQ_LIB, ns)
                exec((w.get('prelude') or '') + '\n', ns)
                exec(src, ns)
        except Exception:
            return -1
        for i, c in enumerate(w['tests']):
            try:
                with np.errstate(all='ignore'):
                    if c.get('setup'):
                        exec(c['setup'], ns)
                    if c.get('compare') == 'raises':
                        try:
                            eval(c['call'], ns)
                            ok = False
                        except Exception as e:
                            ok = any(k.__name__ == c['expect'] for k in type(e).__mro__)
                    else:
                        t = c.get('tol')
                        ok = judge(eval(c['call'], ns), eval(c['expect'], ns), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        sys.path.remove(dd)
        shutil.rmtree(dd, ignore_errors=True)
        purge()
        sys.path.insert(0, DATA)


nw = nm = 0
for fid, doc in lv.files.items():
    units = [(f'screens[{i}]', u) for i, u in enumerate(doc.get('screens', []))] + [(f'items[{i}]', u) for i, u in enumerate(doc.get('items', []))]
    for path, u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {path}'
        for k, v in (w.get('data') or {}).items():
            if k.endswith('.py'):
                lv.claim(open(os.path.join(APP, v), 'rb').read() == open(os.path.join(DATA, k), 'rb').read(), f'{lab}: ships {k} byte-identical')
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''))
print(f'code widgets {nw}, mutants {nm}')
lv.check_wrongs()
lv.check_slips()
lv.report()
