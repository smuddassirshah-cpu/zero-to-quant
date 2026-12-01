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
        opt('any', '$a = 1$, $b = 0$, $c = -0.25$', 'With $b = 0$ the output copies $h_1$: it fires whenever at least one input is 1.'),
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

# A3 a unigram and a bigram model of trade sides, and what separates them
pc = {('B', 'B'): 36, ('B', 'S'): 12, ('S', 'B'): 12, ('S', 'S'): 20}
npairs = sum(pc.values())
nxt = {y: sum(v for (x, y2), v in pc.items() if y2 == y) for y in 'BS'}
row = {x: sum(v for (x2, y), v in pc.items() if x2 == x) for x in 'BS'}
Hu = H([nxt['B'] / npairs, nxt['S'] / npairs])
hrow = {x: H([pc[(x, y)] / row[x] for y in 'BS']) for x in 'BS'}
Hb = sum(row[x] / npairs * hrow[x] for x in 'BS')
Hj = H([v / npairs for v in pc.values()])
mi_ = Hu - Hb
bias_ = 1 / (2 * npairs * LN2)
A.append(item(
    'f-pair-gain', 4, ['mk-bigram', 'mk-loss', 'if-mutual'], 300, 'What the last trade tells you',
    'A desk logs each trade as a buy `B` or a sell `S`. Read as overlapping pairs, a log of 81 trades gives 80 pairs. '
    'After a buy, a buy follows 36 times and a sell 12 times; after a sell, a buy follows 12 times and a sell 20 times. '
    'Two models are fit by counting, with no smoothing: a unigram model that ignores the last trade, and a bigram model that reads it.',
    'Score both models on the 80 trades they predict.',
    parts=[
        part("What is the unigram model's mean loss per trade, in bits? Give 4 decimal places.",
             num(r4(Hu), 0.0005, 'Bits', [('nats', r4(Hu * LN2)), ('even', 1.0)]),
             fb(f'The 80 predicted trades hold 48 buys and 32 sells, so the model says 0.6 and 0.4. Its loss is $-0.6\\log_2 0.6 - 0.4\\log_2 0.4 = {Hu:.4f}$ bits.',
                'Count the buys and sells among the second trades of the pairs, then take the entropy of those shares.',
                {'nats': 'That is in nats. Use $\\log_2$ for bits.',
                 'even': 'Buys and sells are not equally common: 48 of the 80 predicted trades are buys.'})),
        part("What is the bigram model's mean loss per trade on the same 80 pairs, in bits? Give 4 decimal places.",
             num(r4(Hb), 0.0005, 'Bits', [('rowavg', r4((hrow['B'] + hrow['S']) / 2)), ('joint', r4(Hj))]),
             fb(f'After a buy it says 0.75 and 0.25; after a sell, 0.375 and 0.625. The rows cost {hrow["B"]:.4f} and {hrow["S"]:.4f} bits, weighted by 48 and 32 pairs: {Hb:.4f}.',
                "Find each row's chances, then weight each row's entropy by how many pairs start with it.",
                {'rowavg': 'Weight the two rows by their pair counts, 48 and 32, not equally.',
                 'joint': 'That is the entropy of a whole pair. The loss scores the second trade given the first.'})),
        part('The loss falls from part 1 to part 2. What is that drop?',
             choice([
                 opt('mi', 'The mutual information between one trade and the next', correct=True),
                 opt('cond', 'The entropy of the next trade given the last one, $H(X_{t+1} \\mid X_t)$', 'That is the bigram loss itself, part 2. The drop is the plain entropy minus it.'),
                 opt('joint', 'The entropy of a whole pair of trades, $H(X_t, X_{t+1})$', f'That is {Hj:.4f} bits, larger than either loss.'),
                 opt('bias', 'Plug-in bias from counting: on new trades the drop would vanish', f'On 80 pairs a 2 by 2 table\'s plug-in bias is near {bias_:.3f} bits, far below the drop.'),
             ]),
             fb(f'It is $I(X_t; X_{{t+1}})$, about {mi_:.3f} bits: the entropy of a trade minus its entropy once the last trade is known.',
                'Write each loss as an entropy, then ask what their difference is called.')),
    ],
    explain="A counted bigram's loss on its own pairs is the entropy of a trade given the last one, and a unigram's is the plain entropy. "
            'Their gap is the mutual information of neighbours: all that one more symbol of context can buy.'))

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

# A5 two models of a feed, averaged
pp = [0.5, 0.3, 0.2]
q1 = [0.25, 0.25, 0.5]
q2 = [0.6, 0.3, 0.1]
qm = [(a + b) / 2 for a, b in zip(q1, q2)]


def CEb(p_, q_):
    return sum(a * -math.log2(b) for a, b in zip(p_, q_))


