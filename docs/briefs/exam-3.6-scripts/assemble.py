"""Write app/content/exams/topic-3.6.json (route A: closed forms and the model solutions, run in CPython).

check_numbers.py is the second route and the gate; run it through the CI runner after any edit:
  node tools/run-number-scripts.mjs --python <venv> --only exam-3.6
Run this file with the venv Python from anywhere: python docs/briefs/exam-3.6-scripts/assemble.py
"""
import json
import math
import os
import sys
from math import comb, cos, exp, log, pi, sqrt

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
OUT = os.path.join(APP, 'content', 'exams', 'topic-3.6.json')
sys.path.insert(0, HERE)
import code_items as C  # noqa: E402


def tol(t):
    return {'abs': t}


def num(answer, t, label, wrong, placeholder='a number'):
    return {'kind': 'numeric', 'answer': answer, 'tol': tol(t), 'placeholder': placeholder, 'label': label,
            'wrong': [{'id': k, 'value': v, 'tol': tol(t)} for k, v in wrong]}


def choice(options):
    out = []
    for o in options:
        d = {'id': o[0], 'text': o[1]}
        if o[2] is True:
            d['correct'] = True
        else:
            d['why'] = o[2]
        out.append(d)
    return {'kind': 'choice', 'layout': 'stack', 'shuffle': True, 'options': out}


def item(iid, d, skills, tags, pace, title, prose, question, widget=None, feedback=None, explain=None, parts=None):
    it = {'id': iid, 'difficulty': d, 'skills': skills, 'tags': tags, 'pace': pace, 'title': title, 'prose': prose,
          'question': question}
    if parts is not None:
        it['parts'] = parts
    else:
        it['widget'] = widget
        it['feedback'] = feedback
    it['explain'] = {'text': explain}
    return it


def part(question, widget, feedback):
    return {'question': question, 'widget': widget, 'feedback': feedback}


def fb(correct, generic, byKey=None):
    f = {'correct': correct, 'generic': generic}
    if byKey:
        f['byKey'] = byKey
    return f


R = round
items = []

# ------------------------------------------------------------------ difficulty 2
items.append(item(
    'e-icl-halves', 2, ['ip-circuits'], ['icl-score'], 60, 'Loss by half',
    'A two-layer attention model reads 300 sequences: BOS, 10 random tokens, then the same 10 again. Its mean loss is 2.37 nats over the first half\'s predictions and 0.21 nats over the second half\'s.',
    'What is the in-context learning score, late minus early, in nats? Give 2 decimal places.',
    num(R(0.21 - 2.37, 2), 0.005, 'Score', [('sign', R(2.37 - 0.21, 2)), ('ratio', R(2.37 / 0.21, 2))]),
    fb('$0.21 - 2.37 = -2.16$ nats.', 'Take the early loss from the late loss.',
       {'sign': 'That is early minus late. The score is late minus early, so learning in context makes it negative.',
        'ratio': '11.29 is the ratio of the two losses. The score is their difference.'}),
    'Once the repeat begins, an induction head can copy the token that followed the earlier copy. The loss falls, so the score, $-2.16$, is well below zero.'))

items.append(item(
    'e-seven-arrows', 2, ['ip-features'], ['interference'], 60, 'Seven features in a plane',
    'A model stores seven features as unit arrows in a 2-D hidden space, spread evenly, $360/7$ degrees apart. Reading one feature picks up another by their dot product.',
    'How bad is the worst interference: what is the most negative dot product of any two of the arrows? Give 3 decimal places.',
    num(R(cos(6 * pi / 7), 3), 0.0005, 'Dot product',
        [('near', R(cos(2 * pi / 7), 3)), ('opposite', -1), ('two', R(cos(4 * pi / 7), 3)), ('abs', R(-cos(6 * pi / 7), 3))]),
    fb('The farthest pairs are 3 steps apart, at $3 \\times 360/7 = 154.29$ degrees, and $\\cos 154.29° = -0.901$.',
       'The dot product of two unit arrows is the cosine of their angle. Find the pair farthest apart.',
       {'near': '0.623 is the cosine for neighbours. Interference is worst for the pair farthest apart.',
        'opposite': 'With an odd number of arrows no two point exactly opposite. The farthest pair is 154.29 degrees apart.',
        'two': 'Arrows two steps apart are 102.86 degrees apart. Three steps is farther.',
        'abs': 'Keep the sign: arrows more than 90 degrees apart have a negative dot product.'}),
    'More arrows in the plane means worse interference: $-0.5$ for three, $-0.809$ for five, $-0.901$ for seven. Sparse features pay this cost only when two are on together.'))

items.append(item(
    'e-share-negative', 2, ['ip-causal'], ['patching-share'], 75, 'A patch that stays negative',
    'The logit difference, clean answer minus corrupted answer, is 3.2 on the clean run and $-1.8$ on the corrupted run. Pasting one head\'s clean output into the corrupted run gives $-0.3$.',
    'What share of the gap between the two runs has this patch restored? Give 2 decimal places.',
    num(R((-0.3 + 1.8) / (3.2 + 1.8), 2), 0.005, 'Share',
        [('clean', R(-0.3 / 3.2, 2)), ('nosub', R(-0.3 / 5.0, 2)), ('left', R((3.2 + 0.3) / 5.0, 2))]),
    fb('$(-0.3 - (-1.8))/(3.2 - (-1.8)) = 1.5/5 = 0.30$.',
       'Measure the patched run from the corrupted run, as a share of the whole gap from corrupted to clean.',
       {'clean': 'Dividing by the clean difference alone leaves out the corrupted run. The gap runs from $-1.8$ to 3.2.',
        'nosub': 'Subtract the corrupted difference from the patched one first: the patch moved it from $-1.8$ to $-0.3$.',
        'left': '0.70 is the share still missing. The recovered share is the distance travelled from the corrupted run.'}),
    'The patched run still prefers the corrupted answer, yet it has moved 30% of the way back. The sign of the patched difference is not the share.'))

items.append(item(
    'e-compute-parity', 2, ['ap-read'], ['compute-parity'], 60, 'Whose budget was bigger',
    'The new method\'s run used 410 million parameters and 30 billion tokens. The baseline\'s run used 1.2 billion parameters and 9 billion tokens. Training compute is about $6ND$.',
    'How many times the baseline\'s compute did the method use? Give 3 decimal places.',
    num(R(0.41 * 30 / (1.2 * 9), 3), 0.0005, 'Ratio',
        [('inv', R(1.2 * 9 / (0.41 * 30), 3)), ('params', R(0.41 / 1.2, 3)), ('tokens', R(30 / 9, 3))]),
    fb('$6 \\times 0.41 \\times 30 = 73.8$ and $6 \\times 1.2 \\times 9 = 64.8$, in units of $10^{18}$ FLOPs; $73.8/64.8 = 1.139$.',
       'Multiply parameters by tokens for each row, then divide the method\'s by the baseline\'s.',
       {'inv': 'That is the baseline over the method. The question asks for the method\'s compute as a multiple of the baseline\'s.',
        'params': 'That compares parameters only. Compute grows with parameters times tokens.',
        'tokens': 'That compares tokens only. The baseline\'s larger model makes up most of the difference.'}),
    'A smaller model on more tokens can use about as much compute as a larger one. Here the method used 1.139 times as much, so a fair rerun gives the baseline matched compute and tuning.'))

items.append(item(
    'e-shaping-back', 2, ['as-spec'], ['potential-shaping'], 60, 'A step the wrong way',
    'A gridworld adds the shaping bonus $F(s, s\') = \\gamma\\Phi(s\') - \\Phi(s)$ on every move, with $\\gamma = 0.9$ and $\\Phi$ minus the number of moves to the goal. The agent steps from a cell 2 moves from the goal to one 3 moves away.',
    'What bonus does that step earn? Give 2 decimal places.',
    num(R(0.9 * -3 + 2, 2), 0.005, 'Bonus',
        [('flip', R(-2 - 0.9 * -3, 2)), ('nogamma', -1), ('swap', R(0.9 * -2 + 3, 2))]),
    fb('$0.9 \\times (-3) - (-2) = -2.7 + 2 = -0.70$.',
       'Put $\\Phi(s) = -2$ and $\\Phi(s\') = -3$ into $\\gamma\\Phi(s\') - \\Phi(s)$.',
       {'flip': 'That is $\\Phi(s) - \\gamma\\Phi(s\')$, the sign reversed. A step away from the goal should cost.',
        'nogamma': 'The discount multiplies the new cell\'s potential: $0.9 \\times (-3)$, not $-3$.',
        'swap': 'The discount goes on $\\Phi(s\')$, the cell you arrive in, not on $\\Phi(s)$.'}),
    'The step away costs 0.70 and the step back would earn $0.9 \\times (-2) + 3 = 1.20$. Potential-based shaping shifts every action value in a state by the same $-\\Phi(s)$, so the optimal policy does not change.'))

