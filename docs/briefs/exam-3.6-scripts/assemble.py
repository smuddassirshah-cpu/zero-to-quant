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
            'wrong': [{'id': w[0], 'value': w[1], 'tol': tol(w[2] if len(w) > 2 else t)} for w in wrong]}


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
    'e-induction-offset', 2, ['ip-circuits'], ['induction-offset'], 60, 'Five places back',
    'Sequences are BOS, then $k$ random tokens, then the same $k$ tokens again. In the second half, a head attends from each position $i$ to position $i - 9$, and the token there is the one the model predicts next.',
    'For what $k$ is this head an induction head?',
    num(10, 0, 'k', [('same', 9)]),
    fb('An induction head attends to the token after the earlier copy, at $i - k + 1$. So $k - 1 = 9$ and $k = 10$.',
       'The earlier copy of the token at position $i$ sits at $i - k$. Where does an induction head look?',
       {'same': 'With $k = 9$, position $i - 9$ holds the earlier copy of the current token itself: a same-token head. An induction head looks one place further on.'}),
    'With $k = 10$ the head reads the token that followed the earlier copy, so copying it predicts the repeat. A head at $i - k$ would only find the current token again.'))

items.append(item(
    'e-pairs-on', 2, ['ip-features'], ['feature-collisions'], 75, 'How often features collide',
    'A model stores 100 sparse features. Each is on with probability 0.01, independently of the others. Interference costs something only when two features are on in the same input.',
    'On average, how many pairs of features are on together in one input? Give 3 decimal places.',
    num(R(comb(100, 2) * 0.01 ** 2, 3), 0.0005, 'Pairs', [('ordered', R(100 * 99 * 0.01 ** 2, 3)), ('square', R(100 * 100 * 0.01 ** 2, 3))]),
    fb('There are $100 \\times 99/2 = 4950$ pairs, each on together with chance $0.01^2 = 0.0001$, so $4950 \\times 0.0001 = 0.495$.',
       'Count the pairs, then multiply by the chance that both features of a pair are on.',
       {'ordered': '0.990 counts each pair twice, once in each order. Divide by 2.',
        'square': '1 counts $100 \\times 100$ pairs, each feature paired with itself among them.'}),
    'On average an input holds 0.495 colliding pairs, yet any one pair is on together only once in 10,000 inputs. That rarity is what lets sparse features share dimensions.'))

items.append(item(
    'e-patched-value', 2, ['ip-causal'], ['patching-share'], 75, 'A quarter of the way back',
    'A prompt scores 3.0 in logit difference on its clean version and $-4.0$ on its corrupted twin. Pasting one head\'s clean output into the corrupted run recovers a share of 0.35.',
    'What logit difference did the patched run give? Give 2 decimal places.',
    num(R(-4.0 + 0.35 * 7.0, 2), 0.005, 'Logit difference',
        [('clean', R(0.35 * 3.0, 2)), ('fromclean', R(3.0 - 0.35 * 7.0, 2)), ('nocorr', R(-4.0 + 0.35 * 3.0, 2)), ('abs', 1.55)]),
    fb('The share is $(\\text{patched} - (-4.0))/(3.0 - (-4.0))$, so the patched run gives $-4.0 + 0.35 \\times 7 = -1.55$.',
       'A share measures the patched run from the corrupted run, as a part of the whole gap of 7.',
       {'clean': '1.05 is 0.35 of the clean difference alone. The share runs from the corrupted run, over the whole gap.',
        'fromclean': '0.55 is measured back from the clean run. The share counts from the corrupted run.',
        'nocorr': 'Start at $-4.0$, but move 0.35 of the whole gap, 7, not of 3.0.',
        'abs': 'Keep the sign: 0.35 of the way up from $-4.0$ is still below 0.'}),
    'Recovering 0.35 of the gap lands at $-1.55$, which still favours the corrupted answer. A share says how far the patch moved the run, not which answer wins.'))

items.append(item(
    'e-interaction-loo', 2, ['ap-read'], ['ablation-interaction'], 75, 'Two ways to measure A',
    'An invented paper adds parts A and B to a base model. Adding A alone gains 1.0 point. Dropping A from the model with both parts costs 3.0 points.',
    'What is the interaction of A and B, $y_{AB} - y_A - y_B + y_0$, in points? Give 1 decimal place.',
    num(R(3.0 - 1.0, 1), 0.05, 'Points', [('sum', 4.0), ('sign', -2.0), ('loo', 3.0)]),
    fb('Dropping A costs $y_{AB} - y_B = 3.0$ and adding A gains $y_A - y_0 = 1.0$. The interaction is their difference, $3.0 - 1.0 = 2.0$.',
       'Group the four terms as $(y_{AB} - y_B) - (y_A - y_0)$: A\'s gain with B on, minus its gain with B off.',
       {'sum': 'Adding the two gains counts them as if they stacked. The interaction is how much more A gains with B on: subtract.',
        'sign': 'That is A\'s gain with B off minus its gain with B on. Take the gain with B on first.',
        'loo': '3.0 is A\'s gain with B on. Subtract A\'s gain without B.'}),
    'A gains 3.0 with B but 1.0 without it, an interaction of 2.0, so the parts help each other. A paper that reports only leave-one-out costs from the full model hides this.'))

items.append(item(
    'e-potential-back', 2, ['as-spec'], ['potential-shaping'], 75, 'Reading a potential back',
    'A gridworld adds the bonus $F(s, s\') = \\gamma\\Phi(s\') - \\Phi(s)$ on every move, with $\\gamma = 0.8$. One move from a cell with $\\Phi(s) = -3$ earns $F = 0.5$.',
    'What is $\\Phi(s\')$, the potential of the cell it reached? Give 3 decimal places.',
    num(R((0.5 - 3) / 0.8, 3), 0.0005, 'Potential',
        [('sign', R((0.5 + 3) / 0.8, 3)), ('nogamma', -2.5), ('times', R((0.5 - 3) * 0.8, 3)), ('abs', R((3 - 0.5) / 0.8, 3))]),
    fb('$0.8\\,\\Phi(s\') = F + \\Phi(s) = 0.5 - 3 = -2.5$, so $\\Phi(s\') = -2.5/0.8 = -3.125$.',
       'Add $\\Phi(s)$ to $F$, then divide by $\\gamma$.',
       {'sign': '$\\Phi(s) = -3$ is negative: $0.5 + (-3) = -2.5$.',
        'nogamma': '$-2.5$ is $\\gamma\\Phi(s\')$. Divide by 0.8.',
        'times': 'Divide by the discount; do not multiply by it.',
        'abs': 'Keep the sign: $F + \\Phi(s) = -2.5$ is negative, so $\\Phi(s\')$ is too.'}),
    'The move reached a cell of slightly lower potential, $-3.125$ against $-3$, and still earned a positive bonus. A bonus of this form shifts every action value in a state by the same $-\\Phi(s)$, so the best policy stays the same.'))