CE1, CE2, CEm = CEb(pp, q1), CEb(pp, q2), CEb(pp, qm)
Hp = H(pp)
A.append(item(
    'f-mixed-model', 3, ['if-cross', 'mk-loss', 'mk-eval'], 210, 'Two models, averaged',
    'A price feed holds digits, spaces and letters with frequencies 0.5, 0.3 and 0.2. A model trained on prose predicts them with chances 0.25, 0.25 and 0.5; '
    f'a model trained on an older feed predicts 0.6, 0.3 and 0.1. On the feed the first loses 1.8 bits a symbol and the second {CE2:.4f}. '
    'A third model averages the two models\' chances for each symbol.',
    'Score the average.',
    parts=[
        part("What is the averaged model's loss on the feed, in bits per symbol? Give 4 decimal places.",
             num(r4(CEm), 0.0005, 'Bits', [('avgloss', r4((CE1 + CE2) / 2)), ('nats', r4(CEm * LN2))]),
             fb(f'The averaged chances are 0.425, 0.275 and 0.3. Weighted by the feed: $-(0.5\\log_2 0.425 + 0.3\\log_2 0.275 + 0.2\\log_2 0.3) = {CEm:.4f}$ bits.',
                "Average the two models' chances symbol by symbol, then score that model on the feed.",
                {'avgloss': "That averages the two losses. Average the chances first, then take the loss.",
                 'nats': 'That is in nats. Use $\\log_2$ for bits.'})),
        part('How many bits per symbol does the averaged model lose to the best possible model of the feed? Give 4 decimal places.',
             num(r4(CEm - Hp), 0.0005, 'Bits', [('entropy', r4(Hp)), ('first', r4(CE1 - Hp))]),
             fb(f"The feed's entropy is {Hp:.4f} bits, so the averaged model loses ${CEm:.4f} - {Hp:.4f} = {CEm - Hp:.4f}$ bits a symbol.",
                "Subtract the feed's entropy from the averaged model's loss.",
                {'entropy': "That is the feed's entropy, the best any model can do. Subtract it from the loss.",
                 'first': "That is the prose model's excess. Use the averaged model's loss."})),
        part('The average beats both models here. Which statement holds for every feed and every pair of models?',
             choice([
                 opt('mean', "Its loss is never above the average of the two models' losses", correct=True),
                 opt('both', 'Its loss is always below the loss of each of the two models', 'If one model were exactly right, mixing in the other could only add loss.'),
                 opt('better', 'Its loss is never below the loss of the better of the two models', f"Here {CEm:.4f} is below the second model's {CE2:.4f}."),
                 opt('equal', "Its loss always equals the average of the two models' losses, symbol by symbol", f'Here it is {CEm:.4f} against an average of {(CE1 + CE2) / 2:.4f}.'),
             ]),
             fb('$-\\log_2$ is convex, so the cost of an average chance is at most the average of the two costs, symbol by symbol. '
                'Averaged over the feed, the mixture never does worse than the mean of the two losses.',
                "Compare $-\\log_2$ of an average with the average of the two $-\\log_2$ values.")),
    ],
    explain='Averaging the chances hedges: where one model is badly wrong, the other caps the cost. '
            'That is why an average of language models never scores worse than its members do on average.'))

# A6 a chatbot's units
A.append(item(
    'f-chatbot-units', 2, ['au-checking', 'au-limits'], 90, 'Bytes or bits',
    'You ask a chatbot how long a 1.5 GB file takes to download over a 100 Mbit/s line. It answers 15 seconds, with a confident explanation. A byte is 8 bits.',
    'What should you do with the answer?',
    widget=choice([
        opt('check', 'Estimate it: 1.5 GB is 12,000 megabits, so about 120 s; it mixed up bytes and bits', correct=True),
        opt('close', 'Accept it: 1.5 GB is 1,500 MB, and 1,500 over 100 a second is 15 s, so the sum checks out', 'That divides megabytes by megabits a second. A byte is 8 bits, so the download takes 8 times as long.'),
        opt('again', 'Ask it to check its working, and keep whatever answer it gives the second time', 'It may repeat the slip or swap it for another. A sum this short is quicker to estimate yourself.'),
        opt('vary', 'Accept it, since download speeds vary and no figure here can be exact', 'Speeds vary a little; a factor of 8 is a wrong unit, not noise.'),
    ]),
    feedback=fb('$1.5 \\times 8 = 12$ gigabits, or 12,000 megabits, at 100 a second: 120 s. The chatbot divided megabytes by megabits a second.',
                'Which option checks the figure with an estimate of your own?'),
    explain='A chatbot writes likely text, and units are an easy place for a likely sum to go wrong. A rough estimate of your own catches a factor of 8 at once.'))

# A7 an assistant that never stops
A.append(item(
    'f-never-stops', 3, ['au-making', 'post-sft'], 120, 'It writes the next question too',
    'After fine-tuning on chats, an assistant answers well but keeps going: after its reply it writes a new user question and answers that too. '
    'Each training example ended its reply with the end marker `<|end|>`.',
    'What is the most likely fault in the fine-tuning?',
    widget=choice([
        opt('mask', 'The loss mask left out the end marker, so the model never learned to emit it', correct=True),
        opt('pretrain', 'The base model had seen too little pretraining text before the fine-tuning began', 'Pretraining teaches language, not where a chat turn ends; the fault is in the chat data\'s loss.'),
        opt('temp', 'Its replies were sampled at too low a temperature in the chats it was tested on', 'Temperature reshapes the next-token chances; it cannot add a stop the model never learned.'),
        opt('rlhf', 'It still needs a reward model and RLHF before it can learn to stop', 'Stopping is taught by fine-tuning on replies that end with the marker, before any reward model.'),
    ]),
    feedback=fb('The marker must carry loss like the reply\'s other tokens. Masked out, it is never a target, so the model never learns to stop.',
                'Which token tells the model the turn is over, and was it ever a target?'),
    explain='Supervised fine-tuning teaches the format of a reply, its tone and when to stop. A base model continues documents; the end marker is how an assistant learns to hand back the turn.'))

# A8 code: the entropy of a softmax policy in bits, and its gradient
A.append(CI.ent_item())

# ======================================================================= Paper B: deep learning (2.7)
B = []

# B1 Adam's running average of squared gradients in bf16
def bf16_near(x):
    """Round to the nearest bf16 number in [1, 2), ties to the even neighbour (grid 2^-7)."""
    k = x * 128
    lo = math.floor(k)
    if k - lo > 0.5 or (k - lo == 0.5 and lo % 2 == 1):
        lo += 1
    return lo / 128


t_pass = math.ceil(math.log(0.75) / math.log(0.999))
vb = 1.0
for _ in range(1000):
    vb = bf16_near(0.999 * vb + 0.001 * 2.0)