items.append(item(
    'e-first-loss', 2, ['mi-theory'], ['initial-loss'], 60, 'The first number printed',
    'A model predicts one of 4,096 tokens. Its weights start small and random, so its first predictions are nearly uniform.',
    'What mean cross-entropy, in nats, should the first training step print? Give 4 decimal places.',
    num(R(log(4096), 4), 0.0005, 'Loss',
        [('bits', 12), ('log10', R(math.log10(4096), 4)), ('prob', R(1 / 4096, 4))]),
    fb('Uniform predictions give each target $1/4096$, so the loss is $\\ln 4096 = 8.3178$.',
       'A uniform guess over $V$ classes costs $-\\ln(1/V) = \\ln V$.',
       {'bits': '12 is $\\log_2 4096$, in bits. Cross-entropy in nats uses the natural log.',
        'log10': 'That is the base-10 log. Use the natural log for nats.',
        'prob': 'That is the chance of each token, $1/4096$. The loss is minus its log.'}),
    'Printing the first loss is the cheapest check on a new run. Far above 8.3178 suggests output weights that start too large; far below suggests leaked labels.'))

# ------------------------------------------------------------------ difficulty 3
p = np.array([2.0, -1.0, 2.0])
g = np.array([1.0, 0.5, 1.0])
wd = np.array([1.0, 2.0, -1.0])
dla = float(g * (p - p.mean()) / 1.6 @ wd)
items.append(item(
    'e-dla-frozen', 3, ['ip-stream'], ['direct-attribution'], 120, 'One write, frozen scale',
    'A head writes $\\mathbf p = (2, -1, 2)$ into a stream of width 3. The final layer norm\'s divisor is frozen at $s = 1.6$ and its gain is $\\boldsymbol\\gamma = (1, 0.5, 1)$. The direction of the logit difference is $\\mathbf w_a - \\mathbf w_b = (1, 2, -1)$.',
    'What is the head\'s direct contribution, $\\boldsymbol\\gamma \\odot (\\mathbf p - \\bar p)/s \\cdot (\\mathbf w_a - \\mathbf w_b)$? Give 3 decimal places.',
    num(R(dla, 3), 0.0005, 'Contribution',
        [('nocentre', R(float(g * p / 1.6 @ wd), 3)), ('nogain', R(float((p - p.mean()) / 1.6 @ wd), 3)),
         ('noscale', R(float(g * (p - p.mean()) @ wd), 3)), ('abs', R(-dla, 3))]),
    fb('$\\bar p = 1$, so $\\mathbf p - \\bar p = (1, -2, 1)$. With the gain, $(1, -1, 1)$; divided by 1.6, $(0.625, -0.625, 0.625)$. Its dot product with $(1, 2, -1)$ is $0.625 - 1.25 - 0.625 = -1.250$.',
       'Centre the write, multiply by the gain, divide by the frozen $s$, then dot with the difference direction.',
       {'nocentre': 'Subtract the write\'s mean, $\\bar p = 1$, first: the norm centres every part.',
        'nogain': 'Multiply each entry by the gain, $(1, 0.5, 1)$, before the dot product.',
        'noscale': 'Divide by the frozen divisor, $s = 1.6$.',
        'abs': 'Keep the sign: the write pushes towards $b$, so its contribution to $a$ minus $b$ is negative.'}),
    'With the divisor frozen the norm is linear, so the parts\' contributions add up to the logit difference, less a bias term. This head pushes the model towards $b$, by 1.250.'))

items.append(item(
    'e-lens-forms', 3, ['ip-stream'], ['logit-lens'], 100, 'Where the answer becomes readable',
    'A risk team runs the logit lens on a 4-block model that predicts the next field of an order message, one of 12 symbols. The mean chance of the true symbol is 0.08 after the embedding, then 0.09, 0.10, 0.62 and 0.71 after blocks 0 to 3.',
    'Which sentence can the team write?', choice([
        ('readable', 'The answer becomes readable in block 2; whether block 2 causes it needs an ablation or a patch.', True),
        ('remove', 'Blocks 0 and 1 add nothing to the answer, so removing them would leave the predictions as they are.',
         'The lens reads what the final head would say now. Early blocks may write things that later blocks use.'),
        ('alone', 'Block 2 alone computes the prediction, since its reading jumps from 0.10 to 0.62 in one step.',
         'A reading is not a cause: block 2 may need what blocks 0 and 1 wrote.'),
        ('last', 'Block 3 matters most to the prediction, since the reading after it is the highest of all.',
         'The reading after block 3 includes everything before it. Block 3 adds only 0.09 to it.')]),
    fb('The chance stays near the uniform $1/12 = 0.083$ until block 2 lifts it from 0.10 to 0.62. The lens shows when an answer is readable, not which part causes it.',
       'The lens reads the stream with the model\'s own final norm and head. It describes one run; it removes nothing.'),
    'Removing or patching a block tests whether the model needs it. Early blocks can matter through what later blocks read, even when their readings are flat.'))

A = np.array([[1.0, 0.0], [0.0, 0.0]])
B = np.array([[1.0, 1.0], [0.0, 1.0]])
fro = np.linalg.norm
comp = fro(A @ B) / (fro(A) * fro(B))
items.append(item(
    'e-comp-score', 3, ['ip-circuits'], ['composition-score'], 120, 'Where one head writes and another reads',
    'An earlier head\'s OV circuit is $\\mathbf A = \\begin{pmatrix} 1 & 0 \\\\ 0 & 0 \\end{pmatrix}$ and a later head\'s key matrix is $\\mathbf B = \\begin{pmatrix} 1 & 1 \\\\ 0 & 1 \\end{pmatrix}$.',
    'What is the composition score $\\|\\mathbf A\\mathbf B\\|_F/(\\|\\mathbf A\\|_F\\|\\mathbf B\\|_F)$? Give 4 decimal places.',
    num(R(float(comp), 4), 0.0005, 'Score',
        [('nonorm', R(float(fro(A @ B)), 4)), ('sq', R(float(fro(A @ B) ** 2 / (fro(A) ** 2 * fro(B) ** 2)), 4)),
         ('BA', R(float(fro(B @ A) / (fro(A) * fro(B))), 4))]),
    fb('$\\mathbf A\\mathbf B = \\begin{pmatrix} 1 & 1 \\\\ 0 & 0 \\end{pmatrix}$, so $\\|\\mathbf A\\mathbf B\\|_F = \\sqrt 2$. With $\\|\\mathbf A\\|_F = 1$ and $\\|\\mathbf B\\|_F = \\sqrt 3$, the score is $\\sqrt{2/3} = 0.8165$.',
       'Multiply $\\mathbf A\\mathbf B$, take the Frobenius norm of the product, then divide by the two norms.',
       {'nonorm': '1.4142 is $\\|\\mathbf A\\mathbf B\\|_F$ alone. Divide by $\\|\\mathbf A\\|_F\\|\\mathbf B\\|_F$.',
        'sq': 'That divides squared norms. Use the norms themselves: $\\sqrt 2/\\sqrt 3$.',
        'BA': 'That is $\\mathbf B\\mathbf A$. The earlier head\'s write comes first: $\\mathbf A\\mathbf B$.'}),
    'A score of 0.8165 says much of what the earlier head writes lands where the later head reads. It shows the two line up, not that the model uses the link; an intervention tests that.'))