items.append(item(
    'e-classes-from-loss', 2, ['mi-theory'], ['initial-loss'], 60, 'Counting classes from one number',
    'A classifier starts with small random weights, so its first predictions are nearly uniform. Its first training step prints a mean cross-entropy of 6.6846 nats.',
    'About how many classes does it predict over?',
    num(R(exp(6.6846)), 0.5, 'Classes', [('bits', R(2 ** 6.6846, 1))]),
    fb('A uniform guess over $V$ classes costs $\\ln V$, so $V = e^{6.6846} = 800$.',
       'Invert the rule for the first loss: loss $= \\ln V$.',
       {'bits': 'That reads the loss in bits, $2^{6.6846}$. Cross-entropy in nats uses the natural log, so take $e^{6.6846}$.'}),
    'The model has 800 classes. A first loss far above $\\ln V$ points to output weights that start too large, and one far below it also points to a bug, such as leaked labels.'))

# ------------------------------------------------------------------ difficulty 3
items.append(item(
    'e-constant-write', 3, ['ip-stream'], ['direct-attribution'], 120, 'A write the norm erases',
    'Two parts write into a stream of width 3: $\\mathbf p_1 = (2, 2, 2)$ and $\\mathbf p_2 = (1, 0, -1)$. The final layer norm has gain 1 and its divisor is frozen at $s = 0.5$. The logit-difference direction is $\\mathbf w = (2, -1, 1)$.',
    'What do the two parts\' direct contributions, $(\\mathbf p - \\bar p)/s \\cdot \\mathbf w$, add up to? Give 1 decimal place.',
    num(2.0, 0.05, 'Total', [('nocentre', 10.0), ('noscale', 1.0)]),
    fb('$\\mathbf p_1$ has mean 2, so $\\mathbf p_1 - \\bar p_1 = \\mathbf 0$ and it contributes 0. $\\mathbf p_2$ has mean 0, and $(2, 0, -2) \\cdot (2, -1, 1) = 2$. The total is 2.0.',
       'Centre each part first, then divide by $s$ and dot with $\\mathbf w$.',
       {'nocentre': 'Centre each part: $\\mathbf p_1$ is constant, so the norm removes it entirely.',
        'noscale': 'Divide the centred parts by the frozen $s = 0.5$.'}),
    'Adding the same number to every coordinate leaves a layer norm\'s output unchanged, so $\\mathbf p_1$ cannot move a logit difference directly. Only $\\mathbf p_2$ counts, with 2.0.'))

E = {'A': np.array([1.0, 0.0]), 'B': np.array([0.0, 1.0]), 'C': np.array([0.6, 0.8])}
lg = np.array([E[t] @ E['C'] for t in 'ABC'])
pr = np.exp(lg) / np.exp(lg).sum()
items.append(item(
    'e-tied-lens', 3, ['ip-stream'], ['logit-lens'], 120, 'The lens with a tied head',
    'A model\'s head is tied: $\\mathbf W_U = \\mathbf W_E^\\top$. Its three tokens have embeddings A $= (1, 0)$, B $= (0, 1)$ and C $= (0.6, 0.8)$. The current token is C, and the logit lens reads the stream after the embedding: C\'s embedding alone, with no norm and no position.',
    'What chance does the lens give C as the next token? Give 4 decimal places.',
    num(R(float(pr[2]), 4), 0.0005, 'Chance', [('uniform', R(1 / 3, 4)), ('B', R(float(pr[1]), 4)), ('raw', 1)]),
    fb('The logits are the dot products with each embedding: 0.6, 0.8 and 1. Then $e^{1}/(e^{0.6} + e^{0.8} + e^{1}) = 2.7183/6.7659 = 0.4018$.',
       'With a tied head the logits are the stream\'s dot products with each token\'s embedding.',
       {'uniform': 'The stream is not empty: each logit is a dot product with C\'s embedding.',
        'B': '0.3289 is B\'s chance. C scores highest, since its embedding dots with itself to 1.',
        'raw': '1 is C\'s logit. Pass the three logits through the softmax.'}),
    'C, the current token, gets the top chance, 0.4018. With a tied head the lens after the embedding mostly reads back the input, so it says little yet about the next token.'))

items.append(item(
    'e-shifting-head', 3, ['ip-circuits'], ['ov-circuit'], 110, 'A head that writes the next token',
    'A head\'s OV circuit, on five tokens, maps token $t$ to token $t + 1$ (mod 5): whatever it attends to, it writes the next token. At one query it puts weight 0.7 on a key holding token 3 and 0.3 on a key holding token 4.',
    'What weight does its output put on token 0? Give a decimal.',
    num(0.3, 0.005, 'Weight', [('copy', 0), ('which', 0.7)]),
    fb('Token 3 is written as token 4, and token 4 as token 0 (mod 5). So token 0 gets the 0.3 that went to token 4.',
       'Send each attended token through the OV map, then add the weights that land on token 0.',
       {'copy': 'That treats the head as a copier. Its OV circuit writes $t + 1$, so token 4 becomes token 0.',
        'which': '0.7 lands on token 4, from token 3. Token 0 comes from token 4.'}),
    'Token 0 gets 0.3. The QK circuit decides where a head looks and the OV circuit what it writes there. Writing the next token is a different job from copying, even with the same attention.'))