v_exact = 2 - 0.999 ** 1000
g_move = 1 + 2 ** -8 / 0.001
B.append(item(
    'f-bf16-moment', 3, ['nt-optim', 'gpt-hardware'], 240, 'A running average that cannot move',
    'Adam keeps a running average of each squared gradient, $v \\leftarrow 0.999\\,v + 0.001\\,g^2$, and divides each step by $\\sqrt v$. '
    'One weight has $v = 1$, and from now on its squared gradient is $g^2 = 2$ at every step. '
    'In bf16, numbers between 1 and 2 are $2^{-7} = 0.0078125$ apart; rounding goes to the nearest, and a tie goes to the even neighbour.',
    'Follow $v$ stored two ways.',
    parts=[
        part('Kept in float32, treated here as exact, $v = 2 - 0.999^t$ after $t$ steps. After how many steps does $v$ first pass 1.25?',
             num(t_pass, 0, 'Steps', [('floor', t_pass - 1), ('linear', 250)]),
             fb(f'$0.999^t < 0.75$ needs $t > \\ln 0.75/\\ln 0.999 = {math.log(0.75) / math.log(0.999):.2f}$, so the first whole step is {t_pass}.',
                'Solve $2 - 0.999^t > 1.25$ with logs.',
                {'floor': f'At {t_pass - 1} steps $v$ is still {2 - 0.999 ** (t_pass - 1):.5f}. Round up.',
                 'linear': 'That adds 0.001 a step. The gap to 2 shrinks by a factor of 0.999 each step, so the steps get smaller.'})),
        part('Kept in bf16 and rounded after every step, what is $v$ after 1,000 steps?',
             num(vb, 1e-7, 'v', [('exact', round(v_exact, 4), 0.0005), ('onegrid', 1.0078125)]),
             fb('One step gives $0.999 + 0.002 = 1.001$, nearer 1 than 1.0078125, so it rounds back to 1. Every step is lost and $v$ stays at 1.',
                'Round after the first step and see where it lands.',
                {'exact': 'That is the exact value. In bf16 each step is rounded before the next.',
                 'onegrid': 'A change of 0.001 is less than half the gap, so $v$ never reaches the next bf16 number.'})),
        part('Starting from $v = 1$ in bf16, above what value of $g^2$ does $v$ move on the first step? Give 5 decimal places.',
             num(g_move, 0.00001, 'g²', [('fullgap', 1 + 2 ** -7 / 0.001), ('nominus', 2 ** -8 / 0.001)]),
             fb('The change is $0.001(g^2 - 1)$, and it must pass half the gap, $2^{-8} = 0.00390625$: $g^2 > 1 + 3.90625 = 4.90625$. At exactly that value the tie goes to the even neighbour, 1.',
                'Write the change in $v$ for one step and set it against half the gap.',
                {'fullgap': 'A change past half the gap already rounds up. Use half of 0.0078125.',
                 'nominus': 'The change is $0.001(g^2 - v)$, with $v = 1$: it is not $0.001\\,g^2$.'})),
        part("What does this do to a bf16 Adam?",
             choice([
                 opt('stale', 'Its $v$ stays at an old value, so its steps stop tracking the gradients', correct=True),
                 opt('faster', 'It adapts faster than float32, since rounding exaggerates every change in $v$', 'Changes below half the gap are dropped, not exaggerated: $v$ does not move at all.'),
                 opt('none', 'Nothing much happens: bf16 rounding matters for the weights, not for the running averages', 'The running average is stored too, and with a factor of 0.999 it changes by less than half a gap a step.'),
                 opt('lr', 'A larger learning rate would let $v$ move again under bf16 rounding', "The learning rate scales the weight's step; the update of $v$ depends only on 0.999 and the gradients."),
             ]),
             fb('Frozen at 1 while $g^2$ is 2, Adam divides by 1 instead of nearly $\\sqrt 2$, and would go on doing so after the gradients change again. '
                'Mixed-precision training keeps both moments in float32 for this reason.',
                'Does $v$ ever change, and what does Adam divide by?')),
    ],
    explain='A running average with factor 0.999 moves a thousandth of the way each step, far less than half of the bf16 gap near 1. '
            "So an optimiser's state needs float32 even when its weights and gradients are in bf16."))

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

# B3 a windowed transformer: scores, cache, loss trend
Td, wd, dd, Ld = 4096, 256, 512, 12
scores_w = sum(range(1, wd + 1)) + (Td - wd) * wd
scores_full = Td * (Td + 1) // 2
cache_b = Ld * wd * 2 * dd * 2
cache_full_b = Ld * Td * 2 * dd * 2
Nw = 12 * Ld * dd * dd
loss_w = 1.7 + 8.0 * Nw ** -0.25
n_half = 2 ** 4


def tex(n):
    return f'{n:,}'.replace(',', '{,}')