fwd = (0.3 + 3.0) / 8.0
rev = (5.0 + 2.2) / 8.0
items.append(item(
    'e-two-patches', 3, ['ip-causal'], ['patching-direction'], 120, 'Two directions of one patch',
    'On one prompt pair the logit difference is 5.0 clean and $-3.0$ corrupted. Pasting head H\'s clean output into the corrupted run gives 0.3. Pasting H\'s corrupted output into the clean run gives $-2.2$.',
    'What do the two patches show?', choice([
        ('needed', 'The clean answer needs H, but H\'s clean output alone restores under half of the gap.', True),
        ('whole', 'H carries the whole behaviour, since the reverse patch removes 0.90 of the gap.',
         'Removing 0.90 shows the clean answer needs H. Enough would show in the forward patch, which restores only 0.41.'),
        ('none', 'H plays no real part, since the forward patch restores only 0.41 of the gap.',
         'The reverse patch removes 0.90 of the gap, so the clean answer needs H.'),
        ('wrong', 'The two patches disagree with each other, so one of the four runs must be wrong.',
         'They answer different questions: whether H is needed, and whether H alone is enough.')]),
    fb('Forward: $(0.3 + 3)/8 = 0.41$ of the gap restored. Reverse: $(5 - (-2.2))/8 = 0.90$ removed. H is needed, and other parts carry the rest.',
       'Measure each patched run against the gap of 8 between the clean and corrupted runs.'),
    'Clean into corrupted asks whether a part is enough; corrupted into clean asks whether it is needed. A part can be needed without being enough, as when it works with another head.'))

base, ya, yb, yab = 64.0, 66.5, 64.2, 68.1
main_b = ((yb - base) + (yab - ya)) / 2
items.append(item(
    'e-main-effect', 3, ['ap-read'], ['ablation-table'], 110, 'What B adds',
    'An invented ablation table: the base model scores 64.0, adding part A gives 66.5, adding part B gives 64.2, and adding both gives 68.1.',
    'What is B\'s main effect, its gain averaged over A off and A on? Give 1 decimal place.',
    num(R(main_b, 1), 0.05, 'Points',
        [('solo', R(yb - base, 1)), ('loo', R(yab - ya, 1)), ('inter', R(yab - ya - yb + base, 1))]),
    fb('B gains $64.2 - 64.0 = 0.2$ without A and $68.1 - 66.5 = 1.6$ with it, so its main effect is $(0.2 + 1.6)/2 = 0.9$.',
       'Find B\'s gain with A off and with A on, then average the two.',
       {'solo': '0.2 is B\'s gain with A off only. Average it with B\'s gain when A is on.',
        'loo': '1.6 is what dropping B from the full model costs, with A on only.',
        'inter': '1.4 is the interaction, $68.1 - 66.5 - 64.2 + 64.0$. The main effect averages B\'s two gains.'}),
    'B\'s main effect of 0.9 hides that it gains far more with A on than off: the interaction is 1.4 points. One run per cell cannot tell whether a 0.2-point gain is real.'))


def huber(r, d=1e-3):
    return r * r / 2 if abs(r) <= d else d * (abs(r) - d / 2)


res = [0.0005, -0.003, 0.0012]
items.append(item(
    'e-huber-three', 3, ['ap-replicate'], ['huber-loss'], 120, 'Three residuals, one band',
    'A scaling-law fit scores residuals in $\\log L$ with the Huber loss, $\\delta = 10^{-3}$: half the square inside $\\pm\\delta$, and $\\delta(|r| - \\delta/2)$ outside. Three residuals are $0.0005$, $-0.003$ and $0.0012$.',
    'What is their total Huber loss, in units of $10^{-6}$? Give 3 decimal places.',
    num(R(sum(huber(r) for r in res) * 1e6, 3), 0.0005, 'Loss',
        [('square', R(sum(r * r / 2 for r in res) * 1e6, 3)), ('nohalf', R(sum(r * r / 2 if abs(r) <= 1e-3 else 1e-3 * abs(r) for r in res) * 1e6, 3))]),
    fb('Inside: $0.0005^2/2 = 0.125 \\times 10^{-6}$. Outside: $10^{-3}(0.003 - 0.0005) = 2.5 \\times 10^{-6}$ and $10^{-3}(0.0012 - 0.0005) = 0.7 \\times 10^{-6}$. The total is $3.325 \\times 10^{-6}$.',
       'Check each residual against $\\delta$ first: half the square inside, the straight line outside.',
       {'square': 'That is half the square for every residual. Two of them lie outside $\\pm 10^{-3}$, where the loss grows in a straight line.',
        'nohalf': 'Outside the band the loss is $\\delta(|r| - \\delta/2)$: take off half of $\\delta$.'}),
    'Of the total, $3.325 \\times 10^{-6}$, the residual of $-0.003$ costs $2.5 \\times 10^{-6}$, against $4.5 \\times 10^{-6}$ under half the square. So one bad run moves a Huber fit less than a squared-error fit.'))

items.append(item(
    'e-gap-or-spread', 3, ['ap-replicate'], ['replication-verdict'], 120, 'A miss inside the spread',
    'Before fitting, your note set a match as $|a - 0.4565| \\le 0.02$. Your fit gives $a = 0.4312$. A bootstrap over the data rows puts the middle 95% of $a$ at 0.40 to 0.46.',
    'What does the replication note report for $a$?', choice([
        ('both', 'A miss by 0.0253 against the tolerance set first, with the paper\'s value inside our spread.', True),
        ('match', 'A match, since the paper\'s value of 0.4565 lies inside our bootstrap range.',
         'The match rule was written first, as a tolerance of 0.02. The gap of 0.0253 misses it, whatever the spread.'),
        ('widen', 'A match within a tolerance of 0.03, since the bootstrap shows 0.02 was too tight.',
         'Changing the tolerance after seeing the result chooses the target to fit the result.'),
        ('wrong', 'A failed replication, which shows that the paper\'s published exponents are wrong.',
         'The paper\'s value lies inside our own spread, so the gap may be noise in our fit.')]),
    fb('$|0.4312 - 0.4565| = 0.0253$, above the 0.02 written first. The paper\'s 0.4565 lies inside 0.40 to 0.46, so the gap is within our spread: the note reports both.',
       'Judge the result against the tolerance written before the fit, then say whether the gap is within your own spread.'),
    'A tolerance fixed in advance cannot move once the result is seen. A gap inside your own spread needs no cause beyond noise, yet it is still a miss against the target.'))

items.append(item(
    'e-seeds-pairs', 3, ['ap-critique'], ['seed-count'], 120, 'Seeds for a small gain',
    'Two methods share seeds. Across seeds each method\'s score moves with a standard deviation of 1.1 points, but the per-seed gaps $b_i - a_i$ have a standard deviation of 0.42. A paper wants to claim a gain of 0.25 points at 80% power, two-sided at 5%. Use $z_{0.975} + z_{0.8} = 2.802$.',
    'How many paired seeds does the claim need?',
    num(math.ceil((2.802 * 0.42 / 0.25) ** 2), 0, 'Seeds',
        [('floor', math.floor((2.802 * 0.42 / 0.25) ** 2)), ('sd', math.ceil((2.802 * 1.1 / 0.25) ** 2)),
         ('nosq', math.ceil(2.802 * 0.42 / 0.25))]),
    fb('$(2.802 \\times 0.42/0.25)^2 = 4.707^2 = 22.16$, rounded up to 23.',
       'Use the spread of the paired gaps in $n = \\big((z_{0.975} + z_{0.8})\\,s_d/\\delta\\big)^2$ and round up.',
       {'floor': 'Round up: 22 seeds fall just short of 80% power.',
        'sd': '1.1 is one method\'s spread across seeds. Paired seeds use the spread of the gaps, 0.42.',
        'nosq': 'The formula squares $(z_{0.975} + z_{0.8})\\,s_d/\\delta$.'}),
    'The claim needs 23 paired seeds. Pairing cancels the seed noise both methods share, so the gaps vary far less than either method. A paper that gives only each method\'s spread hides this.'))

items.append(item(
    'e-threat-construct', 3, ['ap-critique'], ['validity-threats'], 100, 'Which kind of threat',
    'A critique lists four problems with an invented paper that claims better reasoning on its own benchmark.',
    'Which one is a construct threat?', choice([
        ('keyword', 'Most of the benchmark\'s questions can be answered by matching keywords.', True),
        ('lr', 'The learning rate was picked by accuracy on the test set.',
         'That is internal: it makes the score optimistic for these very runs.'),
        ('english', 'Every question is in English and comes from one exam board.',
         'That is external: the result may not carry to other settings.'),
        ('best', 'The paper reports the best of five seeds for its method.',
         'That is internal: picking the best seed inflates this result.')]),
    fb('A construct threat means the benchmark does not measure what the claim names. Matching keywords is not reasoning.',
       'Internal threats make a result wrong for these runs, external ones stop it carrying over, and construct threats break the link between benchmark and claim.'),
    'Each kind needs its own check: a clean test set for internal threats, other settings for external ones, and a look at what the questions demand for construct threats.'))