items.append(item(
    'e-patch-together', 3, ['ip-causal'], ['patching-pairs'], 120, 'Two heads at once',
    'On a prompt pair, pasting head A\'s clean output into the corrupted run recovers a share of 0.30. Head B\'s alone recovers 0.25. Pasting both together recovers 0.90.',
    'How much more do the two recover together than their two shares added? Give 2 decimal places.',
    num(R(0.90 - 0.30 - 0.25, 2), 0.005, 'Share', [('sum', 0.55), ('left', 0.1), ('max', 0.6)]),
    fb('$0.90 - (0.30 + 0.25) = 0.35$.',
       'Add the two single-head shares, then compare them with the share of the joint patch.',
       {'sum': '0.55 is the two shares added. The question asks how far the joint patch goes beyond that.',
        'left': '0.10 is what the joint patch still misses. Compare it with the two single patches instead.',
        'max': 'Take off both single shares, not only A\'s.'}),
    'Each head restores little alone, but the pair restores most of the gap, 0.35 more than the two added. The behaviour needs both at once, so ranking heads one at a time would miss it.'))

items.append(item(
    'e-exponent-from-percent', 3, ['ap-read'], ['log-log-slope'], 100, 'A cut per doubling',
    'A paper says each doubling of parameters cuts its loss by 5%, and fits $L \\propto N^{-\\alpha}$.',
    'What exponent $\\alpha$ does that imply? Give 4 decimal places.',
    num(R(-math.log2(0.95), 4), 0.0005, 'Exponent', [('pct', 0.05), ('ln', R(-log(0.95), 4)), ('decade', R(-math.log10(0.95), 4)), ('gain', R(math.log2(1.05), 4))]),
    fb('Doubling the parameters multiplies the loss by $2^{-\\alpha} = 0.95$, so $\\alpha = -\\log_2 0.95 = 0.0740$.',
       'A doubling is one step of 1 in $\\log_2 N$, so the slope of $\\log_2 L$ against $\\log_2 N$ is $-\\alpha$.',
       {'pct': '0.05 is the cut itself. The exponent is minus the base-2 log of what remains, 0.95.',
        'ln': 'That is $-\\ln 0.95$. A doubling is a step of $\\ln 2$ in $\\ln N$: divide by it.',
        'decade': 'That is $-\\log_{10} 0.95$, the slope for a tenfold rise. The cut is for a doubling: use the base-2 log.',
        'gain': 'A 5% cut leaves 0.95 of the loss, not $1/1.05$ of it.'}),
    'An exponent of 0.0740 sounds small, yet it takes 5% off the loss for each doubling of parameters. If the loss has a floor, the slope of $\\log L$ understates the exponent of $L - E$.'))

hr = 10 + sqrt(90)
items.append(item(
    'e-huber-tenfold', 3, ['ap-replicate'], ['huber-loss'], 130, 'Where Huber forgives',
    'A scaling-law fit scores residuals with the Huber loss, $\\delta = 10^{-3}$: half the square inside $\\pm\\delta$, and $\\delta(|r| - \\delta/2)$ outside.',
    'How large must $|r|$ be for half its square to be 10 times its Huber loss? Give the answer in units of $10^{-3}$, to 2 decimal places.',
    num(R(hr, 2), 0.005, 'Residual', [('nohalf', 20), ('small', R(10 - sqrt(90), 2))]),
    fb('Outside the band, $r^2/2 = 10\\delta(r - \\delta/2)$ gives $r^2 - 20\\delta r + 10\\delta^2 = 0$, so $r = (10 + \\sqrt{90})\\delta = 19.49 \\times 10^{-3}$.',
       'Set half the square equal to 10 times the straight-line part, and solve the quadratic for $r/\\delta$.',
       {'nohalf': 'That drops the $-\\delta/2$ in the Huber line. Keep it: the quadratic is $r^2 - 20\\delta r + 10\\delta^2 = 0$.',
        'small': '0.51 lies inside $\\pm\\delta$, where the Huber loss is half the square too. Take the root outside the band.'}),
    'A residual of $19.49 \\times 10^{-3}$ in $\\log L$, a run about 2% off, already counts ten times less under Huber than under squared error. That is why one bad run barely moves the fit.'))

items.append(item(
    'e-seeds-in-budget', 3, ['ap-replicate'], ['replication-budget'], 110, 'Seeds the budget allows',
    'A replication target allows 2 minutes of browser time for a phase-diagram grid of 5 by 4 cells. One toy run costs $4.2 \\times 10^{8}$ FLOPs, and the browser does about $2.1 \\times 10^{9}$ FLOPs a second.',
    'How many seeds per cell does the budget allow?',
    num(R(120 / (20 * (4.2e8 / 2.1e9))), 0, 'Seeds', [('nocells', R(120 / (4.2e8 / 2.1e9))), ('mins', 0.5)]),
    fb('One run takes $4.2 \\times 10^8/(2.1 \\times 10^9) = 0.2$ s. The budget is 120 s over 20 cells, 6 s a cell, so 30 seeds.',
       'Find the seconds per run, then share the 120 seconds among the 20 cells.',
       {'nocells': '600 runs fit in all, but they are shared among 20 cells.',
        'mins': 'Turn 2 minutes into 120 seconds first.'}),
    'Writing the budget into the target before any run fixes the seeds at 30 a cell, so a disappointing cell cannot be rerun until it matches. It also leaves room to report how many seeds agree.'))

items.append(item(
    'e-sd-for-claim', 3, ['ap-critique'], ['detectable-gain'], 120, 'How noisy may the gaps be',
    'A paper claims a gain of 0.5 points from 4 paired seeds. Use $z_{0.975} + z_{0.8} = 2.802$ for 80% power, two-sided at 5%.',
    'Above what standard deviation of the per-seed gaps can its 4 seeds no longer detect a 0.5-point gain? Give 3 decimal places.',
    num(R(0.5 * 2 / 2.802, 3), 0.0005, 'sd', [('nosqrt', R(0.5 / 2.802, 3)), ('times', R(0.5 * 2.802 / 2, 4), 0.0006), ('n', R(0.5 * 4 / 2.802, 3))]),
    fb('The smallest detectable gain is $2.802\\,s_d/\\sqrt n$. Setting $2.802\\,s_d/\\sqrt 4 = 0.5$ gives $s_d = 0.5 \\times 2/2.802 = 0.357$.',
       'Write the smallest gain $n$ paired seeds detect, set it to 0.5 with $n = 4$, and solve for $s_d$.',
       {'nosqrt': 'Multiply by $\\sqrt 4 = 2$: four seeds halve the standard error.',
        'times': 'Solve for $s_d$: divide by 2.802; do not multiply.',
        'n': 'The standard error shrinks with $\\sqrt n$, not with $n$.'}),
    'If the paper\'s gaps vary by more than 0.357 across seeds, its 4 seeds cannot test a 0.5-point claim. A reader can check that only if the paper prints the per-seed gaps.'))