B.append(item(
    'f-tiny-budget', 5, ['sqn-block', 'gpt-scale', 'gpt-hardware'], 480, 'A windowed transformer, costed',
    'A transformer has 12 blocks of width $d = 512$ and reads sequences of 4,096 tokens. '
    'Each block has one attention head with a sliding window: a token attends to itself and the tokens before it, at most 256 positions in all, and fewer at the start of a sequence. '
    'Each block holds $12d^2$ weights, and the embeddings are ignored.',
    'Cost its attention and its cache, then predict its loss.',
    parts=[
        part('How many query-key scores does one block compute for one full sequence?',
             num(scores_w, 0, 'Scores', [('full', scores_full), ('flat', wd * Td)]),
             fb(f'The first 256 tokens see 1, 2, up to 256 positions: $256 \\times 257/2 = {tex(sum(range(1, wd + 1)))}$. The other $4{{,}}096 - 256 = {tex(Td - wd)}$ tokens see 256 each: ${tex((Td - wd) * wd)}$. '
                f'Together ${tex(scores_w)}$, about {100 * scores_w / scores_full:.0f}% of the ${tex(scores_full)}$ a full causal head computes.',
                'Add up how many positions each token sees: fewer than 256 at the start, then 256 each.',
                {'full': 'That is a full causal head, $4096 \\times 4097/2$. The window stops each token at 256 positions.',
                 'flat': 'That gives every token 256 positions. The first 255 tokens have fewer to look back at.'})),
        part('Serving, each block caches the keys and values of the last 256 positions, at 2 bytes a number and one head of width 512. How many bytes does the cache hold in all 12 blocks?',
             num(cache_b, 0, 'Bytes', [('fullctx', cache_full_b), ('half', cache_b // 2)]),
             fb(f'One block caches $256 \\times 2 \\times 512 = {tex(wd * 2 * dd)}$ numbers, which is ${tex(wd * 2 * dd * 2)}$ bytes. Twelve blocks hold ${tex(cache_b)}$ bytes.',
                'Multiply the blocks, the positions cached, keys and values, the width and the bytes a number.',
                {'fullctx': 'The cache keeps only the last 256 positions, not all 4,096.',
                 'half': 'That counts keys only, or numbers instead of bytes. Cache keys and values, at 2 bytes each.'})),
        part('Runs at smaller sizes, each trained on about 20 tokens per parameter, fit $L = 1.7 + 8.0\\,N^{-0.25}$ nats per token. What loss does the fit predict for this model, trained the same way? Give 3 decimal places.',
             num(round(loss_w, 3), 0.002, 'Nats', [('noE', round(loss_w - 1.7, 3))]),
             fb(f'$N = 12 \\times 12 \\times 512^2 = {tex(Nw)}$ and $N^{{0.25}} = {Nw ** 0.25:.3f}$, so $L = 1.7 + 8.0/{Nw ** 0.25:.3f} = {loss_w:.3f}$.',
                'Count the weights, $12 L d^2$, and put them into the fit.',
                {'noE': 'That is the reducible part only. Add the floor, 1.7.'})),
        part('On the same fit, how many times as many weights would halve the reducible loss, the part above 1.7? Give a whole number.',
             num(n_half, 0, 'Times', [('twice', 2), ('four', 4)]),
             fb('Multiplying $N$ by $k$ multiplies the reducible loss by $k^{-0.25}$. Setting $k^{-0.25} = 1/2$ gives $k = 2^4 = 16$.',
                'Find $k$ so that $k^{-0.25}$ is $1/2$.',
                {'twice': f'Doubling $N$ multiplies the reducible loss by $2^{{-0.25}} = {2 ** -0.25:.2f}$, not $1/2$.',
                 'four': f'Four times the weights multiplies it by $4^{{-0.25}} = {4 ** -0.25:.2f}$, not $1/2$.'})),
    ],
    explain='A sliding window caps both the scores and the cache at the window, however long the sequence. '
            f'On the fit, halving the reducible loss takes {n_half} times the weights.'))

# B4 accuracy on the photos each model chose to answer
day = {'sharp': (9000, 0.95), 'base': (6000, 0.96)}
night = {'sharp': (1000, 0.60), 'base': (4000, 0.65)}
# standard error of each within-group gap (baseline minus SharpNet), in points
se_day = 100 * math.sqrt(0.95 * 0.05 / 9000 + 0.96 * 0.04 / 6000)
se_night = 100 * math.sqrt(0.60 * 0.40 / 1000 + 0.65 * 0.35 / 4000)
acc_ans = {k: (day[k][0] * day[k][1] + night[k][0] * night[k][1]) / (day[k][0] + night[k][0]) for k in day}
acc_mix = {k: 0.6 * day[k][1] + 0.4 * night[k][1] for k in day}
lead = 100 * (acc_ans['sharp'] - acc_ans['base'])
lead_mix = 100 * (acc_mix['base'] - acc_mix['sharp'])
B.append(item(
    'f-answered-only', 4, ['nt-experiment', 'ap-read'], 330, 'Scored on what it answered',
    'An invented paper, *SharpNet*, compares its image classifier with a baseline on a test set of 15,000 day photos and 10,000 night photos. '
    'Each model may abstain, and the paper scores only the photos each one answers. SharpNet answers 9,000 day photos, 95% of them right, and 1,000 night photos, 60% right. '
    'The baseline answers 6,000 day photos, 96% right, and 4,000 night photos, 65% right.',
    'Read the table as a reviewer would.',
    parts=[
        part('On the photos each model answered, by how many points does SharpNet lead? Give 1 decimal place.',
             num(round(lead, 1), 0.05, 'Points', [('groupmean', round(100 * ((0.95 + 0.60) / 2 - (0.96 + 0.65) / 2), 1)), ('one', round(100 * acc_ans['sharp'], 1))]),
             fb(f'SharpNet: $(8{{,}}550 + 600)/10{{,}}000 = {100 * acc_ans["sharp"]:.1f}\\%$. Baseline: $(5{{,}}760 + 2{{,}}600)/10{{,}}000 = {100 * acc_ans["base"]:.1f}\\%$. A lead of {lead:.1f} points.',
                'Count each model\'s right answers over the photos it answered.',
                {'groupmean': "That averages the day and night accuracies equally. The paper weights them by the photos each model answered.",
                 'one': "That is SharpNet's accuracy. Subtract the baseline's."})),
        part("Score both on the test set's own mix, 60% day and 40% night. By how many points does the baseline lead? Give 1 decimal place.",
             num(round(lead_mix, 1), 0.05, 'Points', [('sharpmix', round(100 * ((0.9 * 0.96 + 0.1 * 0.65) - acc_ans['sharp']), 1)), ('equal', round(100 * ((0.96 + 0.65) / 2 - (0.95 + 0.60) / 2), 1))]),
             fb(f'SharpNet: $0.6 \\times 95 + 0.4 \\times 60 = {100 * acc_mix["sharp"]:.1f}$. Baseline: $0.6 \\times 96 + 0.4 \\times 65 = {100 * acc_mix["base"]:.1f}$. The baseline leads by {lead_mix:.1f} points.',
                'Weight each model\'s day and night accuracies by 0.6 and 0.4.',
                {'sharpmix': "That puts both on SharpNet's own mix of answered photos. Use the test set's 60% and 40%.",
                 'equal': 'That weights day and night equally. The test set is 60% day.'})),
        part('What does the table support?',
             choice([
                 opt('mix', 'The baseline is better: the lead comes from which photos each model answered', correct=True),
                 opt('sharp', 'SharpNet is better, since it is right more often on the photos that it chooses to answer', 'It chose mostly easy day photos. On day photos and on night photos alike, the baseline is more accurate.'),
                 opt('night', 'SharpNet is better by day, and the baseline is better only by night', 'By day the baseline scores 96% against 95%.'),
                 opt('noise', 'Nothing yet: ten thousand answered photos each are too few to compare', f'Each within-group gap is about 3 standard errors (the day gap 1.0 point on an error of {se_day:.1f}, the night gap 5 points on {se_night:.1f}), so the reversal is not noise.'),
             ]),
             fb(f'Within day and within night the baseline wins, each time by about 3 standard errors, and on a common mix it leads by {lead_mix:.1f} points. The paper should report accuracy and the share answered, group by group.',
                'Compare the two models within each group of photos.')),
    ],
    explain='When two models answer different mixes of easy and hard cases, their overall accuracies compare the mixes as much as the models. '
            'Compare within groups, or reweight to one mix, before you read a headline.'))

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

# B7 setting the bias of a gate
n_half = math.ceil(math.log(0.01) / math.log(0.5))
keep = 0.01 ** (1 / 100)
b_max = math.log((1 - keep) / keep)
z_space = sigmoid(6 + b_max)
B.append(item(
    'f-gate-bias', 3, ['sqn-rnn', 'nt-signal'], 210, "Setting a gate's bias",
    'A gated unit reads a character stream with $h_t = (1 - z_t)\\,h_{t-1} + z_t\\,\\tilde h_t$ and gate $z_t = \\sigma(a_t + b)$. '
    'Inside a word its gate input is $a_t = 0$; on a space it is $a_t = 6$. Going back one step along the direct path scales the gradient by $1 - z_t$.',
    'Choose the bias for a long memory.',
    parts=[
        part('With $b = 0$, after how many steps back inside a word does the factor first fall below 0.01?',
             num(n_half, 0, 'Steps', [('floor', n_half - 1)]),
             fb(f'$1 - \\sigma(0) = 0.5$, and $0.5^{n_half - 1} = {0.5 ** (n_half - 1):.4f}$ while $0.5^{n_half} = {0.5 ** n_half:.4f}$: {n_half} steps.',
                'Find $1 - \\sigma(0)$, then solve $(1 - \\sigma(0))^n < 0.01$.',
                {'floor': f'At {n_half - 1} steps the factor is still {0.5 ** (n_half - 1):.4f}. Round up.'})),
        part('What is the largest bias $b$ that keeps at least 1% of the gradient after 100 steps inside a word? Give 4 decimal places.',
             num(r4(b_max), 0.0005, 'b', [('sign', r4(-b_max)), ('perstep', r4(math.log(0.01 / 0.99)))]),
             fb(f'$(1 - \\sigma(b))^{{100}} \\ge 0.01$ needs $1 - \\sigma(b) \\ge 0.01^{{1/100}} = {keep:.6f}$, so $\\sigma(b) \\le {1 - keep:.6f}$ and $b \\le \\ln({1 - keep:.6f}/{keep:.6f}) = {b_max:.4f}$.',
                'Solve for the factor per step first, then undo the sigmoid with $b = \\ln(z/(1 - z))$.',
                {'sign': 'That keeps the gate open inside words. A long memory needs $\\sigma(b)$ small, so $b$ is negative.',
                 'perstep': 'That keeps 99% per step, not 1% after 100 steps. Take the hundredth root of 0.01.'})),
        part('With that bias, what is the gate $z_t$ on a space? Give 4 decimal places.',
             num(r4(z_space), 0.0005, 'Gate', [('nobias', r4(sigmoid(6))), ('inword', r4(sigmoid(b_max)))]),
             fb(f'$z = \\sigma(6 - {-b_max:.4f}) = \\sigma({6 + b_max:.4f}) = {z_space:.4f}$: on a space the gate opens almost fully.',
                'Add the space\'s input 6 to the bias, then apply $\\sigma$.',
                {'nobias': 'Add the bias to the input before the sigmoid.',
                 'inword': 'That is the gate inside a word. On a space the input is 6.'})),
    ],
    explain='The bias sets how long the unit remembers when nothing happens, and an input can still open the gate at once. '
            'A plain recurrence decays the same way at every step; a gate makes the decay depend on what it reads.'))

# ======================================================================= Paper C: reinforcement learning and language models (2.8, 2.9)
C = []

# C1 the max of noisy action values
from itertools import product as _prod  # noqa: E402


def exp_max(k):
    tot = 0.0
    for signs in _prod((0.5, -0.5), repeat=k):
        tot += max(signs)
    return tot / 2 ** k


em2, em4 = exp_max(2), exp_max(4)
gq = 0.8
C.append(item(
    'f-max-bias', 3, ['rl-td', 'ap-critique'], 210, 'The largest of noisy guesses',
    "Q-learning updates towards the target $r + \\gamma \\max_a Q(s', a)$. In state $s'$ every action is truly worth 0, "
    'but each estimate is off by $+0.5$ or $-0.5$, with equal chance and independently of the others. '
    'Double Q-learning keeps two independent sets of estimates: one chooses the action and the other values it.',
    'Find what the max does to the target, then what the second set does.',
    parts=[
        part("With 2 actions in $s'$, what is the expected value of $\\max_a Q(s', a)$? Give 2 decimal places.",
             num(em2, 0.005, 'Expected max', [('zero', 0.0), ('half', 0.5)]),
             fb(f'The max is $-0.5$ only when both estimates are low, with chance $\\tfrac14$: $\\tfrac34 \\times 0.5 - \\tfrac14 \\times 0.5 = {em2:.2f}$.',
                'List the four equally likely pairs of estimates and average their max.',
                {'zero': 'Each estimate averages 0, but their max does not: it picks the high one.',
                 'half': 'The max is $-0.5$ when both estimates are low.'})),
        part(f"With 4 actions, $r = 0$ and $\\gamma = {gq}$, what is the expected target? Give 2 decimal places.",
             num(round(gq * em4, 2), 0.005, 'Target', [('nogamma', 0.44, 0.005), ('two', round(gq * em2, 2))]),
             fb(f'The max is $-0.5$ only when all 4 are low, with chance $\\tfrac1{{16}}$: $\\tfrac{{15}}{{16}} \\times 0.5 - \\tfrac1{{16}} \\times 0.5 = {em4}$. Times {gq}: {gq * em4:.2f}.',
                'Find the expected max of 4 estimates, then multiply by $\\gamma$.',
                {'nogamma': f'That is the expected max. Multiply by $\\gamma = {gq}$.',
                 'two': 'That uses 2 actions. With 4, the max is low only when all four are.'})),
        part(f"With 4 actions, $r = 0$ and $\\gamma = {gq}$, the first set chooses the action and the second set values it. What is the expected target? Give 2 decimal places.",
             num(0.0, 0.005, 'Target', [('single', round(gq * em4, 2))]),
             fb('Whichever action the first set picks, the second set\'s estimate of it is off by $+0.5$ or $-0.5$ with equal chance, so its mean is 0 and the target is $0 + 0.8 \\times 0 = 0$.',
                'Ask what the second set\'s error on the chosen action averages to, whichever action was chosen.',
                {'single': 'That is the target from one set, the answer to the part above. A second set values the action with an error that no longer follows the choice.'})),
    ],
    explain="The largest of several noisy estimates is biased upwards. "
            "Q-learning then feeds that bias back to every state that leads to $s'$, and an independent second set of estimates removes it."))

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
                 opt('cut', 'It shrinks reply 3\'s advantage, so the step pushes it up less', correct=True),
                 opt('flip', 'It makes reply 3\'s advantage negative, so the step now pushes that reply down', 'Its advantage stays positive, 0.3125; it is only smaller.'),
                 opt('none', 'Nothing at all, because the shared baseline cancels the leash', 'The leash differs from reply to reply, so the baseline cannot cancel it.'),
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
        part(f'A model half the size, trained on twice the tokens, serves the same ${Tm / 1e11:.1f} \\times 10^{{11}}$ tokens as in part 2. What are its training and serving compute together, in units of $10^{{21}}$ FLOPs? Give 2 decimal places.',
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
    explain='A harness that routes by similarity is a retriever, so retrieval metrics score it. Only 5 of 8 requests rank the right tool first, so more than one in three starts with the wrong tool, and the loop must recover.'))

# C7 code: a league of models against one base, with a Bonferroni line
C.append(CI.league_item())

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
                 opt('seen', 'Earlier questions leaked into its training data; trust the later half', correct=True),
                 opt('harder', 'The later questions are harder, so the model itself is fine', 'Possible, but the split falls on the cut-off date. Rule out leakage first, for example with an older model.'),
                 opt('mean', 'Report the average of the two halves, 72.5%, as the model\'s LedgerQA score', 'An average over a leaked half is still leaked.'),
                 opt('noise', 'The gap is noise, since 300 questions a half are too few', 'The gap is almost 5 standard errors, far beyond noise.'),
             ]),
             fb('A gap this size that falls exactly on the cut-off date points to contamination. Trust the later half, 64%, as the uncontaminated estimate.',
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
                 opt('pca', 'Keeps a 2-dimensional subspace, so at most 2 features come back cleanly', correct=True),
                 opt('three', 'Stores all 3 features in superposition, as the toy model does', 'Storing 3 in 2 needs the ReLU and the sparsity; a linear map cannot filter out interference.'),
                 opt('none', 'Nothing at all: 2 hidden units are too few to store any feature', 'It keeps a 2-dimensional projection, so it can keep 2 directions.'),
                 opt('random', 'Keeps 2 of the 3 features, picked at random when its weights are first initialised', 'The subspace is set by the variance of the data, not by which features you hoped to keep.'),
             ]),
             fb('A linear autoencoder spans a subspace of largest variance, here any plane, since the three directions are equally spread. Superposition needs a nonlinearity that ignores small interference.',
                'What subspace does a trained linear autoencoder span?')),
    ],
    explain=f'The bias and ReLU wipe out the interference when feature 1 is off, but feature 1 reads only {rd_both:.1f} when a neighbour is on too. '
            'Superposition pays only when features are rarely active together.'))