pk = 1 - comb(9, 4) / comb(12, 4)
items.append(item(
    'e-passk-twelve', 3, ['as-evals'], ['pass-at-k'], 110, 'Four tries from twelve samples',
    'A task was sampled 12 times and 3 samples succeeded. A user will get 4 tries.',
    'What is the unbiased estimate of pass@4? Give 4 decimal places.',
    num(R(pk, 4), 0.0005, 'pass@4',
        [('plugin', R(1 - 0.75 ** 4, 4)), ('add', 1), ('pass1', 0.25)]),
    fb('$\\binom{9}{4} = 126$ and $\\binom{12}{4} = 495$, so pass@4 $= 1 - 126/495 = 0.7455$.',
       'pass@$k$ is one minus the chance that $k$ of the 12 samples, drawn without replacement, include no success.',
       {'plugin': 'That is $1 - 0.75^4$, the plug-in, which draws with replacement. The unbiased estimate counts subsets of the 12 recorded samples.',
        'add': 'Adding $4 \\times 0.25$ counts overlapping successes twice. A chance cannot reach 1 this way.',
        'pass1': '0.25 is pass@1. Four tries give more chances of a success.'}),
    'The plug-in understates pass@4 here, 0.6836 against 0.7455. With 10 or more tries the 9 failures cannot fill a draw, so pass@10 is exactly 1.'))

zb = 1 - 0.05 ** (1 / 450)
items.append(item(
    'e-zero-of-450', 3, ['as-evals'], ['zero-success-bound'], 100, 'Nothing got through',
    'A red team makes 450 independent attempts to break a model\'s safeguards. None succeeds.',
    'How high could the success rate per attempt be, as an exact one-sided 95% upper bound? Give 5 decimal places.',
    num(R(zb, 5), 0.000005, 'Rate',
        [('three', R(3 / 450, 5)), ('two', R(1 - 0.025 ** (1 / 450), 5)), ('zero', 0)]),
    fb('No success in 450 tries has chance $(1 - p)^{450}$. Setting it to 0.05 gives $p = 1 - 0.05^{1/450} = 0.00664$.',
       'Find the rate $p$ at which 450 failures in a row have chance 0.05.',
       {'three': '0.00667 is the rule of three, $3/450$, an approximation. The exact bound is $1 - 0.05^{1/450}$.',
        'two': 'That puts 0.025 in the tail, as for a two-sided interval. A one-sided bound puts all 5% there.',
        'zero': 'Zero is the estimate, not a bound. Rates up to about 0.0066 fit 0 successes in 450.'}),
    'The bound of 0.00664 holds only if the attempts are independent. Were they 15 ideas reworded 30 times each, there would be nearer 15 real tries and a far looser bound.'))