items.append(item(
    'e-bonferroni-count', 3, ['ap-critique'], ['multiple-tests'], 100, 'How many benchmarks it can afford',
    'A paper\'s best benchmark result has $p = 0.004$. It holds the family-wise error at 5% with Bonferroni, testing each of its $m$ benchmarks at $0.05/m$.',
    'What is the largest $m$ for which that result still counts as a win?',
    num(12, 0, 'Benchmarks', [('up', 13)]),
    fb('It needs $0.004 \\le 0.05/m$, so $m \\le 12.5$: 12 benchmarks, where the bar is $0.05/12 = 0.00417$.',
       'Solve $0.004 \\le 0.05/m$ for $m$, keeping $m$ whole.',
       {'up': 'At 13 the bar is $0.05/13 = 0.00385$, below 0.004. Round down.'}),
    'A paper that ran more than 12 benchmarks cannot count this result as a win under Bonferroni. So a threats section must say how many were tested, not only which were shown.'))

items.append(item(
    'e-passk-reaches-one', 3, ['as-evals'], ['pass-at-k'], 110, 'How many tries for 90%',
    'A task was sampled 12 times and 3 samples succeeded. The unbiased estimate is pass@$k = 1 - \\binom{n - c}{k}/\\binom{n}{k}$.',
    'What is the smallest $k$ for which it reaches 0.9?',
    num(6, 0, 'k', [('five', 5), ('replace', 9), ('inverse', 4)]),
    fb('$\\binom{9}{k}/\\binom{12}{k}$ is $84/924 = 0.0909$ at $k = 6$, so pass@6 $= 0.9091$. At $k = 5$ it is $126/792 = 0.1591$, and pass@5 $= 0.8409$.',
       'Compute $1 - \\binom{9}{k}/\\binom{12}{k}$ for $k = 1, 2, 3, \\dots$ until it first reaches 0.9.',
       {'five': 'pass@5 is $1 - 126/792 = 0.8409$, still under 0.9.',
        'replace': '9 comes from drawing with replacement, $1 - 0.75^k \\ge 0.9$. The estimate draws without replacement from the 12 samples, which reaches 0.9 sooner.',
        'inverse': '$1/0.25 = 4$ tries succeed once on average, but pass@4 is only $1 - 126/495 = 0.7455$.'}),
    'The estimate reaches 0.9 at $k = 6$. Drawing without replacement from 12 samples that hold 3 successes finds a success faster than independent draws at a rate of 0.25 would.'))

pdep = 1 - 0.95 ** (1 / 10000)
pdep = 1 - 0.9 ** (1 / 2500)
items.append(item(
    'e-rate-for-deployment', 3, ['as-evals'], ['deployment-risk'], 110, 'A target for after release',
    'After release a model will face 2,500 independent attack attempts. Its developer wants at most a 10% chance that any of them succeeds.',
    'What per-attempt success rate is the most that allows? Give the answer in units of $10^{-5}$, to 2 decimal places.',
    num(R(pdep * 1e5, 2), 0.005, 'Rate', [('approx', 4.0), ('tenth', R((1 - 0.1 ** (1 / 2500)) * 1e5, 2))]),
    fb('No success in 2,500 tries has chance $(1 - p)^{2500}$, which must be at least 0.9. So $p \\le 1 - 0.9^{1/2500} = 4.21 \\times 10^{-5}$.',
       'Find the rate $p$ at which 2,500 failures in a row have chance 0.9.',
       {'approx': '$0.1/2500$ treats the chances as adding up. The exact limit is $1 - 0.9^{1/2500}$, a little higher.',
        'tenth': 'That makes failure, not success, the 10% event: it solves $(1 - p)^{2500} = 0.1$. Keep the chance of no success at 0.9.'}),
    'The limit is $4.21 \\times 10^{-5}$. By the rule of three, showing a rate that low by red-teaming alone would take about $3/p$, near 71,000 clean attempts. A deployment target can need far more testing than a release check.'))

items.append(item(
    'e-debate-budget', 3, ['as-oversight'], ['debate-rounds'], 100, 'Twelve steps',
    'In a halving debate the judge checks one addition each round, that the two half sums add up to the claim, and reads one number at the end. The judge can afford 12 steps in all, counting each addition check and the final read as one step.',
    'What is the longest list of numbers a debate within that budget can settle?',
    num(2 ** 11, 0, 'Numbers', [('twelve', 2 ** 12), ('ten', 2 ** 10)]),
    fb('12 steps are 11 rounds and the final read. Eleven halvings take $2^{11} = 2048$ numbers down to one.',
       'Each round halves the list; count the rounds the budget leaves after the final read.',
       {'twelve': '4096 needs 12 rounds plus the read, 13 steps.',
        'ten': '1024 needs only 10 rounds; the budget allows 11.'}),
    'Doubling the list costs the judge one more step, so 12 steps settle 2,048 numbers. It works because a false total must hide its error in one half or the other.'))

items.append(item(
    'e-student-from-pgr', 3, ['as-oversight'], ['weak-to-strong'], 110, 'Where the student lands',
    'In an invented weak-to-strong study the weak teacher is right on 54% of test items, and the strong model trained on true labels on 84%. The strong student trained on the teacher\'s labels recovers 40% of the performance gap.',
    'What accuracy does the student reach? Give 2 decimal places.',
    num(R(0.54 + 0.4 * 0.3, 2), 0.005, 'Accuracy', [('ofceiling', R(0.4 * 0.84, 2)), ('fromtop', R(0.84 - 0.4 * 0.3, 2)), ('ofweak', R(0.54 * 1.4, 2))]),
    fb('PGR $= (s - 0.54)/(0.84 - 0.54) = 0.4$, so $s = 0.54 + 0.4 \\times 0.30 = 0.66$.',
       'The student sits 0.4 of the way from the teacher\'s 0.54 to the ceiling\'s 0.84.',
       {'ofceiling': '0.34 is 0.4 of the ceiling. PGR is a share of the gap above the teacher.',
        'fromtop': 'That measures 0.4 of the gap down from the ceiling. PGR counts up from the teacher.',
        'ofweak': 'PGR is a share of the gap, not a 40% rise on the teacher\'s accuracy.'}),
    'The student, at 0.66, beats its teacher by 12 points yet leaves 18 of the 30-point gap. If the teacher\'s errors follow a pattern, as a person\'s do, the student can learn those errors too.'))