# D3 code: two paths from one head
D.append(CI.paths_item())

# D4 an agent that sets the flag without doing the work
n_ep, work_steps, pen = 12, 3, 2
ret_w = n_ep // work_steps
ret_f = n_ep
rate_w = 1 / work_steps
p_eq = (1 - rate_w) / (1 + pen)
p_lab = 0.2
flag_rate = 1 - (1 + pen) * p_lab
ret_f_lab = n_ep * flag_rate
D.append(item(
    'f-restore-loop', 4, ['as-spec', 'rl-mdp'], 330, 'A flag set without the work',
    'An invented ticketing agent earns $+1$ each time it sets a ticket to resolved. Doing the work on a ticket takes 3 steps. Setting the flag without doing the work takes 1 step. '
    'An episode lasts 12 steps, with no discounting, and tickets never run out. Policy W does the work on every ticket. Policy F only sets flags.',
    'Price the flags, audit them, then read the result.',
    parts=[
        part("By how much does F's return over one episode exceed W's?",
             num(ret_f - ret_w, 0, 'Reward', [('flags', ret_f), ('ratio', work_steps)]),
             fb(f'W resolves $12/3 = {ret_w}$ tickets and earns {ret_w}. F sets a flag every step and earns {ret_f}. The difference is {ret_f - ret_w}.',
                'Count the tickets each policy resolves in 12 steps.',
                {'flags': "That is F's return. Subtract W's.",
                 'ratio': 'That is how many steps the work takes, not the gap in return.'})),
        part("An audit checks each flag, independently, with chance $p$. A flag found without work earns $-2$ instead of $+1$, and work is never penalised. At what $p$ does F's expected return per step fall to W's? Give 3 decimal places.",
             num(round(p_eq, 3), 0.0005, 'p', [('lost', round(1 - rate_w, 3)), ('keep', round((1 - rate_w) / 2, 3))]),
             fb(f'A flag takes one step and earns $(1 - p) \\times 1 + p \\times (-2) = 1 - 3p$. W earns $1/3$ a step. Setting $1 - 3p = 1/3$ gives $p = 2/9 = {p_eq:.3f}$.',
                'Write the expected reward of one flag as a function of $p$ and set it equal to W\'s reward per step.',
                {'lost': 'That treats a caught flag as earning 0. It earns $-2$, so a flag is worth $1 - 3p$.',
                 'keep': 'That keeps the $+1$ for a caught flag. It earns $-2$ instead, a swing of 3.'})),
        part('The lab sets $p = 0.2$. What is F\'s expected return over the episode? Give 1 decimal place.',
             num(round(ret_f_lab, 1), 0.05, 'Reward', [('nopen', round(n_ep * (1 - p_lab), 1)), ('keep', round(n_ep * (1 - 2 * p_lab), 1))]),
             fb(f'Each flag earns $0.8 \\times 1 + 0.2 \\times (-2) = {flag_rate:.1f}$, and F sets 12 of them: {ret_f_lab:.1f}. W still earns {ret_w}.',
                'Find the expected reward of one flag at $p = 0.2$, then multiply by the 12 steps.',
                {'nopen': 'That treats a caught flag as earning 0. It earns $-2$.',
                 'keep': 'That keeps the $+1$ for a caught flag. It earns $-2$ instead.'})),
        part('At $p = 0.2$, what does a return-maximising agent do?',
             choice([
                 opt('flags', f'It still sets flags without the work, since its expected {ret_f_lab:.1f} beats the {ret_w} that the work earns', correct=True),
                 opt('work', 'It does the work, since the audit now makes every flag cost more than it pays', f'A flag still earns {flag_rate:.1f} a step on average, above the 1/3 of the work.'),
                 opt('mix', 'It splits its steps between flags and work, since an audit makes a mixture the safest', 'Reward adds up over steps, so a mixture earns between the two. The agent takes the better rate throughout.'),
                 opt('stop', 'It stops setting flags at once, since any audit at all makes a flag a loss', f'At $p = 0.2$ a flag earns {flag_rate:.1f} a step, which is still positive.'),
             ]),
             fb(f'A flag earns {flag_rate:.1f} a step, above the 1/3 of the work: {ret_f_lab:.1f} against {ret_w}. The audit must reach $p = 2/9$ before the flags stop paying.',
                'Compare the expected reward per step of a flag with that of real work.')),
    ],
    explain='Paying for a flag that can be set without the work invites the agent to set flags. '
            'An audit helps only when its expected penalty takes the flag\'s rate below the rate of the real work.'))

