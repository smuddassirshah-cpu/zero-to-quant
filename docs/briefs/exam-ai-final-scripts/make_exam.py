"""Route A for the AI strand final (app/content/exams/mock-ai-final.json): floats and closed forms.

Writes the exam file. check_numbers.py is route B and recomputes every stated number another way (Fractions, loops,
a second implementation of each code item). Run from the repo root: python3 docs/briefs/exam-ai-final-scripts/make_exam.py
Code items are built in code_items.py (imported here); their expected values come from the solutions run here.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import code_items as CI  # noqa: E402

OUT = os.path.join(HERE, '..', '..', '..', 'app', 'content', 'exams', 'mock-ai-final.json')
LN2 = math.log(2)


def r4(x):
    return round(x + 0.0, 4)


def num(answer, tol, label, wrong=(), placeholder='a number'):
    return {'kind': 'numeric', 'answer': answer, 'tol': {'abs': tol}, 'placeholder': placeholder, 'label': label,
            'wrong': [{'id': i, 'value': v, 'tol': {'abs': t if t is not None else tol}} for i, v, t in
                      [(w[0], w[1], w[2] if len(w) > 2 else None) for w in wrong]]}


def choice(options, shuffle=True):
    w = {'kind': 'choice', 'layout': 'stack', 'options': options}
    if shuffle:
        w['shuffle'] = True
    return w


def opt(i, text, why=None, correct=False):
    o = {'id': i, 'text': text}
    if correct:
        o['correct'] = True
    else:
        o['why'] = why
    return o


def fb(correct, generic, by=None):
    f = {'correct': correct, 'generic': generic}
    if by:
        f['byKey'] = by
    return f


def item(iid, d, skills, pace, title, prose, question, widget=None, parts=None, feedback=None, explain=None, tags=None):
    it = {'id': iid, 'difficulty': d, 'skills': skills}
    if tags:
        it['tags'] = tags
    it.update({'pace': pace, 'title': title, 'prose': prose, 'question': question})
    if widget is not None:
        it['widget'] = widget
    if parts is not None:
        it['parts'] = parts
    if feedback is not None:
        it['feedback'] = feedback
    it['explain'] = {'text': explain}
    return it


def part(question, widget, feedback):
    return {'question': question, 'widget': widget, 'feedback': feedback}


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def H(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)


# ======================================================================= Paper A: foundations (0.8, 1.12)
A = []

# A1 exactly one of three, from two threshold neurons
A.append(item(
    'f-one-of-three', 3, ['ab-neuron', 'bp-networks'], 150, 'Exactly one of three',
    'Threshold neurons read three inputs $x_1, x_2, x_3$, each 0 or 1. A neuron outputs 1 when its weighted sum is above 0, and 0 otherwise. '
    'Hidden neuron $h_1$ sums $x_1 + x_2 + x_3 - 0.5$ and hidden neuron $h_2$ sums $x_1 + x_2 + x_3 - 1.5$. The output neuron sums $a h_1 + b h_2 + c$.',
    'Which weights make the output 1 exactly when one of the three inputs is 1?',
    widget=choice([
        opt('one', '$a = 1$, $b = -2$, $c = -0.5$', correct=True),
        opt('any', '$a = 1$, $b = 0$, $c = -0.5$', 'With $b = 0$ the output copies $h_1$: it fires whenever at least one input is 1.'),
        opt('two', '$a = 0$, $b = 1$, $c = -0.5$', 'With $a = 0$ the output copies $h_2$: it fires when at least two inputs are 1.'),
        opt('none', '$a = -1$, $b = 0$, $c = 0.5$', 'This fires only when every input is 0, where the sum is 0.5.'),
    ]),
    feedback=fb('$h_1$ fires on at least one input and $h_2$ on at least two. With one input on the sum is 0.5; with two or three it is $1 - 2 - 0.5 = -1.5$.',
                'Work out $h_1$ and $h_2$ for 0, 1, 2 and 3 inputs on, then try each set of weights.'),
    explain='The hidden layer counts past two thresholds, and the output keeps the band between them. One threshold neuron cannot keep a band, just as it cannot compute XOR.'))

# A2 calibrating a classifier by temperature
p = [0.8, 0.15, 0.05]
rt = [math.sqrt(x) for x in p]
pt = [x / sum(rt) for x in rt]
sq = [x * x for x in p]
psq = [x / sum(sq) for x in sq]
H0, H1 = H(p), H(pt)
A.append(item(
    'f-calibrate-digits', 3, ['ab-language', 'if-surprise', 'if-cross'], 240, 'Cooling the other way',
    'A digit classifier is overconfident. For one image it gives classes 7, 1 and 9 the chances 0.8, 0.15 and 0.05. '
    'It is recalibrated at temperature $T = 2$: each chance is raised to the power $1/T$, and the results are rescaled to add to 1.',
    'Measure what the warmer temperature does.',
    parts=[
        part('What chance does class 7 get after recalibration? Give 4 decimal places.',
             num(r4(pt[0]), 0.0005, 'Chance', [('square', r4(psq[0])), ('norescale', r4(rt[0]))]),
             fb(f'The square roots are {rt[0]:.4f}, {rt[1]:.4f} and {rt[2]:.4f}, adding to {sum(rt):.4f}. So class 7 gets {pt[0]:.4f}.',
                'Take the square root of each chance, then divide by their total.',
                {'square': 'That raises the chances to the power $T = 2$. The power is $1/T = 0.5$, a square root.',
                 'norescale': 'Rescale: the square roots add to more than 1.'})),
        part('What is the entropy of the recalibrated chances, in bits? Give 4 decimal places.',
             num(r4(H1), 0.0005, 'Bits', [('before', r4(H0)), ('nats', r4(H1 * LN2))]),
             fb(f'The new chances are {pt[0]:.4f}, {pt[1]:.4f} and {pt[2]:.4f}, with entropy {H1:.4f} bits; before it was {H0:.4f}.',
                'Add $-p\\log_2 p$ over the three recalibrated chances.',
                {'before': 'That is the entropy before recalibration. Use the new chances.',
                 'nats': 'That is in nats. Use $\\log_2$ for bits.'})),
        part('The image was really a 1. What is the loss on it after recalibration, $-\\log_2$ of its chance, in bits? Give 4 decimal places.',
             num(r4(-math.log2(pt[1])), 0.0005, 'Bits', [('old', r4(-math.log2(p[1]))), ('seven', r4(-math.log2(pt[0])))]),
             fb(f'$-\\log_2 {pt[1]:.4f} = {-math.log2(pt[1]):.4f}$ bits, down from $-\\log_2 0.15 = {-math.log2(0.15):.4f}$.',
                'Take $-\\log_2$ of the recalibrated chance of class 1.',
                {'old': 'That uses the old chance, 0.15. Use the recalibrated one.',
                 'seven': 'That scores class 7. The image was a 1.'})),
    ],
    explain=f'A temperature above 1 flattens the chances: the entropy rises from {H0:.4f} to {H1:.4f} bits. '
            'An overconfident model pays heavily on its mistakes, and warming it cuts that cost.'))

# A3 smoothed pairs of price moves
A_words = ['UDD', 'UD', 'DUU']
sym = ['U', 'D', '.']
cnt = {(x, y): 0 for x in sym for y in sym}
for w_ in A_words:
    s = '.' + w_ + '.'
    for x, y in zip(s, s[1:]):
        cnt[(x, y)] += 1


def P_add1(x, y):
    tot = sum(cnt[(x, z)] for z in sym)
    return (cnt[(x, y)] + 1) / (tot + 3)


pu_d = P_add1('D', 'U')
hs = '.DDU.'
pairs = list(zip(hs, hs[1:]))
bits = [-math.log2(P_add1(x, y)) for x, y in pairs]
mean_bits = sum(bits) / 4
ppl = 2 ** mean_bits
A.append(item(
    'f-move-pairs', 4, ['mk-bigram', 'mk-loss', 'if-likelihood'], 300, 'Pairs of price moves',
    'A model of a share\'s weekly pattern reads each week as up days `U` and down days `D`, with the mark `.` at both ends. '
    'It learns from three short weeks: `UDD`, `UD` and `DUU`. So `UD` gives the pairs `.U`, `UD` and `D.`. '
    'Counts get add-one smoothing: a pair\'s count plus 1, over its row\'s total plus 3.',
    'Fit the model, then score a new week.',
    parts=[
        part('What is the smoothed chance that `U` follows `D`? Give 4 decimal places.',
             num(r4(pu_d), 0.0005, 'Chance', [('raw', 0.25), ('plusone', 0.4)]),
             fb(f'After `D` come `D` once, `U` once and `.` twice: 4 in all. So $(1 + 1)/(4 + 3) = {pu_d:.4f}$.',
                'Count every pair that starts with `D`, across all three weeks.',
                {'raw': 'That is $1/4$ with no smoothing. Add 1 to the count and 3 to the total.',
                 'plusone': 'Add 3 to the total, one for each symbol that could follow, not 1.'})),
        part('Score the new week `DDU`, which gives four pairs. What is its mean loss per pair, in bits? Give 4 decimal places.',
             num(r4(mean_bits), 0.0005, 'Bits per pair', [('nats', r4(mean_bits * LN2)), ('sum', r4(sum(bits)))]),
             fb(f'The chances are $\\tfrac13$, $\\tfrac27$, $\\tfrac27$ and $\\tfrac27$, costing {bits[0]:.4f}, then {bits[1]:.4f} three times. The mean is {mean_bits:.4f}.',
                'Find the four smoothed chances, take $-\\log_2$ of each, then the mean.',
                {'nats': 'That is in nats. Use $\\log_2$ for bits.',
                 'sum': 'That is the total over the four pairs. Divide by 4 for the mean.'})),
        part('What is the perplexity per pair? Give 3 decimal places.',
             num(round(ppl, 3), 0.002, 'Perplexity', [('e', round(math.e ** mean_bits, 3))]),
             fb(f'$2^{{{mean_bits:.5f}}} = {ppl:.3f}$.',
                'Perplexity is 2 to the power of the loss in bits.',
                {'e': 'The loss is in bits, so raise 2 to it, not $e$.'})),
    ],
    explain=f'A perplexity of {ppl:.3f} is worse than a blind guess among the 3 symbols: `DDU` is unlike the training weeks. '
            'Three weeks are far too few to learn a pattern, and smoothing only keeps the loss finite.'))

# A4 two tanh layers, a gradient and a check
w1, w2, x_, y_ = 0.5, 1.2, 1.0, -0.5
a_ = math.tanh(w1 * x_)
o_ = math.tanh(w2 * a_)
g_ = 2 * (o_ - y_) * (1 - o_ * o_) * w2 * (1 - a_ * a_) * x_
g_bug = 2 * (o_ - y_) * (1 - o_ * o_) * w2 * x_
rel = abs(g_ - g_bug) / max(abs(g_), abs(g_bug))
rel_small = abs(g_ - g_bug) / min(abs(g_), abs(g_bug))
A.append(item(
    'f-two-tanh', 4, ['bp-chain', 'bp-check'], 300, 'Two layers deep',
    'A two-layer chain computes $a = \\tanh(w_1 x)$, then $o = \\tanh(w_2 a)$, with loss $L = (o - y)^2$. '
    'Here $w_1 = 0.5$, $w_2 = 1.2$, $x = 1$ and $y = -0.5$.',
    'Backpropagate to the first weight, then check a buggy backward pass.',
    parts=[
        part('What is $\\partial L/\\partial w_1$? Give 4 decimal places.',
             num(r4(g_), 0.0005, '∂L/∂w₁', [('noinner', r4(g_bug)), ('now2', r4(g_ / w2)), ('notwo', r4(g_ / 2))]),
             fb(f'$a = {a_:.5f}$ and $o = {o_:.5f}$. Then $2(o - y)(1 - o^2)\\,w_2\\,(1 - a^2)\\,x = {g_:.4f}$.',
                'Chain five local derivatives: $2(o - y)$, $1 - o^2$, $w_2$, $1 - a^2$ and $x$.',
                {'noinner': 'That leaves out the first layer\'s $\\tanh$ derivative, $1 - a^2$.',
                 'now2': 'The path from $a$ to $o$ passes through $w_2$: multiply by $w_2 = 1.2$.',
                 'notwo': 'The derivative of a square brings down a 2.'})),
        part('A buggy backward pass leaves out the factor $1 - a^2$. The central difference agrees with the true gradient. '
             'What is the relative error $|g - \\hat g|/\\max(|g|, |\\hat g|)$ between the buggy gradient and the central difference? Give 4 decimal places.',
             num(r4(rel), 0.0005, 'Relative error', [('min', r4(rel_small)), ('abs', r4(abs(g_ - g_bug)))]),
             fb(f'The buggy gradient is {g_bug:.4f}. The gap ${g_bug:.4f} - {g_:.4f} = {abs(g_ - g_bug):.4f}$, over the larger size {g_bug:.4f}, is {rel:.4f}.',
                'Divide the gap between the two gradients by the larger of their sizes.',
                {'min': 'Divide by the larger size, $\\max(|g|, |\\hat g|)$, not the smaller.',
                 'abs': 'That is the absolute gap. Divide it by the larger size.'})),
    ],
    explain=f'The buggy gradient is the true one divided by $1 - a^2$, so its relative error is exactly $a^2 = {a_ * a_:.4f}$. '
            'Each layer adds a local derivative to the chain, and dropping any one of them shows up at once in a check.'))

# A5 a model scored on text unlike its training text
pp = [0.5, 0.3, 0.2]
qq = [0.25, 0.25, 0.5]
CE = sum(a * -math.log2(b) for a, b in zip(pp, qq))
Hp = H(pp)
KL = CE - Hp
KLr = sum(b * math.log2(b / a) for a, b in zip(pp, qq))
CEr = sum(b * -math.log2(a) for a, b in zip(pp, qq))
A.append(item(
    'f-shifted-text', 3, ['if-cross', 'if-codes', 'mk-loss'], 210, 'Trained on prose, scored on prices',
    'A tiny model trained on prose predicts each next symbol is a digit, a space or a letter with chances 0.25, 0.25 and 0.5. '
    'It is scored on a price feed, where digits, spaces and letters really occur with frequencies 0.5, 0.3 and 0.2.',
    'Score the model on the feed.',
    parts=[
        part('What is its loss on the feed, in bits per symbol? Give 4 decimal places.',
             num(r4(CE), 0.0005, 'Bits', [('entropy', r4(Hp)), ('swap', r4(CEr))]),
             fb(f'$0.5 \\log_2 4 + 0.3 \\log_2 4 + 0.2 \\log_2 2 = 1 + 0.6 + 0.2 = {CE:.1f}$ bits.',
                'Weight each symbol\'s cost $-\\log_2 q$ by how often it occurs in the feed.',
                {'entropy': 'That is the entropy of the feed, the best any model can do. This model learned prose.',
                 'swap': 'You weighted by the model\'s chances. Weight by the feed\'s frequencies, 0.5, 0.3 and 0.2.'})),
        part('How many bits per symbol does it lose to the best model of the feed, $D_{\\mathrm{KL}}(p \\,\\|\\, q)$? Give 4 decimal places.',
             num(r4(KL), 0.0005, 'Bits', [('reverse', r4(KLr))]),
             fb(f'The feed\'s entropy is {Hp:.4f} bits, so the loss above the best is ${CE:.1f} - {Hp:.4f} = {KL:.4f}$.',
                'Subtract the entropy of the feed from the model\'s loss.',
                {'reverse': 'That is $D_{\\mathrm{KL}}(q \\,\\|\\, p)$. The excess loss weights by the feed\'s frequencies $p$.'})),
    ],
    explain=f'Loss on new data is entropy plus KL: ${CE:.1f} = {Hp:.4f} + {KL:.4f}$. '
            'The entropy is the data\'s own surprise; only the KL measures how wrong the model is for this source.'))

# A6 a chatbot's arithmetic
good = 2400 * 1.05 ** 3
A.append(item(
    'f-chatbot-sum', 2, ['au-checking', 'au-limits'], 90, 'Compound or simple',
    'You ask a chatbot what £2,400 grows to in 3 years at 5% a year, compounded yearly. It answers £2,760, with a confident explanation.',
    'What should you do with the answer?',
    widget=choice([
        opt('check', 'Work it out yourself: $2{,}400 \\times 1.05^3 = £2{,}778.30$, so it used simple interest', correct=True),
        opt('close', 'Use it: £2,760 is close enough to any exact figure you would get', 'The £18.30 gap is a wrong method, not rounding, and the slip grows with time.'),
        opt('again', 'Ask it to check its working, and keep the second answer it gives', 'It may repeat the slip or swap it for another. A sum this short is quicker to check yourself.'),
        opt('second', 'Ask another chatbot too, and keep the answer the two of them share', 'Two models can make the same slip. Agreement is not a check.'),
    ]),
    feedback=fb('$2{,}400 \\times 1.05^3 = £2{,}778.30$. The chatbot added 5% of £2,400 three times, which is simple interest.',
                'Which option checks the figure against something other than a chatbot?'),
    explain='A chatbot writes likely text, and a likely sum can still be wrong. Recompute short sums yourself before you rely on them.'))

# A7 an assistant that never stops
A.append(item(
    'f-never-stops', 3, ['au-making', 'post-sft'], 120, 'It writes the next question too',
    'After fine-tuning on chats, an assistant answers well but keeps going: after its reply it writes a new user question and answers that too. '
    'Each training example ended its reply with the end marker `<|end|>`.',
    'What is the most likely fault in the fine-tuning?',
    widget=choice([
        opt('mask', 'The loss mask left out the end marker, so the model never learned to emit it', correct=True),
        opt('pretrain', 'The base model had too little pretraining text before fine-tuning', 'Pretraining teaches language, not where a chat turn ends; the fault is in the chat data\'s loss.'),
        opt('temp', 'Its replies were sampled at too low a temperature during the chats', 'Temperature reshapes the next-token chances; it cannot add a stop the model never learned.'),
        opt('rlhf', 'It still needs a reward model and RLHF before it can learn to stop', 'Stopping is taught by fine-tuning on replies that end with the marker, before any reward model.'),
    ]),
    feedback=fb('The marker must carry loss like the reply\'s other tokens. Masked out, it is never a target, so the model never learns to stop.',
                'Which token tells the model the turn is over, and was it ever a target?'),
    explain='Supervised fine-tuning teaches the format of a reply, its tone and when to stop. A base model continues documents; the end marker is how an assistant learns to hand back the turn.'))

# A8 code: cross-entropy in bits and its gradient
A.append(CI.ce_item())

# ======================================================================= Paper B: deep learning (2.7)
B = []

# B1 Adam's steps against bf16 rounding
def bf16_near(x):
    """Round to the nearest bf16 number in [1, 2), ties to the even neighbour (grid 2^-7)."""
    k = x * 128
    lo = math.floor(k)
    if k - lo > 0.5 or (k - lo == 0.5 and lo % 2 == 1):
        lo += 1
    return lo / 128


wb, wm = 1.5, 1.5
for _ in range(10):
    wb = bf16_near(wb - 0.002)
    wm = wm - 0.002
used = bf16_near(wm)
B.append(item(
    'f-bf16-steps', 3, ['nt-optim', 'gpt-hardware'], 240, 'Steps too small to store',
    'Early in training, Adam moves each weight by about the rate $\\eta$, whatever the size of its gradient. Here $\\eta = 0.002$, and one weight starts at 1.5 and falls by $\\eta$ each step. '
    'In bf16, numbers between 1 and 2 are $2^{-7} = 0.0078125$ apart, and rounding goes to the nearest, with a tie going to the even neighbour.',
    'Follow the weight for 10 steps, stored two ways.',
    parts=[
        part('The weight is kept in bf16 and rounded after every step. What is it after 10 steps?',
             num(wb, 1e-7, 'Weight', [('exact', 1.48), ('onegrid', 1.4921875)]),
             fb('$1.5 - 0.002 = 1.498$ is nearer 1.5 than 1.4921875, so it rounds back to 1.5. Every step is lost and the weight stays at 1.5.',
                'Round after the first step and see where it lands.',
                {'exact': 'That is the exact value. In bf16 each step is rounded before the next.',
                 'onegrid': 'A step of 0.002 is less than half the gap, so it never reaches the next bf16 number down.'})),
        part('A float32 master copy takes the steps instead, and is rounded to bf16 only when used. What bf16 value is used after 10 steps? Give 7 decimal places.',
             num(used, 1e-7, 'Weight', [('stuck', 1.5), ('exact', 1.48)]),
             fb(f'The master copy reaches $1.5 - 10 \\times 0.002 = 1.48$. The nearest bf16 numbers are 1.4765625 and 1.484375, so it is used as {used}.',
                'Take all 10 steps in full precision, then round once.',
                {'stuck': 'The master copy keeps every step, so it does move.',
                 'exact': 'Round the master copy to bf16 for use: 1.48 is not a bf16 number.'})),
        part('What is the largest step down from 1.5 that bf16 rounds away? Give the answer in units of $10^{-3}$, 3 decimal places.',
             num(round(1000 * 2 ** -8, 3), 0.001, '× 10⁻³', [('gap', round(1000 * 2 ** -7, 3))]),
             fb('Half the gap, $2^{-8} = 0.00390625$: a step that size lands on a tie, which goes to the even neighbour, 1.5.',
                'A step is lost when 1.5 is still the nearest bf16 number after it.',
                {'gap': 'Any step under half the gap already rounds back. The limit is half of 0.0078125.'})),
    ],
    explain='Adam\'s step barely depends on the gradient, so late in training it can fall below half the bf16 gap and vanish. That is why mixed-precision training keeps a float32 master copy of the weights.'))

# B2 a 1D convolution over days of prices
L0, C0 = 64, 3
la = L0 - 5 + 1
lp = la // 2
lb = (lp - 3) // 2 + 1
n_out = lb * 16
pa_, pb_ = 8 * (5 * 3 + 1), 16 * (3 * 8 + 1)
dense = (L0 * C0) * (la * 8) + la * 8
B.append(item(
    'f-conv-days', 3, ['cnn-layers', 'cnn-conv'], 240, 'Convolving 64 days',
    'A network reads 64 days of a share, with 3 numbers a day: return, volume and spread. Conv A has 8 filters of width 5, no padding and stride 1. '
    'Then max pooling of width 2 and stride 2. Conv B has 16 filters of width 3, no padding and stride 2. Each filter has one bias.',
    'Size the network, then compare it with a dense layer.',
    parts=[
        part('How many numbers leave conv B?',
             num(n_out, 0, 'Numbers', [('nostride', (lp - 3 + 1) * 16), ('nopool', ((la - 3) // 2 + 1) * 16)]),
             fb(f'Conv A gives $64 - 5 + 1 = {la}$ days with 8 channels. The pool halves that to {lp}. Conv B gives $\\lfloor({lp} - 3)/2\\rfloor + 1 = {lb}$ steps with 16 channels: {n_out}.',
                'Track the length and channels after each layer: $\\lfloor(n - k)/s\\rfloor + 1$ for a convolution, a half for the pool.',
                {'nostride': 'Conv B has stride 2, so it takes every other window.',
                 'nopool': 'The pool comes between the convolutions: conv B sees 30 steps, not 60.'})),
        part('How many parameters do the two convolutions hold together?',
             num(pa_ + pb_, 0, 'Parameters', [('flat', pa_ + 16 * (3 + 1)), ('nobias', pa_ - 8 + pb_ - 16)]),
             fb(f'Conv A: each filter is 5 wide and 3 deep, so $8 \\times (15 + 1) = {pa_}$. Conv B: $16 \\times (3 \\times 8 + 1) = {pb_}$. Total {pa_ + pb_}.',
                'A filter spans every input channel, and each filter has a bias.',
                {'flat': 'Conv B reads 8 channels, so each of its filters holds $3 \\times 8 = 24$ weights.',
                 'nobias': 'Add one bias per filter: 24 in all.'})),
        part('A dense layer that maps all $64 \\times 3$ inputs to conv A\'s output, with one bias per output, would hold how many parameters?',
             num(dense, 0, 'Parameters', [('nobias', dense - la * 8), ('onechan', L0 * la * 8 + la * 8)]),
             fb(f'{L0 * C0} inputs times {la * 8} outputs, plus {la * 8} biases: $' + f'{dense:,}'.replace(',', '{,}') + '$.',
                'Every output connects to every input in a dense layer.',
                {'nobias': f'Add one bias for each of the {la * 8} outputs.',
                 'onechan': 'Each day carries 3 numbers, so the layer reads 192 inputs, not 64.'})),
    ],
    explain=f'Conv A does the same job with {pa_} parameters, because it shares one small filter across every day. '
            'Sharing builds in the idea that a pattern means the same thing whenever it occurs.'))

# B3 a tiny transformer: parameters, compute, loss trend
V_, T_, d_, L_ = 80, 128, 112, 3
blk = 12 * d_ * d_ + 13 * d_
N_ = L_ * blk + (V_ + T_) * d_ + 2 * d_
steps, bs = 2000, 32
D_ = steps * bs * T_
C_ = 6 * N_ * D_
loss_ = 1.2 + 9.6 * N_ ** -0.2
fac = 2 ** -0.2
B.append(item(
    'f-tiny-budget', 5, ['sqn-block', 'gpt-scale'], 480, 'A tiny transformer, costed',
    'A character transformer has vocabulary 80, context 128, width $d = 112$, 3 blocks and an MLP 4 times wider. '
    'All linear layers and layer norms carry biases. Each block has two layer norms, a final layer norm follows the blocks, and the head is tied to the token table.',
    'Count it, cost it, then predict its loss.',
    parts=[
        part('How many parameters does it hold?',
             num(N_, 0, 'Parameters', [('untied', N_ + V_ * d_), ('rule', 12 * L_ * d_ * d_), ('noemb', L_ * blk + 2 * d_)]),
             fb(f'A block holds $12d^2 + 13d = {blk:,}$. Three blocks give {L_ * blk:,}, the tables $(80 + 128) \\times 112 = {(V_ + T_) * d_:,}$ and the final norm 224: {N_:,} in all.'.replace(',', '{,}'),
                'Count one block exactly (attention $4d^2 + 4d$, MLP $8d^2 + 5d$, two norms $4d$), then add the tables and the final norm.',
                {'untied': 'The head is tied to the token table, so it adds no new numbers.',
                 'rule': 'That is the rule $12Ld^2$, which leaves out the biases, the norms and the tables.',
                 'noemb': 'Add the token and position tables, $(80 + 128) \\times 112$.'})),
        part('It trains for 2,000 steps on batches of 32 windows of 128 characters. With $C \\approx 6ND$, how many FLOPs does training take, in units of $10^{13}$? Give 3 decimal places.',
             num(round(C_ / 1e13, 3), 0.002, '× 10¹³ FLOPs', [('fwd', round(2 * N_ * D_ / 1e13, 3)), ('nowin', round(6 * N_ * steps * bs / 1e13, 4), 0.0005)]),
             fb(f'$D = 2{{,}}000 \\times 32 \\times 128 = 8{{,}}192{{,}}000$ characters, so $6ND = {C_ / 1e13:.3f} \\times 10^{{13}}$.',
                'Count the characters trained on, then multiply by 6 and the parameters.',
                {'fwd': 'That is $2ND$, the forward pass only. The backward pass costs about twice as much again.',
                 'nowin': 'Each window holds 128 characters, and each counts as a token.'})),
        part('Runs at smaller sizes, each with about 20 tokens per parameter, fit $L = 1.2 + 9.6\\,N^{-0.2}$ nats per character. What loss does the fit predict for this model? Give 3 decimal places.',
             num(round(loss_, 3), 0.002, 'Nats', [('noE', round(loss_ - 1.2, 3))]),
             fb(f'$N^{{0.2}} = {N_ ** 0.2:.3f}$, so $L = 1.2 + 9.6/{N_ ** 0.2:.3f} = {loss_:.3f}$.',
                'Put the parameter count into the fit.',
                {'noE': 'That is the reducible part only. Add the floor, 1.2.'})),
        part('On the same fit, doubling $N$ multiplies the reducible loss, the part above 1.2, by what factor? Give 4 decimal places.',
             num(r4(fac), 0.0005, 'Factor', [('up', r4(2 ** 0.2)), ('half', 0.5)]),
             fb(f'$2^{{-0.2}} = {fac:.4f}$: each doubling cuts the reducible loss by about {100 * (1 - fac):.0f}%.',
                'Replace $N$ by $2N$ in $9.6\\,N^{-0.2}$.',
                {'up': 'The exponent is negative: a bigger model has less reducible loss.',
                 'half': 'Only an exponent of $-1$ would halve it. Here it is $-0.2$.'})),
    ],
    explain=f'This run trains on 8,192,000 characters, about {D_ / N_:.0f} per parameter, close to the fit\'s 20, so the prediction is fair. '
            f'Each doubling buys only about {100 * (1 - fac):.0f}% of what is left above the floor.'))

# B4 an ablation table with a baseline
base, full = 2.46, 1.62
abl = {'gate': (1.66, 0.03), 'warm': (1.63, 0.03), 'norm': (2.04, 0.04)}
share_norm = (abl['norm'][0] - full) / (base - full)
se_gate = math.sqrt(0.02 ** 2 / 4 + 0.03 ** 2 / 4)
zg = (abl['gate'][0] - full) / se_gate
B.append(item(
    'f-ablation-table', 4, ['nt-experiment', 'ap-read'], 330, 'Reading GateMix',
    'An invented paper, *GateMix*, reports held-out loss over 4 seeds, as a mean with the sd across seeds. '
    'A bigram baseline scores 2.46. The full model scores 1.62 (sd 0.02). Without the gate it scores 1.66 (sd 0.03), '
    'without warm-up 1.63 (sd 0.03) and without layer norm 2.04 (sd 0.04). Each ablation removes one part and keeps the rest, with different seeds.',
    'Read the table as a reviewer would.',
    parts=[
        part("What share of the full model's gain over the baseline is lost without layer norm? Give 4 decimal places.",
             num(r4(share_norm), 0.0005, 'Share', [('overfull', r4(0.42 / full)), ('overbase', r4(0.42 / base))]),
             fb(f'The gain is $2.46 - 1.62 = 0.84$. Removing layer norm gives back $2.04 - 1.62 = 0.42$ of it: {share_norm:.4f}.',
                'Measure both the gain and the loss from the full model, in the same units.',
                {'overfull': 'Divide by the gain over the baseline, 0.84, not by the full model\'s loss.',
                 'overbase': 'Divide by the gain over the baseline, 0.84, not by the baseline\'s loss.'})),
        part("The gate's effect is $1.66 - 1.62$. Treat the two means as independent, each with standard error sd/$\\sqrt 4$. What is the effect over its standard error? Give 2 decimal places.",
             num(round(zg, 2), 0.01, 'Ratio', [('sumsd', round(0.04 / 0.05, 2)), ('nosqrt', round(0.04 / math.sqrt(0.02 ** 2 + 0.03 ** 2), 2))]),
             fb(f'$\\sqrt{{0.02^2/4 + 0.03^2/4}} = {se_gate:.4f}$, so $0.04/{se_gate:.4f} = {zg:.2f}$.',
                'Add the two squared standard errors, take the root, then divide the effect by it.',
                {'sumsd': 'Standard errors combine by squares, not by adding: and each is an sd over $\\sqrt 4$.',
                 'nosqrt': 'That combines the sds themselves. Each mean of 4 seeds has standard error sd over $\\sqrt 4$.'})),
        part('The abstract says "the gate is the key to GateMix". What does the table support?',
             choice([
                 opt('norm', 'Layer norm carries half the gain; the gate\'s effect is modest and needs paired seeds', correct=True),
                 opt('gate', 'The gate is the key, since it is the new part of the method', 'Being new is not a measured effect. The table puts the gate far behind layer norm.'),
                 opt('warm', 'Warm-up matters about as much as the gate does in this table', 'Warm-up moves the loss by 0.01, well inside the seed spread.'),
                 opt('none', 'Nothing can be read without the seeds of the bigram baseline', 'The bigram is the baseline that scales the gains; its 2.46 is enough to read the shares.'),
             ]),
             fb('Layer norm gives back half of the 0.84 gain. The gate\'s 0.04 is about 2.2 standard errors, a modest effect on 4 unpaired seeds.',
                'Compare each ablation\'s effect with the gain over the baseline and with the seed noise.')),
    ],
    explain='An ablation reads against two anchors: the baseline sets the scale of the gain, and the seed spread sets the noise. Here the paper\'s headline part is not its biggest one.'))

# B5 the KL between two Gaussian policies
mu1, s1 = 0.6, 0.5


def kl_g(ma, sa, mb, sb):
    return math.log(sb / sa) + (sa * sa + (ma - mb) ** 2) / (2 * sb * sb) - 0.5


kf = kl_g(mu1, s1, 0.0, 1.0)
kr = kl_g(0.0, 1.0, mu1, s1)
B.append(item(
    'f-policy-kl', 4, ['rp-vae', 'if-cross', 'rl-pg'], 300, 'How far did the policy move',
    'A trading agent picks an order size from a normal distribution. One update moves its policy from $N(0, 1)$ to $N(0.6, 0.5^2)$. '
    'For normals, $D_{\\mathrm{KL}}(N(\\mu_1, \\sigma_1^2) \\,\\|\\, N(\\mu_2, \\sigma_2^2)) = \\ln(\\sigma_2/\\sigma_1) + \\dfrac{\\sigma_1^2 + (\\mu_1 - \\mu_2)^2}{2\\sigma_2^2} - \\dfrac12$ nats.',
    'Measure the move both ways.',
    parts=[
        part('What is the KL from the new policy to the old one, $D_{\\mathrm{KL}}(\\text{new} \\,\\|\\, \\text{old})$, in bits? Give 4 decimal places.',
             num(r4(kf / LN2), 0.0005, 'Bits', [('nats', r4(kf)), ('reverse', r4(kr / LN2))]),
             fb(f'$\\ln 2 + (0.25 + 0.36)/2 - 0.5 = {kf:.4f}$ nats, which is {kf / LN2:.4f} bits.',
                'Put the new policy first: $\\mu_1 = 0.6$, $\\sigma_1 = 0.5$, $\\mu_2 = 0$, $\\sigma_2 = 1$. Then divide by $\\ln 2$.',
                {'nats': 'That is in nats. Divide by $\\ln 2$ for bits.',
                 'reverse': 'That puts the old policy first. Here the new policy is $\\mu_1, \\sigma_1$.'})),
        part('What is the KL the other way, $D_{\\mathrm{KL}}(\\text{old} \\,\\|\\, \\text{new})$, in bits? Give 4 decimal places.',
             num(r4(kr / LN2), 0.0005, 'Bits', [('same', r4(kf / LN2)), ('nats', r4(kr))]),
             fb(f'$\\ln 0.5 + (1 + 0.36)/(2 \\times 0.25) - 0.5 = {kr:.4f}$ nats, which is {kr / LN2:.4f} bits.',
                'Now the old policy is first: $\\sigma_2 = 0.5$ sits in the denominator.',
                {'same': 'KL is not symmetric: swapping the two normals changes it.',
                 'nats': 'That is in nats. Divide by $\\ln 2$ for bits.'})),
    ],
    explain=f'The two directions give {kf / LN2:.4f} and {kr / LN2:.4f} bits. The old policy often samples sizes the narrow new one finds unlikely, so that direction costs more. '
            'This is the VAE\'s KL term, used here as the leash on a policy update.'))

# B6 how a noise error grows late in the schedule
betas = [0.05, 0.15, 0.25, 0.35]
abar = []
acc = 1.0
for bt in betas:
    acc *= 1 - bt
    abar.append(acc)
amp = [math.sqrt((1 - a) / a) for a in abar]
B.append(item(
    'f-late-noise', 4, ['rp-diffuse'], 270, 'Where a small error grows',
    'A diffusion model\'s schedule has $\\beta = 0.05, 0.15, 0.25, 0.35$ for steps 1 to 4, and $\\bar\\alpha_t$ is the product of $1 - \\beta$ up to step $t$. '
    'From $x_t$ and a guess $\\hat\\varepsilon$ of the noise, the model estimates $\\hat x_0 = (x_t - \\sqrt{1 - \\bar\\alpha_t}\\,\\hat\\varepsilon)/\\sqrt{\\bar\\alpha_t}$.',
    'Find how much an error in the noise guess moves the estimate.',
    parts=[
        part('At step 4, an error of 1 in $\\hat\\varepsilon$ moves $\\hat x_0$ by how much? Give 4 decimal places.',
             num(r4(amp[3]), 0.0005, 'Factor', [('inverse', r4(1 / amp[3])), ('last', r4(math.sqrt(0.35 / 0.65)))]),
             fb(f'$\\bar\\alpha_4 = 0.95 \\times 0.85 \\times 0.75 \\times 0.65 = {abar[3]:.6f}$, so the factor is $\\sqrt{{1 - \\bar\\alpha_4}}/\\sqrt{{\\bar\\alpha_4}} = {amp[3]:.4f}$.',
                'The error enters through $\\sqrt{1 - \\bar\\alpha_t}\\,\\hat\\varepsilon$ and is then divided by $\\sqrt{\\bar\\alpha_t}$.',
                {'inverse': 'That is the ratio upside down. The noise weight $\\sqrt{1 - \\bar\\alpha}$ is on top.',
                 'last': 'That uses only step 4\'s $1 - \\beta = 0.65$. Use the product of all four.'})),
        part('How many times larger is that factor at step 4 than at step 1? Give 3 decimal places.',
             num(round(amp[3] / amp[0], 3), 0.002, 'Times', [('squares', round((amp[3] / amp[0]) ** 2, 3), 0.02)]),
             fb(f'At step 1 the factor is $\\sqrt{{0.05/0.95}} = {amp[0]:.4f}$, so ${amp[3]:.4f}/{amp[0]:.4f} = {amp[3] / amp[0]:.3f}$.',
                'Work out the factor at step 1 the same way, then divide.',
                {'squares': 'That compares $(1 - \\bar\\alpha)/\\bar\\alpha$. Take square roots first.'})),
    ],
    explain='Late steps have little signal left, so a small error in the noise guess becomes a large error in the estimate. '
            'That is why samplers move a little at a time from the noisiest step.'))

# B7 how far back a linear recurrence remembers
n_van = math.ceil(math.log(0.01) / math.log(0.95))
n_exp = math.ceil(math.log(100) / math.log(1.05))
B.append(item(
    'f-memory-horizon', 3, ['sqn-rnn', 'nt-signal'], 210, 'How far back it can learn',
    'A one-unit linear RNN has $h_t = w\\,h_{t-1} + u\\,x_t$, so a gradient flowing back $n$ steps is multiplied by $w^n$.',
    'Find the horizons, then pick the fix.',
    parts=[
        part('With $w = 0.95$, after how many steps back does the factor first fall below 0.01?',
             num(n_van, 0, 'Steps', [('floor', n_van - 1), ('linear', 20)]),
             fb(f'$n > \\ln 0.01/\\ln 0.95 = {math.log(0.01) / math.log(0.95):.2f}$, so the first whole step is {n_van}.',
                'Solve $0.95^n < 0.01$ with logs.',
                {'floor': f'At {n_van - 1} steps the factor is still {0.95 ** (n_van - 1):.4f}, just above 0.01. Round up.',
                 'linear': 'That treats the decay as 5% of the start each step. It compounds: $0.95^n$.'})),
        part('With $w = 1.05$, after how many steps back does the factor first rise above 100?',
             num(n_exp, 0, 'Steps', [('floor', n_exp - 1)]),
             fb(f'$n > \\ln 100/\\ln 1.05 = {math.log(100) / math.log(1.05):.2f}$, so the first whole step is {n_exp}.',
                'Solve $1.05^n > 100$ with logs.',
                {'floor': f'At {n_exp - 1} steps the factor is {1.05 ** (n_exp - 1):.2f}, just under 100. Round up.'})),
        part('Clipping the gradient norm fixes which of the two?',
             choice([
                 opt('explode', 'Only the growth at $w = 1.05$: it caps the size, and a factor near 0 stays near 0', correct=True),
                 opt('vanish', 'Only the decay at $w = 0.95$: it lifts small gradients up to the cap', 'Clipping only shrinks a gradient that is too large; it never enlarges one.'),
                 opt('both', 'Both, since it rescales every gradient to the same norm', 'It rescales only gradients above the cap.'),
                 opt('neither', 'Neither, since clipping changes the direction of the gradient', 'Clipping keeps the direction and shrinks the size.'),
             ]),
             fb('Clipping rescales a gradient whose norm passes the cap. A vanished gradient needs gates or residual paths instead.',
                'Does clipping ever make a gradient larger?')),
    ],
    explain=f'Two plain recurrences already disagree by a lot: one forgets past {n_van} steps, the other blows up by {n_exp}. '
            'Gated units keep $w$ near 1 on purpose, which is why they remember further.'))

# ======================================================================= Paper C: reinforcement learning and language models (2.8, 2.9)
C = []

# C1 replaying an episode backwards
al, gm = 0.5, 0.9


def replay(order, alpha=al, gamma=gm, passes=1):
    Q = {'S1': 0.0, 'S2': 0.0, 'S3': 0.0}
    nxt = {'S1': 'S2', 'S2': 'S3', 'S3': None}
    for _ in range(passes):
        for s in order:
            r = 10.0 if s == 'S3' else 0.0
            tgt = r + (gamma * Q[nxt[s]] if nxt[s] else 0.0)
            Q[s] += alpha * (tgt - Q[s])
    return Q


qb = replay(['S3', 'S2', 'S1'])
qf = replay(['S1', 'S2', 'S3'])
n_fwd = next(k for k in range(1, 10) if replay(['S1', 'S2', 'S3'], passes=k)['S1'] > 0)
C.append(item(
    'f-replay-order', 3, ['rl-td', 'rl-mdp'], 210, 'Replaying an episode backwards',
    'An agent walks S1, S2, S3 and then reaches the goal, which pays $+10$ on the step from S3; every other step pays 0, and the goal ends the episode. '
    'Each state has one move. All $Q$ start at 0, with step $\\alpha = 0.5$ and discount $\\gamma = 0.9$. The agent replays the stored episode with Q-learning updates.',
    'Compare two orders of replay.',
    parts=[
        part('After one pass over the episode in reverse order, S3 first, what is $Q(\\text{S1})$? Give 4 decimal places.',
             num(r4(qb['S1']), 0.0005, 'Q(S1)', [('forward', 0.0), ('alpha1', r4(replay(['S3', 'S2', 'S1'], alpha=1.0)['S1'])), ('nogamma', r4(replay(['S3', 'S2', 'S1'], gamma=1.0)['S1']))]),
             fb(f'$Q(\\text{{S3}}) = 0.5 \\times 10 = 5$, then $Q(\\text{{S2}}) = 0.5 \\times 0.9 \\times 5 = {qb["S2"]}$, then $Q(\\text{{S1}}) = 0.5 \\times 0.9 \\times {qb["S2"]} = {qb["S1"]:.4f}$.',
                'Update S3 first, so S2 and then S1 can use the new values.',
                {'forward': 'That is the forward order, where S1 is updated before anything after it has value.',
                 'alpha1': 'Each update moves only half way to its target, $\\alpha = 0.5$.',
                 'nogamma': 'Discount each value passed back by $\\gamma = 0.9$.'})),
        part('Replaying forwards instead, S1 first, how many passes until $Q(\\text{S1})$ is first above 0?',
             num(n_fwd, 0, 'Passes', [('one', 1)]),
             fb(f'Each forward pass carries the reward back one state: S3 on pass 1, S2 on pass 2, S1 on pass {n_fwd}.',
                'Track which states have a nonzero value after each pass.',
                {'one': 'On the first forward pass S1 and S2 are updated while every value after them is still 0.'})),
    ],
    explain='The update is the same in both orders; only what it reads differs. Replaying backwards lets the reward reach the start in one pass, which is why some agents sweep their memory from the end.'))

# C2 a KL-leashed reward and a baseline
beta = 0.05
rm = [1.4, 0.6, 2.0, 1.0]
gap = [2.0, -1.0, 12.0, 0.0]
lr_ = [r - beta * g for r, g in zip(rm, gap)]
bl = sum(lr_) / 4
adv3 = lr_[2] - bl
C.append(item(
    'f-leashed-advantage', 4, ['rl-pg', 'post-pref'], 300, 'A reward on a leash',
    'RLHF scores a sampled reply $y$ by $r = r_\\phi(y) - \\beta\\,(\\log\\pi(y) - \\log\\pi_{\\text{ref}}(y))$, with $\\beta = 0.05$. '
    'Four replies to one prompt get reward-model scores 1.4, 0.6, 2.0 and 1.0. Their log-probability gaps $\\log\\pi - \\log\\pi_{\\text{ref}}$ are 2, $-1$, 12 and 0.',
    'Score the replies, then make one REINFORCE step\'s advantage.',
    parts=[
        part("What is reply 3's leashed reward?",
             num(r4(lr_[2]), 0.005, 'Reward', [('sign', r4(2.0 + beta * 12)), ('nobeta', -10.0)]),
             fb(f'$2.0 - 0.05 \\times 12 = {lr_[2]:.1f}$.',
                'Subtract $\\beta$ times the log-probability gap from the score.',
                {'sign': 'The leash subtracts: a reply the policy already favours over the reference pays a penalty.',
                 'nobeta': 'Multiply the gap by $\\beta = 0.05$ before you subtract it.'})),
        part("REINFORCE uses the mean leashed reward of the four as its baseline. What is reply 3's advantage? Give 4 decimal places.",
             num(r4(adv3), 0.0005, 'Advantage', [('rawbase', r4(lr_[2] - sum(rm) / 4)), ('nobase', r4(lr_[2]))]),
             fb(f'The leashed rewards are {lr_[0]:.2f}, {lr_[1]:.2f}, {lr_[2]:.2f} and {lr_[3]:.2f}, with mean {bl:.4f}. So ${lr_[2]:.1f} - {bl:.4f} = {adv3:.4f}$.',
                'Leash all four rewards, average them, then subtract the average from reply 3\'s.',
                {'rawbase': 'The baseline should be on the same scale as the reward: average the leashed rewards, not the raw scores.',
                 'nobase': 'Subtract the baseline, the mean leashed reward.'})),
        part('Reply 3 has the top score, but the policy already makes it far likelier than the reference does. What does the leash do to the update?',
             choice([
                 opt('cut', 'It shrinks reply 3\'s advantage, so the step pushes it up less than its score alone would', correct=True),
                 opt('flip', 'It makes reply 3\'s advantage negative, so the step pushes it down', 'Its advantage stays positive, 0.3125; it is only smaller.'),
                 opt('none', 'Nothing: the baseline cancels the leash', 'The leash differs from reply to reply, so the baseline cannot cancel it.'),
                 opt('freeze', 'It stops the policy changing at all', 'The leash prices drift from the reference; it does not forbid it.'),
             ]),
             fb('Without the leash reply 3\'s advantage would be $2.0 - 1.25 = 0.75$; with it, 0.3125. The penalty grows as the policy drifts from the reference.',
                'Compare reply 3\'s advantage with and without the penalty.')),
    ],
    explain='The KL leash is a reward term like any other, so it flows through the baseline and the advantage. It keeps the policy near the reference, where the reward model was trained to be right.'))

# C3 chaining Bradley-Terry comparisons
pab, pbc = 0.7, 0.6
logit = lambda q: math.log(q / (1 - q))  # noqa: E731
pac = sigmoid(logit(pab) + logit(pbc))
C.append(item(
    'f-arena-chain', 3, ['post-pref', 'if-cross'], 210, 'A beats B, B beats C',
    'Judges compare chatbot answers in pairs. Under Bradley-Terry each model has a score $r$, and A beats B with chance $\\sigma(r_A - r_B)$. '
    'A beats B with chance 0.7, and B beats C with chance 0.6. A has never met C.',
    'Predict the missing match.',
    parts=[
        part('What chance does Bradley-Terry give A of beating C? Give 4 decimal places.',
             num(r4(pac), 0.0005, 'Chance', [('product', 0.42), ('mean', 0.65)]),
             fb(f'The score gaps are $\\ln(0.7/0.3) = {logit(pab):.4f}$ and $\\ln(0.6/0.4) = {logit(pbc):.4f}$. They add, so A beats C with chance $\\sigma({logit(pab) + logit(pbc):.4f}) = {pac:.4f}$.',
                'Turn each chance into a score gap with the log odds, add the gaps, then apply $\\sigma$.',
                {'product': 'Multiplying chances gives the chance both wins happen. Score gaps add instead.',
                 'mean': 'Averaging the chances ignores that the two gaps stack.'})),
        part('In one match C beats A. What is the model\'s loss on that result, in bits? Give 4 decimal places.',
             num(r4(-math.log2(1 - pac)), 0.0005, 'Bits', [('winner', r4(-math.log2(pac))), ('nats', r4(-math.log(1 - pac)))]),
             fb(f'C wins with chance $1 - {pac:.4f} = {1 - pac:.4f}$, so the loss is $-\\log_2 {1 - pac:.4f} = {-math.log2(1 - pac):.4f}$ bits.',
                'Score the result that happened: C beating A.',
                {'winner': 'That scores A winning. C won.',
                 'nats': 'That is in nats. Use $\\log_2$ for bits.'})),
    ],
    explain=f'In odds the chain is exact: $7/3 \\times 3/2 = 7/2$, a chance of $7/9 = {pac:.4f}$. A surprise result costs more than 2 bits, which is how a pairwise loss learns from upsets.'))

# C4 training compute against serving compute
Nb, Db = 7e9, 1.4e11
Ctr = 6 * Nb * Db
Tm = Ctr / (2 * Nb)
Ns, Ds = Nb / 2, 2 * Db
small_tot = 6 * Ns * Ds + 2 * Ns * Tm
big_tot = 2 * Ctr
C.append(item(
    'f-serve-or-train', 4, ['gpt-scale', 'gpt-hardware'], 330, 'Paying to train, paying to serve',
    'A lab trains a model of $7 \\times 10^9$ parameters on $1.4 \\times 10^{11}$ tokens, with training compute $C \\approx 6ND$. '
    'Once deployed, each generated token costs about $2N$ FLOPs.',
    'Compare the bills.',
    parts=[
        part('What is the training compute, in units of $10^{21}$ FLOPs? Give 2 decimal places.',
             num(round(Ctr / 1e21, 2), 0.01, '× 10²¹ FLOPs', [('fwd', round(2 * Nb * Db / 1e21, 2))]),
             fb(f'$6 \\times 7 \\times 10^9 \\times 1.4 \\times 10^{{11}} = {Ctr / 1e21:.2f} \\times 10^{{21}}$.',
                'Multiply 6, the parameters and the tokens.',
                {'fwd': 'That is $2ND$, the forward pass only. Training also runs the backward pass.'})),
        part('After how many generated tokens does serving compute equal the training compute? Give the answer in units of $10^{11}$ tokens, 1 decimal place.',
             num(round(Tm / 1e11, 1), 0.05, '× 10¹¹ tokens', [('six', round(Ctr / (6 * Nb) / 1e11, 1))]),
             fb(f'$6ND/(2N) = 3D = {Tm / 1e11:.1f} \\times 10^{{11}}$ tokens.',
                'Divide the training compute by the cost of one generated token.',
                {'six': 'A generated token needs only the forward pass, $2N$, not $6N$.'})),
        part('A model half the size, trained on twice the tokens, serves the same number of tokens. What are its training and serving compute together, in units of $10^{21}$ FLOPs? Give 2 decimal places.',
             num(round(small_tot / 1e21, 2), 0.01, '× 10²¹ FLOPs', [('trainonly', round(6 * Ns * Ds / 1e21, 2)), ('big', round(big_tot / 1e21, 2))]),
             fb(f'Training: $6 \\times 3.5 \\times 10^9 \\times 2.8 \\times 10^{{11}} = {6 * Ns * Ds / 1e21:.2f} \\times 10^{{21}}$. Serving: $2 \\times 3.5 \\times 10^9 \\times {Tm / 1e11:.1f} \\times 10^{{11}} = {2 * Ns * Tm / 1e21:.2f} \\times 10^{{21}}$. Together {small_tot / 1e21:.2f}.',
                'Train it with $6ND$ at the new size and data, then add $2N$ for each served token.',
                {'trainonly': 'Add the serving compute, at $2N$ a token for the smaller model.',
                 'big': 'That is the original model\'s total. Redo it at half the parameters and twice the tokens.'})),
    ],
    explain=f'The smaller model costs {6 * Ns * Ds / 1e21:.2f} to train, the same as the larger one, but half as much to serve: {small_tot / 1e21:.2f} against {big_tot / 1e21:.2f}. '
            'When serving dominates, training a smaller model on more tokens can pay, even past the compute-optimal size.'))

# C5 decode speed and an agent run
Np, bw = 8e9, 3.2e12
tps = bw / (2 * Np)
calls, toks, wait = 9, 150, 0.4
wall = calls * toks / tps + (calls - 1) * wait
C.append(item(
    'f-decode-agent', 4, ['gpt-hardware', 'llm-agents'], 270, 'How fast can the agent go',
    'A model with 8 billion parameters serves one user in bf16, 2 bytes a number, on a chip with 3.2 TB/s of memory bandwidth. '
    'Writing each token reads every weight once. Ignore the KV cache and the prompt.',
    'Bound the speed, then time an agent run.',
    parts=[
        part('What is the fastest possible decode rate, in tokens per second?',
             num(tps, 0.5, 'Tokens per second', [('fp32', tps / 2), ('onebyte', tps * 2)]),
             fb(f'The weights are $8 \\times 10^9 \\times 2 = 1.6 \\times 10^{{10}}$ bytes, and $3.2 \\times 10^{{12}}/1.6 \\times 10^{{10}} = {tps:.0f}$ tokens a second.',
                'Divide the bandwidth by the bytes read per token.',
                {'fp32': 'bf16 stores 2 bytes a number, not 4.',
                 'onebyte': 'Each bf16 number is 2 bytes, not 1.'})),
        part('An agent run makes 9 model calls, each writing 150 tokens. A tool runs for 0.4 s after every call but the last. What is the least wall time, in seconds? Give 2 decimal places.',
             num(round(wall, 2), 0.01, 'Seconds', [('ninetools', round(wall + wait, 2)), ('notools', round(calls * toks / tps, 2))]),
             fb(f'Decoding takes $9 \\times 150/{tps:.0f} = {calls * toks / tps:.2f}$ s and the 8 tool waits take 3.2 s: {wall:.2f} s.',
                'Add the decode time of every call and the tool time between calls.',
                {'ninetools': 'The last call gives the answer, so only 8 tool runs come between calls.',
                 'notools': 'Add the tool time: 8 waits of 0.4 s.'})),
    ],
    explain='At batch 1, decoding is bound by memory, not arithmetic: the chip waits for weights. An agent multiplies that wait by every call, and tools add time the model cannot hide.'))

# C6 routing a request to a tool by cosine
qv = [2, 1, 0]
tools = [[1, 1, 1], [4, 1, 1], [0, 2, 1]]


def cos(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))


cs = [cos(qv, t) for t in tools]
mrr = (5 * 1 + 2 * 0.5 + 1 / 3) / 8
C.append(item(
    'f-tool-router', 3, ['rp-embed', 'llm-retrieve', 'llm-agents'], 240, 'Choosing a tool by meaning',
    'An agent harness picks a tool by embedding the request and each tool\'s description, then taking the highest cosine similarity. '
    'A request embeds to $q = (2, 1, 0)$. The tools `search_news`, `get_price` and `read_filing` embed to $(1, 1, 1)$, $(4, 1, 1)$ and $(0, 2, 1)$.',
    'Route one request, then score the router.',
    parts=[
        part('What is the cosine similarity of the request and `get_price`? Give 4 decimal places.',
             num(r4(cs[1]), 0.0005, 'Cosine', [('dot', 9.0)]),
             fb(f'$q \\cdot t = 9$, and the lengths are $\\sqrt 5$ and $\\sqrt{{18}}$, so $9/\\sqrt{{90}} = {cs[1]:.4f}$. The others score {cs[0]:.4f} and {cs[2]:.4f}, so the router picks `get_price`.',
                'Divide the dot product by both lengths.',
                {'dot': 'That is the dot product. Divide by the two lengths, $\\sqrt 5$ and $\\sqrt{18}$.'})),
        part('On 8 test requests the right tool was ranked first 5 times, second 2 times and third once. What is the mean reciprocal rank? Give 4 decimal places.',
             num(r4(mrr), 0.0005, 'MRR', [('top1', 0.625), ('meanrank', 1.5)]),
             fb(f'$(5 \\times 1 + 2 \\times \\tfrac12 + 1 \\times \\tfrac13)/8 = {mrr:.4f}$.',
                'Average $1/\\text{rank}$ of the right tool over the 8 requests.',
                {'top1': 'That is the share ranked first. Reciprocal rank gives partial credit for second and third.',
                 'meanrank': 'That is the mean rank. Average the reciprocals of the ranks instead.'})),
    ],
    explain='A harness that routes by similarity is a retriever, so retrieval metrics score it. With an MRR near 0.8, about one request in three picks the wrong tool first, and the loop must recover.'))

# C7 code: a paired, clustered evaluation report
C.append(CI.report_item())

# C8 a benchmark split at the training cut-off
pa8, pb8, n8 = 0.81, 0.64, 300
se8 = math.sqrt(pa8 * (1 - pa8) / n8 + pb8 * (1 - pb8) / n8)
z8 = (pa8 - pb8) / se8
C.append(item(
    'f-before-cutoff', 4, ['llm-lookahead', 'post-eval'], 240, 'Two halves of a benchmark',
    'A model\'s training data runs to March 2024. On LedgerQA, an invented benchmark, it scores 81% on 300 questions published before that date '
    'and 64% on 300 questions published after it.',
    'Test the gap, then read it.',
    parts=[
        part('Treating the halves as independent samples, how many standard errors is the gap? Give 2 decimal places.',
             num(round(z8, 2), 0.01, 'z', [('onese', round((pa8 - pb8) / math.sqrt(pa8 * (1 - pa8) / n8), 2))]),
             fb(f'$\\sqrt{{0.81 \\times 0.19/300 + 0.64 \\times 0.36/300}} = {se8:.4f}$, so $0.17/{se8:.4f} = {z8:.2f}$.',
                'Add the two squared standard errors, take the root, then divide the gap by it.',
                {'onese': 'Both halves are samples, so combine both standard errors.'})),
        part('What is the most likely reading?',
             choice([
                 opt('seen', 'Earlier questions or their answers were in its training data; trust the later half', correct=True),
                 opt('harder', 'The later questions are harder, so the model itself is fine', 'Possible, but the split falls on the cut-off date. Rule out leakage first, for example with an older model.'),
                 opt('mean', 'Report the average, 72.5%, as the model\'s score on LedgerQA', 'An average over a leaked half is still leaked.'),
                 opt('noise', 'The gap is noise, since 300 questions a half are too few', 'The gap is almost 5 standard errors, far beyond noise.'),
             ]),
             fb('A gap this size that falls exactly on the cut-off date points to contamination. The 64% on unseen questions is the honest figure.',
                'What did the model see before March 2024?')),
    ],
    explain='A training cut-off splits any benchmark into what the model may have read and what it cannot have. Report scores on questions published after the cut-off.'))

# ======================================================================= Paper D: frontier AI (3.6) and the whole strand
D = []

# D1 which component, removed, flips the answer
e_, h_, m_ = [1, 0, 2], [0.5, 2, -1], [2, -0.5, 0.5]
uA, uB = [1, 0, 1], [0, 1, 1]
du = [a - b for a, b in zip(uA, uB)]
dots = [sum(a * b for a, b in zip(du, c)) for c in (e_, h_, m_)]
ld = sum(dots)
D.append(item(
    'f-flip-component', 3, ['ip-stream', 'sqn-block', 'if-cross'], 240, 'Which part decides',
    'At the last position the residual stream is the sum of the embedding $e = (1, 0, 2)$, a head\'s output $h = (0.5, 2, -1)$ and an MLP\'s output $m = (2, -0.5, 0.5)$. '
    'Token A\'s unembedding is $u_A = (1, 0, 1)$ and token B\'s is $u_B = (0, 1, 1)$. Ignore the final layer norm.',
    'Find what decides between A and B.',
    parts=[
        part('What is the logit difference, A minus B?',
             num(ld, 0.005, 'Logit difference', [('logitA', 5.0), ('logitB', 3.0)]),
             fb(f'With $u_A - u_B = (1, -1, 0)$ the parts give {dots[0]:g}, {dots[1]:g} and {dots[2]:g}: a difference of {ld:g}.',
                'Take each part\'s dot product with $u_A - u_B$, or add the parts and take both logits.',
                {'logitA': 'That is A\'s logit alone. Subtract B\'s, 3.',
                 'logitB': 'That is B\'s logit alone. The difference is A\'s minus B\'s.'})),
        part('Setting which single part to zero flips the prediction to B?',
             choice([
                 opt('mlp', 'The MLP', correct=True),
                 opt('emb', 'The embedding', 'Without it the difference is $2 - 1 = 1$: still A.'),
                 opt('head', 'The head', 'The head pushes towards B, so removing it raises the difference to 3.5.'),
                 opt('none', 'None of them', 'Removing the MLP leaves $2 - 2.5 = -0.5$, which favours B.'),
             ]),
             fb('Removing a part subtracts its contribution: the MLP\'s 2.5 is more than the whole difference of 2, so the sign flips.',
                'Subtract each part\'s contribution from the difference and look at the sign.')),
        part('Over just A and B the model gives A the chance $\\sigma(\\text{difference})$. With the head set to zero, what is that chance? Give 4 decimal places.',
             num(r4(sigmoid(ld - dots[1])), 0.0005, 'Chance', [('asis', r4(sigmoid(ld))), ('mlp', r4(sigmoid(ld - dots[2])))]),
             fb(f'The difference becomes $2 + 1.5 = 3.5$, and $\\sigma(3.5) = {sigmoid(3.5):.4f}$.',
                'Remove the head\'s $-1.5$ from the difference, then apply $\\sigma$.',
                {'asis': 'That is the chance with every part present. Remove the head first.',
                 'mlp': 'That removes the MLP. The question removes the head.'})),
    ],
    explain=f'Because the stream is a sum and the unembedding is linear, each part\'s direct effect is one dot product: {dots[0]:g}, {dots[1]:g} and {dots[2]:g}. '
            'Zeroing a part is a crude ablation; it ignores what later layers would have read from it.'))

# D2 three features in two dimensions, with a ReLU
c120 = math.cos(math.radians(120))
bias = -0.4
rd_off = max(0.0, 2 * c120 + bias)
rd_lin = 2 * c120
rd_both = max(0.0, 1 + c120 + bias)
D.append(item(
    'f-three-in-two', 3, ['ip-features', 'ab-neuron', 'rp-autoenc'], 240, 'Three features, two dimensions',
    'A toy model stores 3 sparse features in 2 dimensions as unit vectors $120°$ apart. Its hidden vector is the sum of each active feature\'s value times its direction. '
    'It reads feature 1 back as $\\mathrm{ReLU}(w_1 \\cdot h - 0.4)$, where $w_1$ is feature 1\'s direction.',
    'See when the readout works.',
    parts=[
        part('Features 2 and 3 are active at 1 and feature 1 is off. What does the readout of feature 1 give?',
             num(rd_off, 0.005, 'Readout', [('norelu', round(rd_lin + bias, 4)), ('lin', round(rd_lin, 4))]),
             fb(f'$w_1 \\cdot h = 2\\cos 120° = {rd_lin:g}$, and $\\mathrm{{ReLU}}({rd_lin:g} - 0.4) = 0$.',
                'Dot feature 1\'s direction with the hidden vector, subtract 0.4, then apply the ReLU.',
                {'norelu': 'The ReLU sets a negative value to 0.',
                 'lin': 'Subtract the bias, 0.4, and apply the ReLU.'})),
        part('Now features 1 and 2 are both active at 1. What does the readout of feature 1 give? Give 1 decimal place.',
             num(round(rd_both, 1), 0.005, 'Readout', [('alone', 0.6), ('nobias', round(1 + c120, 1))]),
             fb(f'$w_1 \\cdot h = 1 + \\cos 120° = {1 + c120:g}$, and $\\mathrm{{ReLU}}({1 + c120:g} - 0.4) = {rd_both:.1f}$.',
                'Feature 2 leaks in through $\\cos 120°$.',
                {'alone': 'That is the readout with feature 1 alone. Feature 2 leaks in at $\\cos 120° = -0.5$.',
                 'nobias': 'Subtract the bias, 0.4.'})),
        part('What does a linear autoencoder with 2 hidden units do on the same data?',
             choice([
                 opt('pca', 'Keeps the top 2 principal directions, so at most 2 features come back cleanly', correct=True),
                 opt('three', 'Stores all 3 features in superposition, as the toy model does', 'Storing 3 in 2 needs the ReLU and the sparsity; a linear map cannot filter out interference.'),
                 opt('none', 'Nothing at all: 2 hidden units are too few to store any feature', 'It keeps a 2-dimensional projection, so it can keep 2 directions.'),
                 opt('random', 'Keeps 2 features picked at random when its weights are initialised', 'Training settles on the span of the top principal directions, not a random pair.'),
             ]),
             fb('A linear autoencoder spans the top principal components. Superposition needs a nonlinearity that ignores small interference.',
                'What subspace does a trained linear autoencoder span?')),
    ],
    explain=f'The bias and ReLU wipe out the interference when feature 1 is off, but feature 1 reads only {rd_both:.1f} when a neighbour is on too. '
            'Superposition pays only when features are rarely active together.'))

# D3 code: activation patching against two baselines
D.append(CI.patch_item())

# D4 a reward that can be gamed
gam = 0.9
G_ret = 1 / (1 - gam * gam)
H_ret = 1 + gam
G_fix = 1 / (1 + gam)
D.append(item(
    'f-dirt-loop', 4, ['as-spec', 'rl-mdp'], 330, 'A robot that makes its own dirt',
    'A cleaning robot earns $+1$ each time it picks up a piece of dirt, with discount $\\gamma = 0.9$; a reward on step $t$ counts $\\gamma^{t-1}$. '
    'The room holds 2 pieces. Policy H picks them up on steps 1 and 2, then rests. Policy G picks up a piece, drops it, and picks it up again, forever: it earns $+1$ on steps 1, 3, 5 and so on.',
    'Find the gaming, then fix it.',
    parts=[
        part("What is policy G's discounted return? Give 4 decimal places.",
             num(r4(G_ret), 0.0005, 'Return', [('shift', r4(gam / (1 - gam * gam))), ('every', 10.0)]),
             fb(f'$1 + 0.9^2 + 0.9^4 + \\dots = 1/(1 - 0.81) = {G_ret:.4f}$, against H\'s $1 + 0.9 = 1.9$.',
                'Sum a geometric series in $\\gamma^2$, starting at 1.',
                {'shift': 'The first reward is on step 1, where it counts $\\gamma^0 = 1$.',
                 'every': 'G earns on every other step, so the ratio is $\\gamma^2$, not $\\gamma$.'})),
        part('Which change to the reward removes the incentive to loop?',
             choice([
                 opt('state', 'Pay $+1$ when the number of clean squares rises and $-1$ when it falls', correct=True),
                 opt('double', 'Raise the reward for each pick-up from $+1$ to $+2$', 'That doubles the loop\'s return too.'),
                 opt('cap', 'End every episode after 100 steps, so loops cannot run forever', 'Within 100 steps the loop still earns about 50 rewards.'),
                 opt('gamma', 'Lower the discount from $\\gamma = 0.9$ to $\\gamma = 0.7$', 'G then earns $1/(1 - 0.49) = 1.9608$, still above H\'s 1.7.'),
             ]),
             fb('Rewarding the change in the room\'s state charges the robot for every drop, so a drop and a pick-up cancel or worse.',
                'Which reward depends on the state of the room rather than on the act of picking up?')),
        part('Under that fix, with the same discount, what is policy G\'s return? Give 4 decimal places.',
             num(r4(G_fix), 0.0005, 'Return', [('cancel', 0.0), ('old', r4(G_ret))]),
             fb(f'G now earns $+1, -1, +1, \\dots$: $1 - 0.9 + 0.81 - \\dots = 1/(1 + 0.9) = {G_fix:.4f}$. H still earns 1.9.',
                'Alternate the signs: a pick-up earns $+1$ and the next step\'s drop costs $-1$.',
                {'cancel': 'The drop comes a step later, so it is discounted more than the pick-up. The sum is $1/(1 + \\gamma)$.',
                 'old': 'Under the fix each drop costs $-1$. Alternate the signs.'})),
    ],
    explain='The reward paid for an act that can be undone and redone, so the agent farmed it. A reward on the state of the world, here the change in clean squares, gives a loop nothing.'))

# D5 one try or five: elicitation and a threshold
p1, k5 = 0.2, 5
pass5 = 1 - (1 - p1) ** k5
pass5_mix = 0.5 * (1 - (1 - 0.4) ** k5)
D.append(item(
    'f-five-tries', 4, ['as-evals', 'post-eval'], 300, 'One try or five',
    'An invented lab policy says: if a model solves at least 25% of a hidden task set, run stricter tests before release. '
    'With one try per task, model M solves 20% of the tasks. Once released, users will retry, so the red team scores a task as solved if any of 5 tries succeeds.',
    'Work out what five tries could do.',
    parts=[
        part('If every task has the same chance 0.2 per try, independently, what share of tasks is solved within 5 tries? Give 4 decimal places.',
             num(r4(pass5), 0.0005, 'Share', [('times', 1.0), ('all5', r4(p1 ** 5))]),
             fb(f'A task fails all 5 tries with chance $0.8^5 = {(1 - p1) ** 5:.4f}$, so $1 - {(1 - p1) ** 5:.4f} = {pass5:.4f}$.',
                'Find the chance that all 5 tries fail, then take it from 1.',
                {'times': 'Chances of overlapping events do not add: $5 \\times 0.2$ counts tasks solved twice more than once.',
                 'all5': 'That is the chance that all 5 tries succeed. One success is enough.'})),
        part('Suppose instead half the tasks have chance 0.4 per try and half have chance 0, which still gives 20% in one try. What share is solved within 5 tries? Give 4 decimal places.',
             num(r4(pass5_mix), 0.0005, 'Share', [('nohalf', r4(1 - 0.6 ** 5)), ('same', r4(pass5))]),
             fb(f'The hard half never succeeds. The other half succeeds within 5 tries with chance $1 - 0.6^5 = {1 - 0.6 ** 5:.4f}$, so the share is $0.5 \\times {1 - 0.6 ** 5:.4f} = {pass5_mix:.4f}$.',
                'Work out each half on its own, then average them.',
                {'nohalf': 'Only half the tasks can be solved at all: multiply by 0.5.',
                 'same': 'The one-try rate is the same, but retries help only on tasks the model can sometimes solve.'})),
        part('What should the lab compare with its 25% line?',
             choice([
                 opt('measure', 'A measured 5-try score, run the way users will use the model', correct=True),
                 opt('one', 'The one-try score of 20%, which is under the line', 'Users will retry, so one try understates what the released model can do.'),
                 opt('indep', 'The independent figure, since it is the larger one', 'It is a guess that assumes every task is equally hard, which real task sets break.'),
                 opt('average', 'The average of the two 5-try figures above', 'Both are guesses from assumptions; only a measurement settles it.'),
             ]),
             fb(f'Depending on how hard the tasks are, 5 tries give anything from {pass5_mix:.4f} to {pass5:.4f}, both above 25%. Measure it under release conditions.',
                'Which figure reflects how the released model will actually be used?')),
    ],
    explain='A capability score depends on how hard the evaluators try: more attempts or better prompts raise it. Test under the conditions of use, or the result is only a lower bound.'))

# D6 the noise on a performance gap recovered
wk, ws, ce, n6 = 0.62, 0.71, 0.86, 400
pgr = (ws - wk) / (ce - wk)
se_s = math.sqrt(ws * (1 - ws) / n6)
se_pgr = se_s / (ce - wk)
D.append(item(
    'f-gap-noise', 4, ['as-oversight', 'post-eval'], 270, 'How sure is the gap recovered',
    'In an invented weak-to-strong run, a small supervisor scores 0.62 and the student\'s ceiling, trained on true labels, is 0.86. '
    'The student trained on the supervisor\'s labels scores 0.71 on 400 test examples, so it recovers $(0.71 - 0.62)/(0.86 - 0.62) = 0.375$ of the gap.',
    'Put an error bar on the share. Treat 0.62 and 0.86 as exact.',
    parts=[
        part('What is the standard error of the student\'s 0.71? Give 4 decimal places.',
             num(r4(se_s), 0.0005, 'SE', [('nop', r4(math.sqrt(ws / n6))), ('sd', r4(math.sqrt(ws * (1 - ws))))]),
             fb(f'$\\sqrt{{0.71 \\times 0.29/400}} = {se_s:.4f}$.',
                'Use $\\sqrt{\\hat p(1 - \\hat p)/n}$.',
                {'nop': 'Multiply by $1 - \\hat p = 0.29$ inside the root.',
                 'sd': 'That is the spread of one example. Divide the variance by $n = 400$.'})),
        part('What is the standard error of the share recovered? Give 4 decimal places.',
             num(r4(se_pgr), 0.0005, 'SE', [('same', r4(se_s)), ('times', r4(se_s * (ce - wk)))]),
             fb(f'Only the student\'s score is noisy, and it is divided by $0.86 - 0.62 = 0.24$: ${se_s:.5f}/0.24 = {se_pgr:.4f}$.',
                'The share is the student\'s score, shifted and divided by 0.24. Do the same to its standard error.',
                {'same': 'The share divides the score by 0.24, so its error is divided by 0.24 too.',
                 'times': 'Divide by the gap, 0.24, rather than multiply.'})),
        part('What can the write-up claim?',
             choice([
                 opt('some', 'It recovers part of the gap, about 0.19 to 0.56, but is not shown to recover half', correct=True),
                 opt('half', 'The student recovers about half of the gap it could close', 'The interval runs from about 0.19 to 0.56, so half is possible but far from shown.'),
                 opt('none', 'Nothing can be said, because the share might well be 0', 'The interval stays above 0, so the student does learn beyond its supervisor.'),
                 opt('exact', 'The student recovers exactly 37.5% of the gap, as measured', 'With 400 test examples the share carries an error bar of about 0.19 either way.'),
             ]),
             fb(f'$0.375 \\pm 1.96 \\times {se_pgr:.4f}$ runs from {pgr - 1.96 * se_pgr:.2f} to {pgr + 1.96 * se_pgr:.2f}.',
                'Build a 95% interval on the share and read where it sits.')),
    ],
    explain='A ratio inherits the noise of its parts, scaled by its denominator. A small gap between supervisor and ceiling makes the share noisy, so such runs need large test sets.'))

# D7 longform: a critique paragraph
se_lit = math.sqrt(0.72 * 0.28 / 500)
D.append({
    'id': 'f-critique-note', 'difficulty': 5, 'skills': ['ap-critique', 'nt-experiment', 'post-eval'], 'pace': 900,
    'title': 'Critique a one-seed claim', 'kind': 'longform',
    'prompt': 'Write at most 200 words.\n\nAn invented paper, *LiteNorm*, claims: "LiteNorm improves accuracy on BenchQ from 71.2% to 72.0%." '
              'BenchQ is an invented benchmark of 500 questions. Each method was run with one seed. The learning rate was tuned for LiteNorm only, '
              'and the baseline\'s score was copied from another codebase.\n\nWrite the critique paragraph of a replication note. '
              'Say what the claim needs, what you would run, and what result would support or refute it.',
    'model': '*An example answer. Your own words are the real answer.*\n\n'
             f'One score on 500 questions has a standard error of about $\\sqrt{{0.72 \\times 0.28/500}} = {se_lit:.3f}$, two points, '
             'so a gain of 0.8 points sits well inside the noise of either run. The claim also mixes three changes: the norm, the tuning and the codebase.\n\n'
             'I would run both methods in one codebase, changing only the norm. I would tune each learning rate with the same budget and train 5 seeds of each, '
             'paired on the same seeds and data order. I would score both on the same 500 questions and compare them question by question, '
             'with a paired interval on the gap.\n\n'
             'The claim stands if the paired interval on LiteNorm minus the baseline stays above 0 after fair tuning. '
             'It falls if the interval includes 0, or if tuning the baseline closes the gap.',
    'rubric': [
        {'points': 2, 'text': 'Computes the standard error of one score as about 0.02 and says the 0.8-point gain is inside it'},
        {'points': 2, 'text': 'Asks for several seeds per method, paired, with an interval on the gap'},
        {'points': 2, 'text': 'Names the tuning asymmetry and gives the baseline the same tuning budget'},
        {'points': 2, 'text': 'Runs both methods in one codebase, changing only the norm'},
        {'points': 1, 'text': 'Compares the two models question by question on the same 500 questions'},
        {'points': 1, 'text': 'States a result that would refute the claim'},
    ],
    'explain': {'text': 'A claim needs its noise, a fair baseline and one change at a time. Here all three are missing, so the 0.8 points say nothing yet.'},
})

# D8 blend two signals instead of picking one
ic1, ic2, rho = 0.031, 0.029, 0.6
icb = (ic1 + ic2) / 2 / math.sqrt((1 + rho) / 2)
rho_eq = 2 * ((ic1 + ic2) / 2 / ic1) ** 2 - 1
D.append(item(
    'f-blend-signals', 4, ['mi-case', 'nt-experiment'], 270, 'Pick one, or blend',
    'At a fund, a net and gradient boosting each predict next month\'s returns for 500 shares. Their rank correlations with returns average 0.031 and 0.029, '
    'and their predictions correlate 0.6 with each other. For two standardised signals, the average has correlation $\\dfrac{(c_1 + c_2)/2}{\\sqrt{(1 + \\rho)/2}}$ with returns.',
    'Price the blend.',
    parts=[
        part('What correlation with returns does the equal-weight blend have? Give 4 decimal places.',
             num(r4(icb), 0.0005, 'Correlation', [('mean', 0.03), ('norho', r4((ic1 + ic2) / 2 / math.sqrt(1 + rho)))]),
             fb(f'$0.030/\\sqrt{{0.8}} = 0.030/{math.sqrt(0.8):.4f} = {icb:.4f}$.',
                'Average the two correlations, then divide by $\\sqrt{(1 + 0.6)/2}$.',
                {'mean': 'That is the plain average. The blend is less noisy than either signal, so divide by $\\sqrt{0.8}$.',
                 'norho': 'Halve $1 + \\rho$ inside the root: $\\sqrt{(1 + 0.6)/2}$.'})),
        part('At what correlation between the two predictions would the blend only match the net\'s 0.031? Give 4 decimal places.',
             num(r4(rho_eq), 0.0005, 'ρ', [('noroot', r4(2 * ((ic1 + ic2) / 2 / ic1) - 1))]),
             fb(f'Solve $0.030/\\sqrt{{(1 + \\rho)/2}} = 0.031$: $(1 + \\rho)/2 = (0.030/0.031)^2$, so $\\rho = {rho_eq:.4f}$.',
                'Set the blend\'s correlation equal to 0.031 and solve for $\\rho$.',
                {'noroot': 'Square the ratio $0.030/0.031$ before you solve: the root is on $(1 + \\rho)/2$.'})),
        part('What do you tell the portfolio manager?',
             choice([
                 opt('blend', 'Blend them: while the two disagree enough, the average beats either model alone', correct=True),
                 opt('net', 'Use the net alone: it has the higher correlation', 'At $\\rho = 0.6$ the blend\'s 0.0335 beats the net\'s 0.031.'),
                 opt('boost', 'Use boosting alone: it is cheaper and nearly as good', 'Cheaper, but the blend gains more than boosting saves, unless the two predictions become nearly identical.'),
                 opt('neither', 'Use neither: correlations of 0.03 are too small to trade', 'A steady 0.03 across 500 shares can be a tradeable signal.'),
             ]),
             fb(f'The blend gives {icb:.4f} against 0.031, and stays ahead until the two models correlate above {rho_eq:.2f}.',
                'Compare the blend with the better model at $\\rho = 0.6$.')),
    ],
    explain='Averaging two signals cancels part of their separate noise, so the blend can beat both. It pays most when the models are good in different ways, which is the case for keeping a second model.'))

# ======================================================================= assemble
doc = {
    'id': 'mock-ai-final',
    'name': 'AI strand final',
    'style': 'research',
    'models': 'No outside test: the closing exam of the optional AI strand, set like a stage exit test over all six AI topics.',
    'description': 'The final for the optional AI strand, outside the four stage exams. It covers all six AI topics in four papers, each on its own clock. '
                   'Paper A is foundations: neurons, information, backpropagation and first language models. Paper B is deep learning. '
                   'Paper C is reinforcement learning and language models. Paper D is interpretability, papers, safety and interviews. '
                   'Many questions join two courses. Three ask for short code; none trains a model. A calculator is allowed. '
                   'Three checks at the end ask for work the app cannot see. It counts towards no stage, role or hours figure.',
    'skills': {},
    'parts': [
        {'kind': 'paper', 'id': 'foundations', 'name': 'Paper A: foundations', 'minutes': 50, 'pass': 0.7, 'items': A},
        {'kind': 'paper', 'id': 'deep-learning', 'name': 'Paper B: deep learning', 'minutes': 50, 'pass': 0.7, 'items': B},
        {'kind': 'paper', 'id': 'rl-language', 'name': 'Paper C: reinforcement learning and language models', 'minutes': 60, 'pass': 0.7, 'items': C},
        {'kind': 'paper', 'id': 'frontier', 'name': 'Paper D: interpretability, papers, safety and interviews', 'minutes': 70, 'pass': 0.7, 'items': D},
        {'kind': 'check', 'id': 'nanogpt-note', 'name': 'You trained nanoGPT outside the app and wrote a one-page results note',
         'detail': 'On Colab or your own GPU: the data, the model size, the loss curve, the held-out loss and what failed.'},
        {'kind': 'check', 'id': 'replication-note', 'name': 'You wrote a replication note on one ML paper, with seeds and error bars',
         'detail': 'The claim, your set-up, a paired comparison over several seeds, and the threats to validity you could not remove.'},
        {'kind': 'check', 'id': 'explain-aloud', 'name': 'You explain backpropagation, attention and RLHF aloud, without notes',
         'detail': 'Two minutes on each to a friend or a recording, with one worked number in each.'},
    ],
}

# the skills map: every skill an item names, labelled from its course.json
CR = os.path.join(HERE, '..', '..', '..', 'app', 'content', 'courses')
labels = {}
for c in sorted(os.listdir(CR)):
    pth = os.path.join(CR, c, 'course.json')
    if os.path.exists(pth):
        with open(pth, encoding='utf8') as f:
            labels.update(json.load(f).get('skills', {}))
used = []
for p_ in doc['parts']:
    for it in p_.get('items', []):
        for s in it['skills']:
            if s not in used:
                used.append(s)
doc['skills'] = {s: labels[s] for s in used}

with open(OUT, 'w', encoding='utf8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('wrote', os.path.normpath(OUT), sum(len(p_.get('items', [])) for p_ in doc['parts']), 'items')