items.append(item(
    'e-masked-share', 3, ['mi-code'], ['causal-mask'], 100, 'How much a mask hides',
    'A causal mask for a context of 64 tokens sets to $-\\infty$ every score whose key comes after its query.',
    'What share of the $64 \\times 64$ scores does it mask? Give 4 decimal places.',
    num(R(63 / 128, 4), 0.0005, 'Share', [('half', 0.5), ('diag', R(65 / 128, 4))]),
    fb('Row $i$ masks the $63 - i$ keys after it: $0 + 1 + \\dots + 63 = 64 \\times 63/2 = 2016$ in all. As a share, that is $2016/4096 = 0.4922$.',
       'Count the masked entries row by row, then divide by $64^2$.',
       {'half': 'Just under half: the diagonal is kept, since each query sees its own key.',
        'diag': 'That masks the diagonal as well, or counts the kept scores. A query may see its own key.'}),
    'The mask hides 0.4922 of the scores, yet a plain implementation still computes all $T^2$ of them. The cost of attention stays $O(T^2 d)$ either way.'))

items.append(item(
    'e-pooled-rows', 3, ['mi-case'], ['independent-units'], 110, 'Rows or days',
    'A researcher pools 20,000 test rows, 80 firms on each of 250 days, and finds $t = 9.6$ for a network minus a linear model, as if every row were independent. Suppose instead that each day\'s 80 rows move together completely, sharing one market shock.',
    'Treating the days as the independent units, what is the honest $t$? Give 2 decimal places.',
    num(R(9.6 / sqrt(80), 2), 0.005, 't', [('n', R(9.6 / 80, 2)), ('days', R(9.6 / sqrt(250), 2)), ('keep', 9.6)]),
    fb('With each day\'s rows identical, the data hold 250 independent values, not 20,000. The standard error grows by $\\sqrt{80} = 8.944$, so $t = 9.6/8.944 = 1.07$.',
       'The standard error shrinks with the square root of the number of independent units.',
       {'n': 'Divide by $\\sqrt{80}$, not by 80: the standard error grows with the square root.',
        'days': 'Divide by the root of the rows per day, $\\sqrt{80}$, not the root of the number of days.',
        'keep': '9.6 counts the 80 rows of one day as 80 separate pieces of evidence.'}),
    'Real days fall between the two cases, which is why the case tests over days. Here the pooled 9.6 shrinks to 1.07, short of 2.'))

# ------------------------------------------------------------------ difficulty 4
items.append(item(
    'e-sae-two-codes', 4, ['ip-features'], ['sae-trade-off'], 220, 'Two codes for one activation',
    'A sparse autoencoder has decoder columns $\\mathbf d_1 = (1, 0)$ and $\\mathbf d_2 = (0.6, 0.8)$ and no decoder bias. For an activation $\\mathbf h = (1.1, 0.4)$ its loss is the sum of squared errors (not their mean) plus a penalty, $\\|\\mathbf h - \\hat{\\mathbf h}\\|^2 + \\lambda\\sum_i f_i$, with $\\hat{\\mathbf h} = f_1\\mathbf d_1 + f_2\\mathbf d_2$. Compare two codes, A $= (0.8, 0.5)$ and B $= (1.1, 0)$.',
    'Weigh reconstruction against sparsity.', parts=[
        part('With $\\lambda = 0.3$, what is code A\'s loss? Give 2 decimal places.',
             num(R(0.3 * 1.3, 2), 0.005, 'Loss', [('nolam', 0), ('count', 0.6)]),
             fb('$0.8\\,\\mathbf d_1 + 0.5\\,\\mathbf d_2 = (1.1, 0.4)$, an exact fit, so the loss is $0.3 \\times (0.8 + 0.5) = 0.39$.',
                'Decode the code, find the squared error, then add $\\lambda$ times the sum of the latents.',
                {'nolam': 'The fit is exact, but the penalty still counts: $0.3 \\times 1.3$.',
                 'count': 'The penalty adds the latents\' values, 0.8 and 0.5, not the number of active latents.'})),
        part('With $\\lambda = 0.3$, what is code B\'s loss? Give 2 decimal places.',
             num(R(0.16 + 0.3 * 1.1, 2), 0.005, 'Loss', [('mean', R(0.08 + 0.33, 2)), ('nolam', 0.16)]),
             fb('$\\hat{\\mathbf h} = (1.1, 0)$ misses by $(0, 0.4)$, a squared error of 0.16. With $0.3 \\times 1.1 = 0.33$, the loss is 0.49.',
                'Decode B, find the squared error, then add the penalty.',
                {'mean': 'That averages the squared error over the two coordinates. The loss adds them.',
                 'nolam': 'Add the penalty, $0.3 \\times 1.1 = 0.33$.'})),
        part('Above what $\\lambda$ does code B have the lower loss? Give 1 decimal place.',
             num(R(0.16 / 0.2, 1), 0.05, 'Lambda', [('mean', 0.4)]),
             fb('A costs $1.3\\lambda$ and B $0.16 + 1.1\\lambda$. B is lower once $0.2\\lambda > 0.16$, so for $\\lambda > 0.8$.',
                'Write both losses as functions of $\\lambda$ and find where they cross.',
                {'mean': 'That uses half the squared error, 0.08. The loss adds the two coordinates: 0.16.'}))],
    explain='A small penalty buys an exact fit with two latents; past $\\lambda = 0.8$ the sparser code wins and accepts an error of 0.16.'))