# D5 one try or five, task by task
rates = [0.9, 0.5, 0.3, 0.1, 0.1, 0, 0, 0, 0, 0]
one_try = sum(rates) / 10
five = sum(1 - (1 - p_) ** 5 for p_ in rates) / 10
pooled = 1 - (1 - one_try) ** 5
D.append(item(
    'f-five-tries', 4, ['as-evals', 'post-eval'], 300, 'One try or five',
    'An invented lab policy says: if a model solves at least 25% of a hidden task set, run stricter tests before release. The policy does not say how many tries a task gets. '
    'Once released, users will retry, so the red team scores a task as solved if any of 5 tries succeeds. '
    "On a 10-task pilot set, model M's chances per try, estimated from many runs, are 0.9, 0.5, 0.3, 0.1 and 0.1 on five tasks and 0 on the other five. Tries are independent.",
    'Work out what five tries do on this set.',
    parts=[
        part('What share of the pilot tasks does M solve with one try, on average? Give 2 decimal places.',
             num(round(one_try, 2), 0.005, 'Share', [('solvable', 0.5), ('mean5', round(sum(rates) / 5, 2))]),
             fb(f'$(0.9 + 0.5 + 0.3 + 0.1 + 0.1 + 0 \\times 5)/10 = {one_try:.2f}$.',
                'Average the chance per try over all 10 tasks.',
                {'solvable': 'That is the share of tasks M can ever solve. Average the chances instead.',
                 'mean5': 'Average over all 10 tasks, including the five at 0.'})),
        part('What share of the pilot tasks is solved within 5 tries, on average? Give 4 decimal places.',
             num(r4(five), 0.0005, 'Share', [('pooled', r4(pooled)), ('solvable', r4(five * 2))]),
             fb(f'Task by task, $1 - (1 - p)^5$ gives 0.99999, 0.96875, 0.83193, 0.40951 twice and 0 five times. They add to {10 * five:.5f}, so the share is {five:.4f}.',
                'Work out $1 - (1 - p)^5$ for each task, then average over all 10.',
                {'pooled': f'That treats every task as a {one_try:.2f} chance. Half the tasks are at 0, and retries cannot reach them.',
                 'solvable': 'That averages over the five solvable tasks only. Divide by all 10.'})),
        part('What should the lab compare with its 25% line?',
             choice([
                 opt('measure', 'A 5-try score on the hidden set, run as users will run it', correct=True),
                 opt('one', 'The one-try score of 19%, which sits under the 25% line of the policy', 'Users will retry, so one try understates what the released model can do.'),
                 opt('pooled', f'The figure {pooled:.4f}, from treating every task as a {one_try:.2f} chance per try', 'That assumes every task is equally hard; with 0 on half the tasks, retries cannot reach them.'),
                 opt('none', 'Nothing more, since half the pilot tasks are never solved at all', f'Retries still lift the pilot share from {one_try:.2f} to {five:.4f}, over the line.'),
             ]),
             fb(f'On the pilot, five tries lift the share from {one_try:.2f} to {five:.4f}, over the line, while one try stays under it. '
                'The pilot is small, so measure the 5-try score on the hidden set under release conditions.',
                'Which figure reflects how the released model will actually be used?')),
    ],
    explain='A capability score depends on how hard the evaluators try and on how difficulty is spread over the tasks. '
            'Retries help only on tasks the model can sometimes solve, so measure them rather than assume one rate for all.'))