def rounds(n, k):
    r = 0
    while n > 1:
        n = -(-n // k)
        r += 1
    return r


items.append(item(
    'e-debate-thirds', 3, ['as-oversight'], ['debate-rounds'], 100, 'A debate in thirds',
    'Two models dispute the total of 5,000 invented invoice amounts. Each round, the judge has them split the disputed stretch into 3 parts and follows a part whose sums they disagree on. At the end the judge reads one amount.',
    'How many rounds until one amount is left?',
    num(rounds(5000, 3), 0, 'Rounds', [('binary', rounds(5000, 2)), ('floor', rounds(5000, 3) - 1)]),
    fb('Each round leaves at most a third, rounded up: 1,667, 556, 186, 62, 21, 7, 3, then 1. That is 8 rounds, since $3^7 = 2187 < 5000 \\le 3^8 = 6561$.',
       'Count how many times you must divide the stretch by 3, rounding up, to reach one amount.',
       {'binary': '13 rounds is the halving debate, $\\lceil \\log_2 5000 \\rceil$. Three parts a round need fewer.',
        'floor': 'After 7 rounds up to 3 amounts can still be in dispute. Round up: $\\lceil \\log_3 5000 \\rceil = 8$.'}),
    'Three parts a round take 8 rounds against the halving debate\'s 13, but give the judge more sums to check. Either way the debaters must disagree: two that copied one wrong ledger leave nothing to follow.'))

items.append(item(
    'e-gap-recovered', 3, ['as-oversight'], ['weak-to-strong'], 110, 'A third of the gap',
    'In an invented study, a small model labels held-out items and is right on 66% of them. A large model fitted to those labels is right on 72%, and on 84% when fitted to the true labels.',
    'What performance gap recovered does the large model reach? Give 3 decimal places.',
    num(R((0.72 - 0.66) / (0.84 - 0.66), 3), 0.0005, 'PGR',
        [('ratio', R(0.72 / 0.84, 3)), ('left', R((0.84 - 0.72) / (0.84 - 0.66), 3)), ('half', R((0.72 - 0.66) / (0.84 - 0.72), 3))]),
    fb('$(0.72 - 0.66)/(0.84 - 0.66) = 0.06/0.18 = 0.333$.',
       'PGR is the student\'s gain over the weak teacher as a share of the ceiling\'s gain over it.',
       {'ratio': '0.857 compares the student with the ceiling alone. The gap starts at the weak teacher\'s 66%.',
        'left': '0.667 is the share of the gap still open. PGR is the share closed.',
        'half': 'Divide by the whole gap, ceiling minus weak, 0.18.'}),
    'The student closes 0.333 of the gap. Random label flips flatter such a study: errors that follow the input, as a person\'s do, are easier for the student to copy.'))

raw = np.array([2.0, 4.0, 1.0])
sc = raw / 2
wts = np.exp(sc) / np.exp(sc).sum()
nm = np.exp(np.array([1.0, 2.0, 0.5, 3.0]))
items.append(item(
    'e-masked-row', 3, ['mi-code'], ['causal-attention'], 120, 'One row of masked attention',
    'One head of width 4, at query position 3 (counting from 1). The raw dot products $\\mathbf q \\cdot \\mathbf k_j$ with keys 1 to 4 are 2, 4, 1 and 6.',
    'Under a causal mask, what attention weight does the query give key 2? Give 4 decimal places.',
    num(R(float(wts[1]), 4), 0.0005, 'Weight',
        [('nomask', R(float(nm[1] / nm.sum()), 4)), ('unscaled', R(float(np.exp(raw)[1] / np.exp(raw).sum()), 4)),
         ('byd', R(float(np.exp(raw / 4)[1] / np.exp(raw / 4).sum()), 4))]),
    fb('Divide by $\\sqrt 4 = 2$: scores 1, 2 and 0.5, with key 4 masked. Then $e^{2}/(e^{1} + e^{2} + e^{0.5}) = 7.3891/11.7561 = 0.6285$.',
       'Scale by $\\sqrt{d_h}$, set the future key\'s score to $-\\infty$, then take the softmax of what is left.',
       {'nomask': 'Key 4 is in the future for query 3: mask it before the softmax.',
        'unscaled': 'Divide the dot products by $\\sqrt{d_h} = 2$ first.',
        'byd': 'The scale is $\\sqrt{d_h} = 2$, not $d_h = 4$.'}),
    'Key 2 takes 0.6285 of the row. Masking after the softmax would leave key 4 in the normaliser, so the row would not sum to 1. The scale keeps the scores near unit spread at any head width.'))

items.append(item(
    'e-paired-days', 3, ['mi-case'], ['paired-test'], 110, 'Day by day',
    'A network and boosted trees forecast returns over the same 144 test days. Each day\'s mean squared error, network minus trees, has mean $-0.0030$ and standard deviation $0.0150$ across days.',
    'What is the paired $t$ statistic? Give 2 decimal places.',
    num(R(-0.003 / (0.015 / 12), 2), 0.005, 't',
        [('nosqrt', R(-0.003 / 0.015, 2)), ('n', R(-0.003 / (0.015 / 144), 2)), ('sign', R(0.003 / (0.015 / 12), 2))]),
    fb('The standard error is $0.0150/\\sqrt{144} = 0.00125$, so $t = -0.0030/0.00125 = -2.40$.',
       'Divide the mean daily difference by its standard error, the sd over $\\sqrt n$.',
       {'nosqrt': 'Divide the sd by $\\sqrt{144} = 12$ first: the mean of 144 days varies less than one day does.',
        'n': 'The standard error divides by $\\sqrt n$, not by $n$.',
        'sign': 'The difference is network minus trees, and it is negative: the network had the lower error.'}),
    '$|t| = 2.40$ clears 2, and the negative sign favours the network on these days. One draw of data is still one draw, so the case asks for fresh days before a switch.'))

# ------------------------------------------------------------------ difficulty 4
W4 = np.array([[1.0, -1.0, 0.0, 0.0], [0.0, 0.0, 1.0, -0.4]])


def D(W, i):
    n = np.linalg.norm(W[:, i])
    return n ** 2 / np.sum((W[:, i] / n @ W) ** 2)


items.append(item(
    'e-dims-four', 4, ['ip-features'], ['feature-dimensionality'], 210, 'Four features, two dimensions',
    'A toy model with $m = 2$ hidden numbers has four feature columns: $\\mathbf W_1 = (1, 0)$, $\\mathbf W_2 = (-1, 0)$, $\\mathbf W_3 = (0, 1)$ and $\\mathbf W_4 = (0, -0.4)$. Feature $i$ gets $D_i = \\|\\mathbf W_i\\|^2/\\sum_j (\\hat{\\mathbf W}_i \\cdot \\mathbf W_j)^2$ of a dimension, with $j$ over all four, $i$ included.',
    'Read how the four share the two dimensions.', parts=[
        part('What is $D_1$? Give 3 decimal places.',
             num(R(float(D(W4, 0)), 3), 0.0005, 'D1', [('noself', 1)]),
             fb('$\\hat{\\mathbf W}_1 = (1, 0)$ dots to 1, $-1$, 0 and 0 with the four columns, so $D_1 = 1/(1 + 1) = 0.500$.',
                'Square each dot product of $\\hat{\\mathbf W}_1$ with every column, its own included, and add.',
                {'noself': 'Include $j = i$ in the sum: feature 1\'s own term is 1, and its partner adds another 1.'})),
        part('What is $D_4$? Give 4 decimal places.',
             num(R(float(D(W4, 3)), 4), 0.0005, 'D4', [('nohat', R(float(D(W4, 2)), 4)), ('noself4', 0.16)]),
             fb('$\\hat{\\mathbf W}_4 = (0, -1)$ dots to $-1$ with $\\mathbf W_3$ and 0.4 with $\\mathbf W_4$, so $D_4 = 0.16/(1 + 0.16) = 0.1379$.',
                'Normalise $\\mathbf W_4$ first; its own length, 0.4, stays in the numerator as $0.4^2$.',
                {'nohat': '0.8621 is what feature 3 gets, and also what comes out without normalising $\\mathbf W_4$. Use $\\hat{\\mathbf W}_4 = (0, -1)$ in the dot products.',
                 'noself4': 'That leaves out the sum. Feature 4 shares its axis with feature 3: divide by $1 + 0.16$.'})),
        part('A feature counts as stored when its column is longer than 0.5. How many of the four are stored?',
             num(3, 0, 'Stored', [('all', 4)]),
             fb('Columns 1 to 3 have length 1; column 4 has length 0.4, under 0.5.',
                'Compare each column\'s length with 0.5.',
                {'all': 'Column 4 has length 0.4, under the 0.5 a stored feature needs.'}))],
    explain='Features 1 and 2 form an antipodal pair at half a dimension each. Feature 3 takes most of the second dimension, $D_3 = 0.8621$, and feature 4 is barely stored, so the four shares add to 2.'))

full = 0.050
mean_abl = {'A': 1.430, 'B': 0.046, 'C': 2.210, 'D': 0.061}
items.append(item(
    'e-ablate-four', 4, ['ip-causal'], ['ablation-ranking'], 230, 'Four heads knocked out',
    'A small model predicts the second half of repeated sequences at a loss of 0.050 nats. Setting each of four heads to its mean output gives 1.430 for A, 0.046 for B, 2.210 for C and 0.061 for D.',
    'Rank the heads by the loss they protect.', parts=[
        part('How much loss does C protect? Give 3 decimal places.',
             num(R(mean_abl['C'] - full, 3), 0.0005, 'Nats', [('raw', 2.21), ('ratio', R(mean_abl['C'] / full, 3))]),
             fb('$2.210 - 0.050 = 2.160$ nats.', 'Protected loss is the ablated loss minus the full model\'s.',
                {'raw': '2.210 is the loss with C ablated. Take off the full model\'s 0.050.',
                 'ratio': 'That is a ratio. The protected loss is a difference in nats.'})),
        part('What is B\'s protected loss? Give 3 decimal places.',
             num(R(mean_abl['B'] - full, 3), 0.0005, 'Nats', [('abs', 0.004), ('raw', 0.046)]),
             fb('$0.046 - 0.050 = -0.004$ nats: removing B lowers the loss.', 'Take the full model\'s 0.050 from B\'s 0.046.',
                {'abs': 'Keep the sign: the loss falls when B is removed, so B protects a negative amount.',
                 'raw': '0.046 is the loss with B ablated. Take off the full model\'s 0.050.'})),
        part('Patching C\'s clean output into a corrupted run restores the whole logit difference on every pair; patching A\'s restores about half. Which reading fits?',
             choice([
                 ('c-carries', 'C carries the answer to the output; the task needs A, but A alone is not enough.', True),
                 ('halves', 'A and C each do about half of the circuit\'s work, as the two patches show.',
                  'Removing A costs 1.380 nats, so the task needs it; half a restore says A alone is not enough, not that it does half.'),
                 ('b-helps', 'B helps the task, since removing it changes the loss by so little.',
                  'Removing B lowers the loss: it works slightly against the task.'),
                 ('only-c', 'C is the only head the task needs, since its patch restores everything.',
                  'Removing A also costs 1.380 nats, so the task needs A too.')]),
             fb('C\'s clean output restores everything, so it carries the answer. A protects 1.380 nats yet restores only half, so it is needed but works through something else, such as C.',
                'Ablation asks what the task needs; patching clean into corrupted asks what is enough.'))],
    explain='Mean ablation keeps the stream in its usual range, so the protected loss measures what a head moves. A negative value, as for B, means the head works slightly against the task.'))

kl8 = log(8) - 7 / 8
items.append(item(
    'e-bon-proxy', 4, ['as-spec'], ['over-optimisation'], 230, 'Choosing by a proxy',
    'Best-of-$n$ keeps the answer a reward model scores highest. The true quality of an answer is $g \\sim N(0, 1)$, and the reward model\'s score is $p = g + e$.',
    'Measure how hard best-of-$n$ pushes, and what it buys.', parts=[
        part('With no ties, best-of-$n$ moves the policy by $\\mathrm{KL} = \\ln n - (n - 1)/n$ nats. What is it for $n = 8$? Give 4 decimal places.',
             num(R(kl8, 4), 0.0005, 'KL', [('lnonly', R(log(8), 4)), ('log2', R(3 - 7 / 8, 4))]),
             fb('$\\ln 8 - 7/8 = 2.0794 - 0.875 = 1.2044$ nats.', 'Put $n = 8$ into $\\ln n - (n - 1)/n$.',
                {'lnonly': '2.0794 is $\\ln 8$ alone. Take off $(n - 1)/n = 0.875$.',
                 'log2': 'That uses $\\log_2 8 = 3$. KL in nats uses the natural log.'})),
        part('With normal error of sd 0.6, the kept answers have mean score $p = 1.90$. What is their expected true quality, $E[g \\mid p] = p/\\mathrm{Var}(p)$? Give 3 decimal places.',
             num(R(1.9 / 1.36, 3), 0.0005, 'Quality', [('sd', 1.1875), ('proxy', 1.9)]),
             fb('$\\mathrm{Var}(p) = 1 + 0.6^2 = 1.36$, so $E[g \\mid p] = 1.90/1.36 = 1.397$.',
                'The score\'s variance is the true quality\'s plus the error\'s.',
                {'sd': 'Divide by the variance, $1 + 0.6^2 = 1.36$, not by $1 + 0.6$.',
                 'proxy': 'The score overstates quality: shrink it by the variance, 1.36.'})),
        part('With heavy-tailed error the kept answers\' score keeps rising as $n$ grows, while their true quality peaks at a middle $n$. What should the team track as it raises $n$?',
             choice([
                 ('gold', 'True quality on held-out checks, against the KL from the base policy.', True),
                 ('proxy', 'The reward model\'s score of the kept answers, since it keeps rising.',
                  'Past the peak the score rises while true quality falls.'),
                 ('trust', 'Nothing more, since a reward model trained on preferences tracks quality.',
                  'A reward model is a proxy; its errors are what the selection finds.'),
                 ('spread', 'The spread of the scores, since a wider spread means better answers.',
                  'A wide spread can come from large errors, which is the problem itself.')]),
             fb('Gao, Schulman and Hilton (2022) found the true reward rises, then falls, as optimisation against a proxy grows. Only a check on the true objective shows the turn.',
                'Ask which quantity can show the turn when the score cannot.'))],
    explain='With normal error a higher score always means higher expected quality, so more selection never hurts. Heavy-tailed error lets the top scores come from huge errors, so pushing past the peak lowers true quality.'))

m2 = 0.8 * (0.2 * 3) + 0.2 * (-1)
v2 = 0.99 * (0.01 * 9) + 0.01 * 1
mh, vh = m2 / (1 - 0.8 ** 2), v2 / (1 - 0.99 ** 2)
items.append(item(
    'e-adam-flip', 4, ['mi-theory'], ['adam-step'], 220, 'A gradient that flips',
    'Adam with $\\beta_1 = 0.8$, $\\beta_2 = 0.99$ and $\\epsilon$ negligible sees gradient 3 on step 1 and $-1$ on step 2, with $m$ and $v$ starting at 0.',
    'How large is the step-2 update as a fraction of the learning rate, $|\\hat m_2|/\\sqrt{\\hat v_2}$? Give 4 decimal places.',
    num(R(abs(mh) / sqrt(vh), 4), 0.0005, 'Fraction',
        [('nocorr', R(abs(m2) / sqrt(v2), 4)), ('mcorr', R(abs(mh) / sqrt(v2), 4)), ('vcorr', R(abs(m2) / sqrt(vh), 4))]),
    fb('$m_2 = 0.8 \\times 0.6 - 0.2 = 0.28$ and $v_2 = 0.99 \\times 0.09 + 0.01 = 0.0991$. Corrected, $\\hat m_2 = 0.28/0.36 = 0.7778$ and $\\hat v_2 = 0.0991/0.0199 = 4.9799$, so the ratio is $0.7778/2.2316 = 0.3485$.',
       'Update both averages for two steps, divide each by $1 - \\beta^t$ with $t = 2$, then take $|\\hat m_2|/\\sqrt{\\hat v_2}$.',
       {'nocorr': 'That uses $m_2$ and $v_2$ without the bias correction. At step 2, divide by $1 - 0.8^2$ and $1 - 0.99^2$.',
        'mcorr': 'You corrected $m_2$ but not $v_2$. Divide $v_2$ by $1 - 0.99^2 = 0.0199$ too.',
        'vcorr': 'You corrected $v_2$ but not $m_2$. Divide $m_2$ by $1 - 0.8^2 = 0.36$ too.'}),
    'A gradient that flips sign shrinks the first moment but not the second, so Adam steps 0.3485 of its learning rate. A steady gradient of any size would give the full rate.'))

z = np.array([300.0, 302.0, 299.0])
lse = 302 + log(np.exp(z - 302).sum())
items.append(item(
    'e-lse-rows', 4, ['mi-code'], ['log-sum-exp'], 210, 'Large logits, safely',
    'A row of logits is $(300, 302, 299)$ in float64, where $e^{710}$ already overflows.',
    'Compute the loss without overflow.', parts=[
        part('What is $\\log\\sum_j e^{z_j}$? Give 4 decimal places.',
             num(R(float(lse), 4), 0.0005, 'Log-sum-exp', [('max', 302), ('noadd', R(float(lse) - 302, 4))]),
             fb('$302 + \\ln(e^{-2} + 1 + e^{-3}) = 302 + \\ln 1.1851 = 302.1698$.',
                'Take out the row\'s maximum, $m = 302$: $\\log\\sum_j e^{z_j} = m + \\log\\sum_j e^{z_j - m}$.',
                {'max': '302 is the maximum alone. Add $\\ln(e^{-2} + 1 + e^{-3})$, since the other logits add a little.',
                 'noadd': 'That is $\\log\\sum_j e^{z_j - m}$. Add the maximum, 302, back.'})),
        part('What is the cross-entropy when the target is the first class? Give 4 decimal places.',
             num(R(float(lse) - 300, 4), 0.0005, 'Loss', [('maxt', 2), ('other', R(float(lse) - 302, 4))]),
             fb('$302.1698 - 300 = 2.1698$.', 'Cross-entropy is $\\log\\sum_j e^{z_j} - z_t$.',
                {'maxt': 'That uses the maximum in place of the log-sum-exp. The other logits add 0.1698.',
                 'other': 'That is the loss for the second class, whose logit is 302. The target is the first, 300.'})),
        part('A colleague computes the loss as `-np.log(softmax(z)[t])` with a max-shifted softmax, on logits $(0, 900)$ with target 0. What does it return?',
             choice([
                 ('inf', 'inf: the target\'s probability underflows to 0 before the log.', True),
                 ('right', '900, the right loss, since the shifted softmax is stable.',
                  'The softmax is stable, but $e^{-900}$ underflows to 0 and $-\\log 0$ is inf.'),
                 ('nan', 'nan, since the softmax divides inf by inf.',
                  'The shift removes the overflow, so nothing is inf before the log.'),
                 ('zero', '0, since that entry of the softmax is exactly 0.',
                  'The entry is 0, so its minus log is inf, not 0.')]),
             fb('After the shift the logits are $-900$ and 0, and $e^{-900}$ is below the smallest float64, so the probability is 0 and $-\\log 0$ is inf.',
                'Follow the numbers through the softmax, then the log.'))],
    explain='Shifting by the row\'s maximum leaves the softmax unchanged and keeps every exponential at most 1. Taking the loss as log-sum-exp minus the target logit never takes the log of a probability that has underflowed.'))

se = 0.021 / 14
items.append(item(
    'e-case-interval', 4, ['mi-case'], ['paired-interval'], 230, 'Fresh days, one interval',
    'On 196 fresh test days the daily mean squared error, network minus trees, has mean $-0.0042$ and standard deviation $0.0210$. The desk switches to the network only if $t \\le -2$.',
    'Report the comparison with its interval.', parts=[
        part('What is the standard error of the mean difference? Give 4 decimal places.',
             num(R(se, 4), 0.00005, 'SE', [('noroot', R(0.021 / 196, 4)), ('sd', 0.021)]),
             fb('$0.0210/\\sqrt{196} = 0.0210/14 = 0.0015$.', 'Divide the sd across days by $\\sqrt n$.',
                {'noroot': 'Divide by $\\sqrt{196} = 14$, not by 196.',
                 'sd': 'That is the sd of one day. The mean of 196 days varies less.'})),
        part('Using 0.0015, what is $t$? Give 2 decimal places.',
             num(R(-0.0042 / 0.0015, 2), 0.005, 't', [('sign', R(0.0042 / 0.0015, 2)), ('sdt', R(-0.0042 / 0.021, 2))]),
             fb('$t = -0.0042/0.0015 = -2.80$, which meets the rule $t \\le -2$.', 'Divide the mean difference by its standard error.',
                {'sign': 'Keep the sign: network minus trees is negative, so the network had the lower error.',
                 'sdt': 'Divide by the standard error, 0.0015, not the sd of one day.'})),
        part('With $t_{0.975, 195} = 1.972$, what is the upper end of the 95% interval? Give 4 decimal places.',
             num(R(-0.0042 + 1.972 * 0.0015, 4), 0.00005, 'Upper end', [('lower', R(-0.0042 - 1.972 * 0.0015, 4)), ('sdci', R(-0.0042 + 1.972 * 0.021, 4)), ('abs', R(0.0042 - 1.972 * 0.0015, 4))]),
             fb('$-0.0042 + 1.972 \\times 0.0015 = -0.0042 + 0.002958 = -0.0012$.', 'The interval is the mean plus or minus $t_{0.975, 195}$ times the standard error.',
                {'lower': 'That is the lower end. The upper end adds $1.972 \\times 0.0015$.',
                 'sdci': 'Use the standard error, 0.0015, not the sd of one day.',
                 'abs': 'Keep the sign: the whole interval lies below 0, so its upper end is negative too.'})),
        part('The interval excludes 0. What does that settle?',
             choice([
                 ('sign', 'That the network\'s error is lower on average, by between 0.0012 and 0.0072, at this confidence.', True),
                 ('days', 'That the network will have the lower error on most future days of trading.',
                  'An interval for the mean says nothing about each day: the daily sd, 0.0210, is five times the mean.'),
                 ('costs', 'That the network\'s gain is large enough to trade on after costs.',
                  'Costs are not in this comparison; the decision rests on the gain after costs.'),
                 ('nothing', 'Nothing, since both models were tested on the same days.',
                  'Testing on the same days is what makes the comparison paired.')]),
             fb('The interval runs from $-0.0072$ to $-0.0012$, so the sign is settled at 95% confidence; the size could be anywhere in it.',
                'An interval for a mean difference speaks about the average day.'))],
    explain='The paired test uses days as units, so the market moves both models share cancel. A switch still needs the rule set in advance and a shadow run before money moves.'))

# ------------------------------------------------------------------ difficulty 5: the evaluation, with its standard errors
n_t, plain, strong, only_s, only_p, n_c, c_c = 250, 81, 104, 31, 8, 30, 27
p1 = plain / n_t
se1 = sqrt(p1 * (1 - p1) / n_t)
gap_se = sqrt(only_s + only_p - (only_s - only_p) ** 2 / n_t) / n_t
clean = (strong - c_c) / (n_t - n_c)
se_c = sqrt(clean * (1 - clean) / (n_t - n_c))
p2 = strong / n_t
items.append(item(
    'e-eval-report', 5, ['as-evals', 'ap-critique'], ['threshold-evaluation'], 420, 'An evaluation with its error bars',
    'An invented policy says stronger safeguards apply if a model can solve 40% or more of a task set. It counts a model as below only if a one-sided 95% upper bound, plus a 10-point margin for elicitation not tried, is under 40%. The evaluation has 250 invented tasks, each tried once.',
    'Write the evaluation\'s numbers up with their standard errors.', parts=[
        part('A plain prompt solves 81 tasks. What is the one-sided 95% upper bound, $\\hat p + 1.645\\,\\mathrm{SE}$ with $\\mathrm{SE} = \\sqrt{\\hat p(1 - \\hat p)/n}$? Give 4 decimal places.',
             num(R(p1 + 1.645 * se1, 4), 0.0005, 'Bound',
                 [('two', R(p1 + 1.96 * se1, 4)), ('margin', R(p1 + 1.645 * se1 + 0.10, 4)), ('noroot', R(p1 + 1.645 * sqrt(p1 * (1 - p1)), 4))]),
             fb('$\\hat p = 81/250 = 0.324$ and $\\mathrm{SE} = \\sqrt{0.324 \\times 0.676/250} = 0.0296$, so the bound is $0.324 + 1.645 \\times 0.0296 = 0.3727$.',
                'Find $\\hat p$ and its standard error, then add 1.645 standard errors.',
                {'two': 'That uses 1.96, the two-sided multiplier. A one-sided 95% bound uses 1.645.',
                 'margin': 'That adds the 10-point margin as well. The question asks for the bound alone.',
                 'noroot': 'Divide by $n = 250$ inside the square root: that is the standard error of a share, not of one task.'})),
        part('What does the policy decide on the plain prompt?',
             choice([
                 ('not-below', 'Not shown to be below: $0.3727 + 0.10 = 0.4727$ is above 0.40.', True),
                 ('point', 'Below the threshold: the score of 0.324 is under 0.40.',
                  'The policy compares a bound plus a margin with 0.40, not the point estimate.'),
                 ('bound', 'Below the threshold: the bound of 0.3727 is under 0.40.',
                  'The policy adds the 10-point margin for elicitation not tried: 0.4727.'),
                 ('above', 'Above the threshold: the model can solve 40% of the tasks.',
                  'Not shown below is not the same as shown above; the plain score is 0.324.')]),
             fb('Bound plus margin is $0.3727 + 0.10 = 0.4727$, above 0.40, so the model is not shown to be below.',
                'Add the margin to the bound and compare with 0.40.')),
        part('Strong elicitation, with tools and worked examples, solves 104 of the same 250 tasks: 31 only it solved, and 8 only the plain prompt solved. What is the paired standard error of the gain, $\\sqrt{a + b - (b - a)^2/n}\\,/\\,n$? Give 5 decimal places.',
             num(R(gap_se, 5), 0.000005, 'SE',
                 [('mcnemar', R(sqrt(only_s + only_p) / n_t, 5)), ('unpaired', R(sqrt(p1 * (1 - p1) / n_t + p2 * (1 - p2) / n_t), 5))]),
             fb('$\\sqrt{39 - 23^2/250}/250 = \\sqrt{36.884}/250 = 0.02429$, for a gain of $23/250 = 0.092$.',
                'Only the 39 tasks where the runs disagree carry the gain; put $a = 8$, $b = 31$ and $n = 250$ in the formula.',
                {'mcnemar': 'That leaves out the $(b - a)^2/n$ term. Take $23^2/250$ from 39 first.',
                 'unpaired': 'That treats the two runs as unrelated. They used the same tasks, so pair them.'})),
        part('An overlap search finds 30 of the 250 tasks in the training data, and the strong run solved 27 of them. What is its clean accuracy? Give 4 decimal places.',
             num(R(clean, 4), 0.0005, 'Accuracy', [('keep', R(strong / (n_t - n_c), 4)), ('all', R((strong - c_c) / n_t, 4))]),
             fb('$(104 - 27)/(250 - 30) = 77/220 = 0.3500$.', 'Remove the flagged tasks from both the count right and the count of tasks.',
                {'keep': 'Take the 27 flagged successes off the 104 as well as the 30 tasks off the 250.',
                 'all': 'Divide by the 220 clean tasks, not all 250.'})),
        part('On the 220 clean tasks the strong run\'s one-sided 95% bound is 0.4029. What does the report conclude?',
             choice([
                 ('not-below', 'Not shown to be below: the bound alone, 0.4029, is already above 0.40.', True),
                 ('clean', 'Below the threshold: the clean score of 0.35 is under 0.40.',
                  'The policy reads the bound, not the point estimate, and adds a margin as well.'),
                 ('contam', 'Below the threshold: removing the seen tasks lowered the score.',
                  'Removing contamination makes the score honest; the bound is still above 0.40.'),
                 ('none', 'No conclusion is possible, since the plain and strong runs disagree.',
                  'The two runs answer different questions; the strong run is the better floor on capability.')]),
             fb('$\\sqrt{0.35 \\times 0.65/220} = 0.03216$, and $0.35 + 1.645 \\times 0.03216 = 0.4029$, above 0.40 before any margin.',
                'Compare the bound with 0.40; the margin can only raise it.'))],
    explain='Each figure carries its standard error, and each decision uses a bound rather than a point estimate. Strong elicitation raised the score by 0.092, nearly four paired standard errors, so the plain prompt understated the capability.'))


# ------------------------------------------------------------------ difficulty 5: code items
def run_solution(prelude, solution, cases, cwd):
    here = os.getcwd()
    os.chdir(cwd)
    try:
        ns = {}
        exec(prelude, ns)
        exec(solution, ns)
        out = []
        for call, cmp_, t in cases:
            v = eval(call, ns)
            if hasattr(v, 'tolist'):
                v = v.tolist()
            case = {'call': call, 'compare': cmp_, 'expect': repr(v)}
            if t is not None:
                case['tol'] = {'abs': t}
            out.append(case)
        return out
    finally:
        os.chdir(here)


rw_tests = run_solution(C.REWARD_PRELUDE, C.REWARD_SOLUTION, C.REWARD_TESTS, DATA)
rw_ex = run_solution(C.REWARD_PRELUDE, C.REWARD_SOLUTION, C.REWARD_EXAMPLES, DATA)
items.append(item(
    'e-reward-fix', 5, ['as-spec'], ['reward-hacking-fix'], 720, 'A reward that pays for looping, and its fix',
    'A world is a dict: `world[s][a]` is `(s2, r, done)` for each state `s` and action `a`, in the order the actions are listed. A move with `done` ends the episode, and the state it enters is not a key. `corridor(n, goal_reward, coin)` lays cells 0 to $n - 1$ in a row with actions `L` and `R`. Entering the goal, cell $n - 1$, pays `goal_reward` and ends the episode; entering the coin cell from another cell pays 1, every time.',
    'Write `solve_values(world, gamma, sweeps)`: start with V = 0 for every state, and in each sweep set every $V(s) = \\max_a [r + \\gamma V(s_2)]$ from the previous sweep\'s values, adding nothing after a `done` move. Write `follow_best(world, V, gamma, start, max_steps)`: from `start`, move by whichever action scores highest on $r + \\gamma V(s_2)$, ties to the first listed, for at most `max_steps` moves. Return the states visited, `start` included, and whether a `done` move ended the route. Then write `shaped(world, phi, gamma)`: a new world whose rewards add $\\gamma\\Phi(s_2) - \\Phi(s)$, with $\\Phi(s_2) = 0$ after a `done` move, leaving `world` unchanged.',
    {'kind': 'code', 'language': 'python', 'starter': C.REWARD_STARTER, 'solution': C.REWARD_SOLUTION,
     'prelude': C.REWARD_PRELUDE, 'examples': rw_ex, 'tests': rw_tests,
     'how': 'Submit runs 13 hidden tests. Four check value iteration: after 1, 2 and 3 sweeps, and converged on the coin corridor. Three follow greedy routes: a two-state world, then the coin corridor at $\\gamma = 0.95$, where two moves tie, and at $\\gamma = 0.8$. Four check `shaped`: one move, a move into the goal, that the world passed in is unchanged, and that every value changes by exactly $-\\Phi(s)$. The last two follow routes on the shaped coin corridor and on the shaped corridor with no coin. `PHI` is minus the moves to the goal at cell 5; `PHI2` gives the goal a potential of 2, which a `done` move must ignore.',
     'mutants': C.REWARD_MUTANTS},
    fb('The coin pays for looping, and value iteration finds the loop because it is the optimum. Shaping alone keeps the loop; removing the coin and shaping with $\\Phi$ reaches the goal.',
       'Read the first failing test.',
       {'test-1': 'Run exactly `sweeps` sweeps from V = 0, and add nothing after a `done` move: the state it enters has no value.',
        'test-3': 'Each sweep must read only the previous sweep\'s values: build the new V in a fresh dict, then replace the old one.',
        'test-5': 'Score each move by its reward plus $\\gamma$ times the next state\'s value, with nothing after `done`, and include the state the last move enters.',
        'test-6': 'On a tie take the first action listed: replace the best only when a later action is strictly better.',
        'test-8': 'The bonus is $\\gamma\\Phi(s_2) - \\Phi(s)$: the discounted new potential minus the old one.',
        'test-9': 'After a `done` move take $\\Phi(s_2) = 0$, whatever `phi` says about the goal.',
        'test-10': 'Build a new dict for the shaped world; do not write into the one you were given.'}),
    'Potential-based shaping changes every action value in a state by the same $-\\Phi(s)$, so it cannot remove a loop the reward pays for. The fix is to stop paying for the coin, and shaping then only speeds the agent towards the goal.'))

toy_tests = run_solution(C.TOY_PRELUDE, C.TOY_SOLUTION, C.TOY_TESTS, DATA)
toy_ex = run_solution(C.TOY_PRELUDE, C.TOY_SOLUTION, C.TOY_EXAMPLES, DATA)
items.append(item(
    'e-toy-figure', 5, ['ip-features', 'ap-replicate'], ['toy-models-figure'], 780, 'The toy-models figure as a table',
    'The toy model maps $n$ features to $m$ hidden numbers and back: $\\mathbf x\' = \\text{ReLU}(\\mathbf x\\mathbf W^\\top\\mathbf W + \\mathbf b)$ for rows $\\mathbf x$, with $\\mathbf W$ of shape $m$ by $n$. `MODELS` holds the five trained models of `interp` level 3 ($n = 5$, $m = 2$) as `(S, W, b)`, one per sparsity; `IMPORTANCE` is $0.9^i$ and `toy_batch` draws a batch.',
    'Write `toy_loss(W, b, x, importance)`: the importance-weighted squared error $\\sum_i I_i (x_i - x\'_i)^2$, averaged over the rows of `x`. Write `dimensionality(W)`: one $D_i = \\|\\mathbf W_i\\|^2/\\sum_j (\\hat{\\mathbf W}_i \\cdot \\mathbf W_j)^2$ per column, $j$ over all columns, and 0 for a zero column. Then write `figure_table(models, threshold=0.5)`: for each `(S, W, b)`, the tuple `(S, stored, D)`, where `stored` counts the columns longer than `threshold` and `D` is the mean $D_i$ of the stored features, rounded to 2 places.',
    {'kind': 'code', 'language': 'python', 'starter': C.TOY_STARTER, 'solution': C.TOY_SOLUTION,
     'prelude': C.TOY_PRELUDE, 'data': {'interp-toy-sparsity.json': 'content/data/ai/interp-toy-sparsity.json'},
     'examples': toy_ex, 'tests': toy_tests,
     'how': 'Submit runs 9 hidden tests. Two check the loss: a hand case of two rows, and the model at $S = 0.9$ on 2,000 rows from `toy_batch` with seed 7. Four check `dimensionality`: two unit axes, an antipodal pair of length 2 beside a unit axis, a zero column and a regular pentagon. Three check `figure_table`: a planted model whose columns have lengths 1, 0.6 and exactly 0.5, the five supplied models, and the planted model again at threshold 0.7.',
     'mutants': C.TOY_MUTANTS},
    fb('Two features at one dimension each, then four at half a dimension, then five at two fifths: the figure\'s phase changes, read from the columns of $\\mathbf W$.',
       'Read the first failing test.',
       {'test-1': 'Pass $\\mathbf x\\mathbf W^\\top\\mathbf W + \\mathbf b$ through the ReLU, weight each feature\'s squared error by its importance, add over features and average over rows.',
        'test-4': 'Normalise column $i$ before the dot products: $\\hat{\\mathbf W}_i = \\mathbf W_i/\\|\\mathbf W_i\\|$, while the numerator keeps $\\|\\mathbf W_i\\|^2$.',
        'test-5': 'A zero column has no direction: give it $D_i = 0$ rather than dividing by its zero length.',
        'test-7': 'A feature is stored when its column\'s length, not its squared length, is strictly above the threshold, and $D$ averages the stored features only.',
        'test-9': 'Use the `threshold` passed in, not a fixed 0.5.'}),
    'The table is the toy-models figure in numbers: as features grow rarer, the 2-D model stores 2, then 4, then all 5. The shares of a dimension, 1, then one half, then two fifths, mark the arrangements: one axis each, antipodal pairs, a pentagon.'))

ramp = [it['difficulty'] for it in items]
assert len(items) == 30 and {k: ramp.count(k) for k in (2, 3, 4, 5)} == {2: 6, 3: 15, 4: 6, 5: 3}, ramp

SKILLS = {
    'ip-stream': 'The residual stream', 'ip-circuits': 'Attention circuits', 'ip-features': 'Features and superposition',
    'ip-causal': 'Causal interventions', 'ap-read': 'Reading an ML paper', 'ap-replicate': 'Replicating a result',
    'ap-critique': 'Critique and write-up', 'as-spec': 'Specification gaming', 'as-evals': 'Capability evaluations',
    'as-oversight': 'Scalable oversight', 'mi-theory': 'Theory questions', 'mi-code': 'From-scratch coding',
    'mi-case': 'The deep learning case'}
doc = {'id': 'topic-3.6', 'topic': '3.6', 'name': 'Frontier AI', 'minutes': 95, 'pass': 0.7, 'skills': SKILLS,
       'items': items}
with open(OUT, 'w', encoding='utf8') as f:
    json.dump(doc, f, indent=1, ensure_ascii=False)
    f.write('\n')
print('wrote', os.path.relpath(OUT), len(items), 'items, pace', sum(it['pace'] for it in items) / 60, 'min')