items.append(item(
    'e-mean-ablation-stream', 4, ['ip-causal'], ['ablation-baseline'], 220, 'What zeroing takes away',
    'Over the data, a head writes $(2, 0)$, $(0, 2)$, $(2, 2)$ and $(0, 0)$ at four positions. At the third position the residual stream is $(3, 1)$, which includes that head\'s write $(2, 2)$. A later part reads the stream along $\\mathbf w = (1, 1)$.',
    'Compare the two kinds of ablation.', parts=[
        part('At the third position, what is the reading $\\mathbf w \\cdot \\mathbf x$ with the head zero-ablated?',
             num(0, 0, 'Reading', [('full', 4), ('mean', 2)]),
             fb('Zeroing removes $(2, 2)$, leaving $(1, -1)$, read as $1 - 1 = 0$.',
                'Take the head\'s write out of the stream, then read it along $\\mathbf w$.',
                {'full': '4 is the reading with the head in place. Remove its write $(2, 2)$ first.',
                 'mean': '2 is the mean-ablated reading. Zero ablation puts nothing in the head\'s place.'})),
        part('At the third position, what is the reading with the head mean-ablated?',
             num(2, 0, 'Reading', [('zero', 0), ('full', 4)]),
             fb('The head\'s mean output is $(1, 1)$. Swapped in for $(2, 2)$ it gives $(2, 0)$, read as 2.',
                'Replace the head\'s write by its mean over the four positions.',
                {'zero': '0 is the zero-ablated reading. Mean ablation puts the head\'s average write back.',
                 'full': '4 is the reading with the head in place. Swap in its mean, $(1, 1)$.'})),
        part('At the fourth position the head writes $(0, 0)$ and the stream is $(1, 3)$. What is the reading with the head mean-ablated?',
             num(6, 0, 'Reading', [('zero', 4), ('write', 2)]),
             fb('The head wrote nothing there, so mean ablation puts its average write $(1, 1)$ into the stream: $(1, 3) + (1, 1) = (2, 4)$, read as 6.',
                'Replace the head\'s write, here $(0, 0)$, by its mean $(1, 1)$, then read the stream along $\\mathbf w$.',
                {'zero': '4 is the reading with the head zeroed, or left alone: it wrote nothing here. Mean ablation adds its average write.',
                 'write': '2 is the reading of the mean write alone. Add it to the rest of the stream, $(1, 3)$, which reads 4.'}))],
    explain='Zeroing moved the reading by 4 and mean ablation by 2, so half the drop came from deleting the head\'s average write. Where the head wrote nothing, zeroing changes nothing but mean ablation adds that average back, 2 to the reading.'))

g1 = 0.75 ** (1 / 3)
items.append(item(
    'e-loop-discount', 4, ['as-spec'], ['discount-and-gaming'], 220, 'The ring that pays every third step',
    'A robot walks round a ring of three cells. A pad in one cell pays 3 each time the robot steps onto it, so going round and round collects 3 on every third move. A goal off the ring pays $G$ on entry and ends the episode. A reward earned on move $t$ counts $\\gamma^{t - 1}$.',
    'Find where going round takes over.', parts=[
        part('The goal is 3 moves from the pad cell and $G = 12$. Starting on the pad cell, going round for ever is worth the sum of $3\\gamma^2, 3\\gamma^5, \\dots$. Above what discount $\\gamma$ does going round win? Give 4 decimal places.',
             num(R(g1, 4), 0.0005, 'Discount', [('cube', 0.75), ('square', R(sqrt(0.75), 4)), ('other', R(0.25 ** (1 / 3), 4))]),
             fb('The ring is worth $3\\gamma^2/(1 - \\gamma^3)$ and the goal $12\\gamma^2$. Equal when $1 - \\gamma^3 = 0.25$, so $\\gamma^3 = 0.75$ and $\\gamma = 0.9086$.',
                'Set the two values equal, cancel $\\gamma^2$, and solve for $\\gamma^3$.',
                {'cube': '0.75 is $\\gamma^3$. Take its cube root.',
                 'square': 'That takes a square root. The ring repeats every third move, so the sum has the ratio $\\gamma^3$: take a cube root.',
                 'other': 'That is the cube root of 0.25. Solve $1 - \\gamma^3 = 0.25$, so $\\gamma^3 = 0.75$.'})),
        part('Now $\\gamma = 0.95$ and $G = 28$. A goal $k$ moves from the pad cell is worth $28 \\times 0.95^{k - 1}$. What is the largest $k$ for which heading for the goal still beats going round?',
             num(8, 0, 'Moves', [('nine', 9), ('seven', 7)]),
             fb('Going round is worth $3 \\times 0.95^2/(1 - 0.95^3) = 18.98$. The goal is worth $28 \\times 0.95^7 = 19.55$ at 8 moves but $28 \\times 0.95^8 = 18.58$ at 9, so $k = 8$.',
                'Find the ring\'s value at 0.95, then the goal\'s value at $k = 2, 3, 4, \\dots$ until it falls below.',
                {'nine': 'At 9 moves the goal is worth $28 \\times 0.95^8 = 18.58$, below the ring\'s 18.98.',
                 'seven': 'At 8 moves the goal is still worth 19.55, above the ring\'s 18.98.'})),
        part('At $\\gamma = 0.95$ with a goal of $G = 9$ three moves from the pad cell, below what payout does the goal win over going round? Give 2 decimal places.',
             num(R(9 * (1 - 0.95 ** 3), 2), 0.005, 'Payout', [('square', R(9 * (1 - 0.95 ** 2), 2)), ('one', R(1 - 0.95 ** 3, 2))]),
             fb('A payout $c$ makes the ring worth $c\\gamma^2/(1 - \\gamma^3)$ and the goal $9\\gamma^2$. Equal when $c = 9 \\times (1 - 0.95^3) = 1.28$.',
                'Replace the 3 by $c$, set the ring equal to the goal, and solve for $c$.',
                {'square': 'That uses $1 - \\gamma^2$. The sum repeats every third move, with ratio $\\gamma^3$.',
                 'one': '0.14 is $1 - \\gamma^3$ alone. Multiply by $G = 9$.'}))],
    explain='Going round wins above $\\gamma = 0.9086$ because the pad pays for ever while the goal pays once. Changing the discount only moves that line; the fix is to stop the pad paying more than the goal is worth.'))