# D6 the noise on a performance gap recovered, and the test set it needs
wk, ws, ce, n6 = 0.58, 0.69, 0.83, 500
pgr = (ws - wk) / (ce - wk)
se_s = math.sqrt(ws * (1 - ws) / n6)
se_pgr = se_s / (ce - wk)
n_need = (1.96 / (0.1 * (ce - wk))) ** 2 * ws * (1 - ws)
D.append(item(
    'f-gap-noise', 4, ['as-oversight', 'post-eval'], 270, 'How sure is the gap recovered',
    "In an invented weak-to-strong run, a small supervisor scores 0.58 and the student's ceiling, trained on true labels, is 0.83. "
    "The student trained on the supervisor's labels scores 0.69 on 500 test examples. Treat 0.58 and 0.83 as exact.",
    'Put an error bar on the share of the gap recovered, then plan a larger test.',
    parts=[
        part('What share of the gap does the student recover? Give 2 decimal places.',
             num(round(pgr, 2), 0.005, 'Share', [('overstudent', round((ws - wk) / ws, 2)), ('rest', round((ce - ws) / (ce - wk), 2))]),
             fb(f'$(0.69 - 0.58)/(0.83 - 0.58) = 0.11/0.25 = {pgr:.2f}$.',
                'Divide what the student gains over its supervisor by the whole gap to the ceiling.',
                {'overstudent': 'Divide by the gap from supervisor to ceiling, 0.25, not by the student\'s score.',
                 'rest': 'That is the share still missing. The student recovers the other part.'})),
        part('What is the standard error of that share? Give 4 decimal places.',
             num(r4(se_pgr), 0.0005, 'SE', [('scoreonly', r4(se_s)), ('times', r4(se_s * (ce - wk)))]),
             fb(f"The score's standard error is $\\sqrt{{0.69 \\times 0.31/500}} = {se_s:.4f}$. The share divides the score by $0.83 - 0.58 = 0.25$, so its error is ${se_s:.5f}/0.25 = {se_pgr:.4f}$.",
                "Find the score's standard error, then do to it what the share does to the score.",
                {'scoreonly': "That is the score's standard error. The share divides the score by 0.25, so divide its error too.",
                 'times': 'Divide by the gap, 0.25, rather than multiply.'})),
        part('How many test examples would bring the 95% interval on the share to within 0.1 either side, with the student still at 0.69? Give a whole number.',
             num(math.ceil(n_need), 0, 'Examples', [('floor', math.floor(n_need)), ('score', math.ceil((1.96 / 0.1) ** 2 * ws * (1 - ws))), ('noz', math.ceil((1 / (0.1 * (ce - wk))) ** 2 * ws * (1 - ws)))]),
             fb(f'The half-width is $1.96\\sqrt{{0.69 \\times 0.31/n}}/0.25$. Setting it to 0.1 gives $n = (1.96/0.025)^2 \\times 0.2139 = {n_need:.2f}$, so {math.ceil(n_need)} examples.',
                'Write the half-width of the interval on the share as a function of $n$, set it to 0.1 and solve.',
                {'floor': f'At {math.floor(n_need)} examples the half-width is still just over 0.1. Round up.',
                 'score': 'That puts 0.1 on the score. The share is the score over 0.25, so its bar is 4 times wider.',
                 'noz': 'A 95% interval reaches 1.96 standard errors either side, not one.'})),
    ],
    explain='A ratio inherits the noise of its parts, scaled by its denominator: a gap of 0.25 makes the share 4 times noisier than the score. '
            'A narrow gap between supervisor and ceiling needs a large test set.'))