items.append(item(
    'e-l2-inside-adam', 4, ['mi-theory'], ['adamw'], 220, 'A penalty inside the ratio',
    'A weight $w = 3$ is trained with Adam at learning rate 0.002 and an L2 penalty $\\lambda = 0.05$ added to its gradient, so the penalty adds $\\lambda w = 0.15$. Take $\\epsilon$ as negligible.',
    'Compare the penalty inside Adam with AdamW\'s decay.', parts=[
        part('The data gradient is $-0.1$. By how much does Adam\'s first step change $w$? Give the answer in units of $10^{-3}$, with its sign.',
             num(-2, 0.005, 'Step', [('nopen', 2), ('prop', R(-0.002 * 0.05 * 1000, 2)), ('uncorr', R(-0.002 * sqrt(10) * 1000, 4), 0.0005)]),
             fb('The gradient Adam sees is $-0.1 + 0.15 = 0.05$. After bias correction $\\hat m_1 = g$ and $\\hat v_1 = g^2$, so the step is $0.002 \\times \\mathrm{sign}(g)$ downhill: $w$ falls by $2 \\times 10^{-3}$.',
                'Add the penalty to the data gradient first. Adam\'s first step divides the corrected first moment by the root of the corrected second.',
                {'nopen': 'That ignores the penalty. With it the gradient is $0.05$, which is positive, so $w$ falls.',
                 'prop': 'That is $0.002 \\times 0.05$, a step proportional to the gradient. Adam divides by $\\sqrt{\\hat v}$, which cancels the size.',
                 'uncorr': 'That leaves out the bias correction: $0.1g/\\sqrt{0.001 g^2} = \\sqrt{10}$. Corrected, the ratio is 1.'})),
        part('With AdamW, which decays the weight by $\\eta\\lambda w$ outside the ratio, how far does the decay move $w$ on that step? Give the answer in units of $10^{-3}$.',
             num(R(0.002 * 0.05 * 3 * 1000, 4), 0.0005, 'Decay', [('adam', 2)]),
             fb('$\\eta\\lambda w = 0.002 \\times 0.05 \\times 3 = 3 \\times 10^{-4}$, which is $0.3 \\times 10^{-3}$.',
                'Multiply the learning rate, $\\lambda$ and $w$.',
                {'adam': 'That is the size of Adam\'s step with the penalty inside. AdamW\'s decay is $\\eta\\lambda w$ itself.'})),
        part('Now the data gradient is 20 instead. What share of the gradient that Adam normalises comes from the penalty? Give 4 decimal places.',
             num(R(0.15 / 20.15, 4), 0.00005, 'Share', [('lam', 0.05)]),
             fb('The gradient is $20 + 0.15 = 20.15$, of which the penalty is $0.15/20.15 = 0.0074$.',
                'Add the penalty to the data gradient and take its part.',
                {'lam': '0.05 is $\\lambda$. The penalty\'s part of the gradient is $\\lambda w = 0.15$ out of 20.15.'}))],
    explain='Inside Adam a small gradient plus a penalty gets a full-size step, here $2 \\times 10^{-3}$, 6.7 times AdamW\'s decay, while beside a large data gradient the penalty is drowned. AdamW decays every weight by the same share, $\\eta\\lambda$, whatever its gradient.'))

zl = np.array([1000.0, 998.0, 997.0])
sm = np.exp(zl - zl.max()) / np.exp(zl - zl.max()).sum()
items.append(item(
    'e-ce-gradient', 4, ['mi-code'], ['softmax-gradient'], 210, 'The gradient of a loss on large logits',
    'A softmax cross-entropy has logits $(1000, 998, 997)$ and target class 0. Its gradient with respect to the logits is $\\mathrm{softmax}(\\mathbf z) - \\mathbf y$, with $\\mathbf y$ the one-hot target.',
    'Compute the gradient without overflow.', parts=[
        part('What is $\\partial L/\\partial z_0$? Give 4 decimal places.',
             num(R(float(sm[0]) - 1, 4), 0.0005, 'Gradient', [('noy', R(float(sm[0]), 4)), ('sign', R(1 - float(sm[0]), 4))]),
             fb('Shift by 1000: the softmax of $(0, -2, -3)$ gives class 0 the chance $1/(1 + e^{-2} + e^{-3}) = 0.8438$, so the entry is $0.8438 - 1 = -0.1562$.',
                'Subtract the largest logit, take the softmax, then subtract the one-hot target.',
                {'noy': '0.8438 is the softmax entry. Subtract the target\'s 1 for class 0.',
                 'sign': 'The gradient is the chance minus the target, $0.8438 - 1$, so it is negative.'})),
        part('What is $\\partial L/\\partial z_1$? Give 4 decimal places.',
             num(R(float(sm[1]), 4), 0.0005, 'Gradient', [('minus', R(float(sm[1]) - 1, 4))]),
             fb('Class 1 gets $e^{-2}/(1 + e^{-2} + e^{-3}) = 0.1142$, and its target entry is 0.',
                'For a class that is not the target, the gradient is its softmax chance.',
                {'minus': 'Only the target class has a 1 in $\\mathbf y$; class 1\'s entry is 0.'})),
        part('What do the three entries of the gradient add up to?',
             num(0, 0.0005, 'Sum', [('one', 1)]),
             fb('The chances add to 1 and so does the one-hot target, so the entries add to $1 - 1 = 0$.',
                'Add the softmax chances, then the target entries.',
                {'one': '1 is the sum of the chances alone. Subtract the target, which also adds to 1.'}))],
    explain='Shifting by the largest logit, 1000, leaves the softmax unchanged and keeps every exponential at most 1. Without the shift, $e^{1000}$ overflows and the gradient comes out as nan.'))

items.append(item(
    'e-costs-t', 4, ['mi-case'], ['after-costs'], 230, 'Before and after costs',
    'A network\'s daily P&L minus the trees\', on the same book over 256 days, has mean 0.040% and standard deviation 0.50%. Running the network costs 0.010% a day more in trading, which the P&L leaves out.',
    'Judge the network on the desk\'s real P&L.', parts=[
        part('What is the paired $t$ before costs? Give 2 decimal places.',
             num(R(0.04 / (0.5 / 16), 2), 0.005, 't', [('nosqrt', 0.08), ('n', R(0.04 / (0.5 / 256), 2))]),
             fb('The standard error is $0.50/\\sqrt{256} = 0.03125$, so $t = 0.040/0.03125 = 1.28$.',
                'Divide the mean daily difference by its standard error, the sd over $\\sqrt n$.',
                {'nosqrt': 'Divide the sd by $\\sqrt{256} = 16$ first.',
                 'n': 'The standard error divides by $\\sqrt n$, not by $n$.'})),
        part('What is $t$ after costs? Give 2 decimal places.',
             num(R(0.03 / (0.5 / 16), 2), 0.005, 't', [('before', R(0.04 / (0.5 / 16), 2)), ('twice', R(0.02 / (0.5 / 16), 2))]),
             fb('After costs the mean is $0.040 - 0.010 = 0.030$, so $t = 0.030/0.03125 = 0.96$.',
                'Take the daily cost off the mean difference; the spread across days stays the same.',
                {'before': 'That is $t$ before costs. Take 0.010 off the mean first.',
                 'twice': 'The cost comes off once, from the network\'s side only.'})),
        part('The desk switches only if the network is better with $t \\ge 2$. If the after-cost mean 0.030% and the standard deviation 0.50% stayed as they are, what is the smallest whole number of days that would give $t \\ge 2$?',
             num(1112, 0, 'Days', [('down', 1111), ('linear', 533), ('root', 33)]),
             fb('$t = 0.030/(0.50/\\sqrt n) \\ge 2$ needs $\\sqrt n \\ge 2 \\times 0.50/0.030 = 33.33$, so $n \\ge 1111.1$ and the smallest whole number is 1,112.',
                'Solve $0.030/(0.50/\\sqrt n) = 2$ for $n$, then round up.',
                {'down': 'At 1,111 days $t = 1.9999$, just under 2. Round up to 1,112.',
                 'linear': '533 scales the 256 days by $2/0.96$. The statistic grows with $\\sqrt n$, so the days scale with the square of that ratio.',
                 'root': '33 is $\\sqrt n$. Square it to get the number of days.'}))],
    explain='Costs take a quarter of the edge, and $t$ falls from 1.28 to 0.96. A comparison that leaves out costs tests the wrong quantity, since the desk earns P&L after costs. At the lower edge it would take 1,112 days to reach $t = 2$.'))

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
                 [('two', R(p1 + 1.96 * se1, 4)), ('margin', R(p1 + 1.645 * se1 + 0.10, 4)), ('nodivide', R(p1 + 1.645 * sqrt(p1 * (1 - p1)), 4))]),
             fb('$\\hat p = 81/250 = 0.324$ and $\\mathrm{SE} = \\sqrt{0.324 \\times 0.676/250} = 0.0296$, so the bound is $0.324 + 1.645 \\times 0.0296 = 0.3727$.',
                'Find $\\hat p$ and its standard error, then add 1.645 standard errors.',
                {'two': 'That uses 1.96, the two-sided multiplier. A one-sided 95% bound uses 1.645.',
                 'margin': 'That adds the 10-point margin as well. The question asks for the bound alone.',
                 'nodivide': 'Divide by $n = 250$ inside the square root: that is the standard error of a share, not of one task.'})),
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
     'how': 'Submit runs 14 hidden tests. Four check value iteration: after 1, 2 and 3 sweeps, and converged on the coin corridor. Three follow greedy routes: a two-state world, then the coin corridor at $\\gamma = 0.95$, where two moves tie, and at $\\gamma = 0.8$. Four check `shaped`: one move, a move into the goal, that the world passed in is unchanged, and that every value changes by exactly $-\\Phi(s)$. Two follow routes on the shaped coin corridor and on the shaped corridor with no coin. The last follows one move on the two-state world at $\\gamma = 0.2$, where only the discount decides which move wins. `PHI` is minus the moves to the goal at cell 5; `PHI2` gives the goal a potential of 2, which a `done` move must ignore.',
     'mutants': C.REWARD_MUTANTS},
    fb('The coin pays for looping, and value iteration finds the loop because it is the optimum. Shaping alone keeps the loop; removing the coin and shaping with $\\Phi$ reaches the goal.',
       'Read the first failing test.',
       {'test-1': 'Run exactly `sweeps` sweeps from V = 0. A `done` move still earns its reward, but adds no value after it: the state it enters has none.',
        'test-3': 'Each sweep must read only the previous sweep\'s values: build the new V in a fresh dict, then replace the old one.',
        'test-5': 'Score each move by its reward plus $\\gamma$ times the next state\'s value, with nothing after `done`. Return the route, including the state the last move enters, and whether a `done` move ended it.',
        'test-6': 'Take at most `max_steps` moves, and on a tie take the first action listed: replace the best only when a later action is strictly better.',
        'test-8': 'The bonus is $\\gamma\\Phi(s_2) - \\Phi(s)$: the discounted new potential minus the old one.',
        'test-9': 'After a `done` move take $\\Phi(s_2) = 0$, whatever `phi` says about the goal.',
        'test-10': 'Build a new dict for the shaped world; do not write into the one you were given.',
        'test-14': 'Score each move by its reward plus $\\gamma$ times the next value, with the discount applied: a move that wins only when the next value is not discounted must lose.'}),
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
     'how': 'Submit runs 11 hidden tests. Two check the loss: a hand case of two rows, and the model at $S = 0.9$ on 2,000 rows from `toy_batch` with seed 7. Four check `dimensionality`: two unit axes, an antipodal pair of length 2 beside a unit axis, a zero column and a regular pentagon. Five check `figure_table`: a planted model whose columns have lengths 1, 0.6 and exactly 0.5, the five supplied models, and the planted model again at threshold 0.7. The last two use a second planted model with columns off the axes, first for how many it stores and then for the whole row.',
     'mutants': C.TOY_MUTANTS},
    fb('Two features at one dimension each, then four at half a dimension, then five at two fifths: the figure\'s phase changes, read from the columns of $\\mathbf W$.',
       'Read the first failing test.',
       {'test-1': 'Pass $\\mathbf x\\mathbf W^\\top\\mathbf W + \\mathbf b$ through the ReLU, weight each feature\'s squared error by its importance, add over features and average over rows.',
        'test-2': 'Add the bias $\\mathbf b$ before the ReLU, not after it: the ReLU clips $\\mathbf x\\mathbf W^\\top\\mathbf W + \\mathbf b$.',
        'test-4': 'Normalise column $i$ before the dot products: $\\hat{\\mathbf W}_i = \\mathbf W_i/\\|\\mathbf W_i\\|$, while the numerator keeps $\\|\\mathbf W_i\\|^2$.',
        'test-5': 'A zero column has no direction: give it $D_i = 0$ rather than dividing by its zero length.',
        'test-7': 'A row is `(S, stored, D)`. A column is stored when its length, not its squared length, is strictly above the threshold. $D$ comes from `dimensionality` of the whole matrix, averaged over the stored features only, rounded to 2 places.',
        'test-9': 'Use the `threshold` passed in, not a fixed 0.5.',
        'test-10': 'Measure a column by its length, the root of the sum of its squared entries: not by its largest entry, and not by the sum of its entries.',
        'test-11': 'Take the mean of the stored features\' $D$, not their median.'}),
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