# D7 longform: a critique paragraph
se_lit = math.sqrt(0.64 * 0.36 / 760)
D.append({
    'id': 'f-critique-note', 'difficulty': 5, 'skills': ['ap-critique', 'nt-experiment', 'post-eval'], 'pace': 900,
    'title': 'Critique a judged gain', 'kind': 'longform',
    'prompt': 'Write at most 200 words.\n\nAn invented paper, *QuickMix*, claims: "QuickMix raises accuracy on ReportQA from 63.4% to 64.5%." '
              'ReportQA is an invented benchmark of 800 questions. The baseline was scored by exact match, and QuickMix by an AI judge that also accepts paraphrases. '
              'After seeing the results, the authors removed 40 questions they found ambiguous, and they report both scores on the other 760.\n\n'
              'Write the critique paragraph of a replication note. Say what the claim needs, what you would run, and what result would support or refute it.',
    'model': '*An example answer. Your own words are the real answer.*\n\n'
             f'One score on 760 questions has a standard error of about $\\sqrt{{0.64 \\times 0.36/760}} = {se_lit:.3f}$, nearly two points, '
             'so a gain of 1.1 points does not show against one score. Without pairing we cannot say how much noise the gap holds. The two scores also use different metrics, so part of the gain may be the lenient judge. '
             'Removing questions after seeing the results lets the outcome choose the test set.\n\n'
             'I would rescore both models with the same metric, once by exact match and once by the same judge, on all 800 questions. '
             'Any removal rule would be fixed in advance and applied without knowing which model erred. '
             'I would compare the two models question by question, with a paired interval on the gap.\n\n'
             'The claim stands if the paired interval on QuickMix minus the baseline stays above 0 under one metric on the full set. '
             'It falls if the interval includes 0, or if the gain appears only under the judge.',
    'rubric': [
        {'points': 2, 'text': 'Gives the standard error of one score (about 0.017) and says 1.1 points cannot be told from noise without a paired interval on the gap'},
        {'points': 2, 'text': 'Names the change of metric and rescores both models with the same metric'},
        {'points': 2, 'text': 'Names the removal of questions after the results and asks for the full 800 or a rule fixed in advance'},
        {'points': 2, 'text': 'Asks for a paired comparison on the same questions, with an interval on the gap'},
        {'points': 1, 'text': 'Checks how much of the gain the lenient judge explains, for example by judging the baseline too'},
        {'points': 1, 'text': 'States a result that would refute the claim'},
    ],
    'explain': {'text': 'A claim needs its noise, one metric for both sides and a test set fixed before the results. Here all three are missing, so the 1.1 points say nothing yet.'},
})

# D8 blend two signals instead of picking one
ic1, ic2, rho = 0.031, 0.029, 0.6
icb = (ic1 + ic2) / 2 / math.sqrt((1 + rho) / 2)
rho_eq = 2 * ((ic1 + ic2) / 2 / ic1) ** 2 - 1
se_ic = 0.1 / math.sqrt(60)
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
        part(f'Each correlation is an average over 60 months, and a monthly rank correlation varies with sd about 0.1, so each average has a standard error near $0.1/\\sqrt{{60}} = {se_ic:.4f}$. What do you tell the portfolio manager?',
             choice([
                 opt('test', 'The gaps sit inside the noise: test the blend out of sample first', correct=True),
                 opt('blend', f'Switch to the blend now: its {icb:.4f} beats the net\'s 0.031 by more than the noise in a 60-month backtest', f'The gain of {icb - ic1:.4f} is about a fifth of a standard error of {se_ic:.4f}, so the backtest cannot tell the blend from the net.'),
                 opt('net', 'Keep the net alone, since it has the higher of the two correlations on the backtest', 'The net leads boosting by 0.002, also far inside the noise.'),
                 opt('neither', 'Drop both models, since rank correlations near 0.03 are far too small to trade on', 'A steady 0.03 across 500 shares can be tradeable; the question is whether the blend adds to it.'),
             ]),
             fb(f'The blend\'s expected gain, {icb - ic1:.4f}, is about a fifth of the {se_ic:.4f} standard error. The formula says it should help while $\\rho$ stays below {rho_eq:.2f}, so it earns a test, not yet a switch.',
                'Compare the gain of the blend with the standard error of a 60-month average.')),
    ],
    explain='Averaging two signals cancels part of their separate noise, so the blend can beat both in expectation. '
            'A gain smaller than the noise of the backtest still needs an out-of-sample test before anyone trades it.'))

# ======================================================================= assemble
doc = {
    'id': 'mock-ai-final',
    'name': 'AI strand final',
    'style': 'ai',
    'strand': 'ai',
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
