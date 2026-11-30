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
    'e-induction-offset', 2, ['ip-circuits'], ['induction-offset'], 60, 'Five places back',
    'Sequences are BOS, then $k$ random tokens, then the same $k$ tokens again. In the second half, a head attends from each position $i$ to position $i - 5$, and the token there is the one the model predicts next.',
    'For what $k$ is this head an induction head?',
    num(6, 0, 'k', [('same', 5)]),
    fb('An induction head attends to the token after the earlier copy, at $i - k + 1$. So $k - 1 = 5$ and $k = 6$.',
       'The earlier copy of the token at position $i$ sits at $i - k$. Where does an induction head look?',
       {'same': 'With $k = 5$, position $i - 5$ holds the earlier copy of the current token itself: a same-token head. An induction head looks one place further on.'}),
    'With $k = 6$ the head reads the token that followed the earlier copy, so copying it predicts the repeat. A head at $i - k$ would only find the current token again.'))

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
    'On a prompt pair the logit difference is 4.0 clean and $-2.0$ corrupted. Pasting one head\'s clean output into the corrupted run recovers a share of 0.25.',
    'What logit difference did the patched run give? Give 2 decimal places.',
    num(R(-2.0 + 0.25 * 6.0, 2), 0.005, 'Logit difference',
        [('clean', R(0.25 * 4.0, 2)), ('fromclean', R(4.0 - 0.25 * 6.0, 2)), ('nocorr', R(-2.0 + 0.25 * 4.0, 2)), ('abs', 0.5)]),
    fb('The share is $(\\text{patched} - (-2.0))/(4.0 - (-2.0))$, so the patched run gives $-2.0 + 0.25 \\times 6 = -0.50$.',
       'A share measures the patched run from the corrupted run, as a part of the whole gap of 6.',
       {'clean': '1.00 is 0.25 of the clean difference alone. The share runs from the corrupted run, over the whole gap.',
        'fromclean': '2.50 is measured back from the clean run. The share counts from the corrupted run.',
        'nocorr': 'Start at $-2.0$, but move 0.25 of the whole gap, 6, not of 4.0.',
        'abs': 'Keep the sign: a quarter of the way up from $-2.0$ is still below 0.'}),
    'A quarter of the way from $-2.0$ to 4.0 is $-0.50$, which still favours the corrupted answer. A share says how far the patch moved the run, not which answer wins.'))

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
    'A gridworld adds the bonus $F(s, s\') = \\gamma\\Phi(s\') - \\Phi(s)$ on every move, with $\\gamma = 0.95$. One move from a cell with $\\Phi(s) = -4$ earns $F = 1.2$.',
    'What is $\\Phi(s\')$, the potential of the cell it reached? Give 3 decimal places.',
    num(R((1.2 - 4) / 0.95, 3), 0.0005, 'Potential',
        [('sign', R((1.2 + 4) / 0.95, 3)), ('nogamma', -2.8), ('times', R((1.2 - 4) * 0.95, 3)), ('abs', R((4 - 1.2) / 0.95, 3))]),
    fb('$0.95\\,\\Phi(s\') = F + \\Phi(s) = 1.2 - 4 = -2.8$, so $\\Phi(s\') = -2.8/0.95 = -2.947$.',
       'Add $\\Phi(s)$ to $F$, then divide by $\\gamma$.',
       {'sign': '$\\Phi(s) = -4$ is negative: $1.2 + (-4) = -2.8$.',
        'nogamma': '$-2.8$ is $\\gamma\\Phi(s\')$. Divide by 0.95.',
        'times': 'Divide by the discount; do not multiply by it.',
        'abs': 'Keep the sign: $F + \\Phi(s) = -2.8$ is negative, so $\\Phi(s\')$ is too.'}),
    'The move reached a cell of higher potential, $-2.947$ against $-4$. A bonus of this form shifts every action value in a state by the same $-\\Phi(s)$, so the best policy stays the same.'))

items.append(item(
    'e-classes-from-loss', 2, ['mi-theory'], ['initial-loss'], 60, 'Counting classes from one number',
    'A classifier starts with small random weights, so its first predictions are nearly uniform. Its first training step prints a mean cross-entropy of 6.2383 nats.',
    'About how many classes does it predict over?',
    num(R(exp(6.2383)), 0.5, 'Classes', [('bits', 75.5)]),
    fb('A uniform guess over $V$ classes costs $\\ln V$, so $V = e^{6.2383} = 512$.',
       'Invert the rule for the first loss: loss $= \\ln V$.',
       {'bits': 'That reads the loss in bits, $2^{6.2383}$. Cross-entropy in nats uses the natural log, so take $e^{6.2383}$.'}),
    'The model has 512 classes. A first loss far above $\\ln V$ points to output weights that start too large, and one far below to leaked labels.'))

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
    'e-exponent-from-percent', 3, ['ap-read'], ['log-log-slope'], 100, 'A fifth off per decade',
    'A paper says each tenfold rise in parameters cuts its loss by 20%, and fits $L \\propto N^{-\\alpha}$.',
    'What exponent $\\alpha$ does that imply? Give 4 decimal places.',
    num(R(-math.log10(0.8), 4), 0.0005, 'Exponent', [('pct', 0.2), ('ln', R(-log(0.8), 4)), ('gain', R(math.log10(1.2), 4))]),
    fb('Ten times the parameters multiplies the loss by $10^{-\\alpha} = 0.8$, so $\\alpha = -\\log_{10} 0.8 = 0.0969$.',
       'On log axes the slope is $\\Delta\\log_{10} L/\\Delta\\log_{10} N$, and a tenfold rise is one step of 1 in $\\log_{10} N$.',
       {'pct': '0.2 is the cut itself. The exponent is minus the base-10 log of what remains, 0.8.',
        'ln': 'That is $-\\ln 0.8$. A tenfold rise is a step of $\\ln 10$ in $\\ln N$: divide by it.',
        'gain': 'A 20% cut leaves 0.8 of the loss, not $1/1.2$ of it.'}),
    'An exponent of 0.0969 sounds small, yet it takes a fifth off the loss for each decade of parameters. If the loss has a floor, the slope of $\\log L$ understates the exponent of $L - E$.'))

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
    num(R(0.5 * 2 / 2.802, 3), 0.0005, 'sd', [('nosqrt', R(0.5 / 2.802, 3)), ('times', R(0.5 * 2.802 / 2, 3)), ('n', R(0.5 * 4 / 2.802, 3))]),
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
    'e-passk-reaches-one', 3, ['as-evals'], ['pass-at-k'], 100, 'When pass@k runs out',
    'A task was sampled 10 times and 2 samples succeeded. The unbiased estimate is pass@$k = 1 - \\binom{n - c}{k}/\\binom{n}{k}$.',
    'What is the smallest $k$ for which it equals exactly 1?',
    num(9, 0, 'k', [('fail', 8), ('inverse', 5), ('all', 10)]),
    fb('$\\binom{8}{k} = 0$ once $k > 8$: any 9 of the 10 samples must include a success. So $k = 9$.',
       'pass@$k$ is 1 when every draw of $k$ samples must hold a success. How many samples failed?',
       {'fail': 'At $k = 8$ the 8 failures can fill the whole draw, so pass@8 is $1 - 1/45$, below 1.',
        'inverse': '$1/0.2 = 5$ tries succeed once on average, but 5 of the samples can all be failures.',
        'all': '10 works, but 9 already does: only 8 samples failed.'}),
    'The estimate reaches 1 at $k = 9$ because it counts draws from these 10 samples, so it hits 1 once the failures run out. That says no more than the 2 successes the samples hold.'))

pdep = 1 - 0.95 ** (1 / 10000)
items.append(item(
    'e-rate-for-deployment', 3, ['as-evals'], ['deployment-risk'], 110, 'A target for after release',
    'After release a model will face 10,000 independent attack attempts. Its developer wants at most a 5% chance that any of them succeeds.',
    'What per-attempt success rate is the most that allows? Give the answer in units of $10^{-6}$, to 2 decimal places.',
    num(R(pdep * 1e6, 2), 0.005, 'Rate', [('approx', 5.0)]),
    fb('No success in 10,000 tries has chance $(1 - p)^{10000}$, which must be at least 0.95. So $p \\le 1 - 0.95^{1/10000} = 5.13 \\times 10^{-6}$.',
       'Find the rate $p$ at which 10,000 failures in a row have chance 0.95.',
       {'approx': '$0.05/10000$ treats the chances as adding up. The exact limit is $1 - 0.95^{1/10000}$, a little higher.'}),
    'The limit is $5.13 \\times 10^{-6}$. By the rule of three, showing a rate that low by red-teaming alone would take about $3/p$, near 585,000 clean attempts. A deployment target can need far more testing than a release check.'))

items.append(item(
    'e-debate-budget', 3, ['as-oversight'], ['debate-rounds'], 100, 'Twelve checks',
    'In a halving debate the judge checks one addition each round, that the two half sums add up to the claim, and reads one number at the end. The judge can afford 12 checks in all.',
    'What is the longest list of numbers a debate within that budget can settle?',
    num(2 ** 11, 0, 'Numbers', [('twelve', 2 ** 12), ('ten', 2 ** 10)]),
    fb('12 checks are 11 rounds and the final read. Eleven halvings take $2^{11} = 2048$ numbers down to one.',
       'Each round halves the list; count the rounds the budget leaves after the final read.',
       {'twelve': '4096 needs 12 rounds plus the read, 13 checks.',
        'ten': '1024 needs only 10 rounds; the budget allows 11.'}),
    'Doubling the list costs the judge one more check, so 12 checks settle 2,048 numbers. It works because a false total must hide its error in one half or the other.'))

items.append(item(
    'e-student-from-pgr', 3, ['as-oversight'], ['weak-to-strong'], 110, 'Where the student lands',
    'In an invented weak-to-strong study the weak teacher is right on 62% of test items, and the strong model trained on true labels on 82%. The strong student trained on the teacher\'s labels recovers 40% of the performance gap.',
    'What accuracy does the student reach? Give 2 decimal places.',
    num(R(0.62 + 0.4 * 0.2, 2), 0.005, 'Accuracy', [('ofceiling', R(0.4 * 0.82, 2)), ('fromtop', R(0.82 - 0.4 * 0.2, 2)), ('ofweak', R(0.62 * 1.4, 2))]),
    fb('PGR $= (s - 0.62)/(0.82 - 0.62) = 0.4$, so $s = 0.62 + 0.4 \\times 0.20 = 0.70$.',
       'The student sits 0.4 of the way from the teacher\'s 0.62 to the ceiling\'s 0.82.',
       {'ofceiling': '0.33 is 0.4 of the ceiling. PGR is a share of the gap above the teacher.',
        'fromtop': 'That measures 0.4 of the gap down from the ceiling. PGR counts up from the teacher.',
        'ofweak': 'PGR is a share of the gap, not a 40% rise on the teacher\'s accuracy.'}),
    'The student, at 0.70, beats its teacher by 8 points yet leaves 12 of the 20-point gap. If the teacher\'s errors follow a pattern, as a person\'s do, the student can learn those errors too.'))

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
    'A researcher pools 15,000 test rows, 100 stocks on each of 150 days, and finds $t = 12.3$ for network minus trees, as if every row were independent. Suppose instead that each day\'s 100 rows move together completely, sharing one market shock.',
    'Treating the days as the independent units, what is the honest $t$? Give 2 decimal places.',
    num(R(12.3 / 10, 2), 0.005, 't', [('n', R(12.3 / 100, 3)), ('keep', 12.3)]),
    fb('With each day\'s rows identical, the data hold 150 independent values, not 15,000. The standard error grows by $\\sqrt{100} = 10$, so $t = 12.3/10 = 1.23$.',
       'The standard error shrinks with the square root of the number of independent units.',
       {'n': 'Divide by $\\sqrt{100}$, not by 100: the standard error grows with the square root.',
        'keep': '12.3 counts the 100 rows of one day as 100 separate pieces of evidence.'}),
    'Real days fall between the two cases, which is why the case tests over days. Here the pooled 12.3 shrinks to 1.23, short of 2.'))

# ------------------------------------------------------------------ difficulty 4
items.append(item(
    'e-sae-two-codes', 4, ['ip-features'], ['sae-trade-off'], 220, 'Two codes for one activation',
    'A sparse autoencoder has decoder columns $\\mathbf d_1 = (1, 0)$ and $\\mathbf d_2 = (0.6, 0.8)$ and no decoder bias. For an activation $\\mathbf h = (1.1, 0.4)$ its loss is $\\|\\mathbf h - \\hat{\\mathbf h}\\|^2 + \\lambda\\sum_i f_i$, with $\\hat{\\mathbf h} = f_1\\mathbf d_1 + f_2\\mathbf d_2$. Compare two codes, A $= (0.8, 0.5)$ and B $= (1.1, 0)$.',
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
    explain='A small penalty buys an exact fit with two latents; past $\\lambda = 0.8$ the sparser code wins and accepts an error of 0.16. A smaller penalty can reconstruct better while matching the true features worse.'))

items.append(item(
    'e-mean-ablation-stream', 4, ['ip-causal'], ['ablation-baseline'], 220, 'What zeroing takes away',
    'Over the data, a head writes $(2, 0)$, $(0, 2)$, $(2, 2)$ and $(0, 0)$ at four positions. At the third position the residual stream is $(3, 1)$, which includes that head\'s write $(2, 2)$. A later part reads the stream along $\\mathbf w = (1, 1)$.',
    'Compare the two kinds of ablation at the third position.', parts=[
        part('What is the reading $\\mathbf w \\cdot \\mathbf x$ with the head zero-ablated?',
             num(0, 0, 'Reading', [('full', 4), ('mean', 2)]),
             fb('Zeroing removes $(2, 2)$, leaving $(1, -1)$, read as $1 - 1 = 0$.',
                'Take the head\'s write out of the stream, then read it along $\\mathbf w$.',
                {'full': '4 is the reading with the head in place. Remove its write $(2, 2)$ first.',
                 'mean': '2 is the mean-ablated reading. Zero ablation puts nothing in the head\'s place.'})),
        part('What is the reading with the head mean-ablated?',
             num(2, 0, 'Reading', [('zero', 0), ('full', 4)]),
             fb('The head\'s mean output is $(1, 1)$. Swapped in for $(2, 2)$ it gives $(2, 0)$, read as 2.',
                'Replace the head\'s write by its mean over the four positions.',
                {'zero': '0 is the zero-ablated reading. Mean ablation puts the head\'s average write back.',
                 'full': '4 is the reading with the head in place. Swap in its mean, $(1, 1)$.'})),
        part('Why do many studies prefer mean ablation?',
             choice([
                 ('usual', 'It removes what the head moves here but keeps its average write, which later parts are used to.', True),
                 ('bigger', 'It always gives the larger effect, so it is the safer bound on what the head does.',
                  'Here zeroing moved the reading by 4 and the mean by only 2.'),
                 ('cheap', 'It needs no forward pass, so it is far cheaper to run than zero ablation.',
                  'Both need a forward pass with the head\'s output replaced.'),
                 ('exact', 'It equals the head\'s true effect on the output, with no assumptions made.',
                  'The mean is itself a choice of baseline, and other choices give other numbers.')]),
             fb('Zero ablation also deletes the head\'s average write, so later parts read a stream they never saw in use. Mean ablation keeps that average and removes only what varies.',
                'Ask what each kind of ablation puts in the head\'s place.'))],
    explain='Zeroing moved the reading by 4 and mean ablation by 2, so half the drop came from deleting the head\'s average write. Only the other half is what the head moves at this position.'))

gstar = sqrt(1 - 1 / 5)
items.append(item(
    'e-loop-discount', 4, ['as-spec'], ['discount-and-gaming'], 220, 'The discount that tips it',
    'A coin reappears whenever it is taken, and stepping onto it from a neighbouring cell earns 1. From the coin cell, looping off and back is worth $\\gamma/(1 - \\gamma^2)$. A goal pays $G$ on entry and ends the episode.',
    'Find where looping takes over.', parts=[
        part('With $G = 5$ and the goal 2 moves from the coin cell, heading for it is worth $5\\gamma$. Above what discount $\\gamma$ does looping win? Give 4 decimal places.',
             num(R(gstar, 4), 0.0005, 'Discount', [('square', 0.8), ('other', R(sqrt(0.2), 4))]),
             fb('$5\\gamma = \\gamma/(1 - \\gamma^2)$ gives $1 - \\gamma^2 = 0.2$, so $\\gamma = \\sqrt{0.8} = 0.8944$.',
                'Set the two values equal, cancel $\\gamma$, and solve for $\\gamma^2$.',
                {'square': '0.8 is $\\gamma^2$. Take its square root.',
                 'other': 'That is $\\sqrt{0.2}$. Solve $1 - \\gamma^2 = 0.2$ for $\\gamma$.'})),
        part('At $\\gamma = 0.85$, with $G = 5$, a goal $k$ moves from the coin cell is worth $5 \\times 0.85^{k - 1}$. What is the largest $k$ for which heading off still beats looping?',
             num(4, 0, 'Moves', [('five', 5), ('three', 3)]),
             fb('Looping is worth $0.85/(1 - 0.7225) = 3.063$. The goal is worth $5 \\times 0.85^3 = 3.071$ at 4 moves but $5 \\times 0.85^4 = 2.610$ at 5, so $k = 4$.',
                'Find the loop\'s value at 0.85, then the goal\'s value at $k = 2, 3, 4, \\dots$ until it falls below.',
                {'five': 'At 5 moves the goal is worth $5 \\times 0.85^4 = 2.610$, below the loop\'s 3.063.',
                 'three': 'At 4 moves the goal is still worth 3.071, just above the loop\'s 3.063.'})),
        part('A colleague proposes a discount of 0.85, so that the agent heads for the goal. What is wrong with that fix?',
             choice([
                 ('hides', 'The reward still pays for looping, so a goal 5 moves from the coin brings the loop back.', True),
                 ('fine', 'Nothing: at 0.85, heading for this goal is worth more than looping for ever.',
                  'It is, for this goal. But the coin still pays, and at 0.85 a goal 5 moves away loses to the loop.'),
                 ('more', 'A lower discount makes the agent loop more, not less, so 0.85 makes it worse.',
                  'Here it helps: below 0.8944 the goal 2 moves away wins.'),
                 ('cannot', 'The discount cannot change which policy is optimal, so 0.85 changes nothing.',
                  'It can: at 0.85 this goal wins, and at 0.95 the loop does.')]),
             fb('The coin still pays: at 0.85 the loop, worth 3.063, beats a goal 5 moves away, worth 2.610.',
                'Ask whether the reward itself still pays for the loop.'))],
    explain='Looping wins above $\\gamma = 0.8944$ because the coin pays for ever while the goal pays once. Tuning the discount only hides the gap; the fix is to stop paying for the coin.'))

items.append(item(
    'e-l2-inside-adam', 4, ['mi-theory'], ['adamw'], 220, 'A penalty inside the ratio',
    'A weight $w = 2$ is trained with Adam at learning rate 0.001 and an L2 penalty $\\lambda = 0.01$ added to its gradient, so the penalty adds $\\lambda w = 0.02$. Take $\\epsilon$ as negligible.',
    'Compare the penalty inside Adam with AdamW\'s decay.', parts=[
        part('If the data gradient is 0, how far does Adam\'s first step move $w$? Give the answer in units of $10^{-3}$.',
             num(1, 0.005, 'Step', [('prop', 0.02), ('uncorr', R(sqrt(10), 4))]),
             fb('After bias correction $\\hat m_1 = g$ and $\\hat v_1 = g^2$, so the first step is $0.001 \\times g/|g| = 10^{-3}$, whatever the size of $g = 0.02$.',
                'Adam\'s first step divides the corrected first moment by the root of the corrected second.',
                {'prop': 'That is $0.001 \\times 0.02$, a step proportional to the gradient. Adam divides by $\\sqrt{\\hat v}$, which cancels the size.',
                 'uncorr': 'That leaves out the bias correction: $0.1g/\\sqrt{0.001 g^2} = \\sqrt{10}$. Corrected, the ratio is 1.'})),
        part('With AdamW, which decays the weight by $\\eta\\lambda w$ outside the ratio, how far does the decay move $w$ on that step? Give the answer in units of $10^{-3}$.',
             num(R(0.001 * 0.01 * 2 * 1000, 4), 0.0005, 'Decay', [('adam', 1)]),
             fb('$\\eta\\lambda w = 0.001 \\times 0.01 \\times 2 = 2 \\times 10^{-5}$, which is $0.02 \\times 10^{-3}$.',
                'Multiply the learning rate, $\\lambda$ and $w$.',
                {'adam': 'That is the penalty inside Adam. AdamW\'s decay is $\\eta\\lambda w$ itself.'})),
        part('Now the data gradient is 100 as well. What share of the gradient that Adam normalises comes from the penalty? Give 4 decimal places.',
             num(R(0.02 / 100.02, 4), 0.00005, 'Share', [('lam', 0.01)]),
             fb('The gradient is $100 + 0.02 = 100.02$, of which the penalty is $0.02/100.02 = 0.0002$.',
                'Add the penalty to the data gradient and take its part.',
                {'lam': '0.01 is $\\lambda$. The penalty\'s part of the gradient is $\\lambda w = 0.02$ out of 100.02.'}))],
    explain='Inside Adam a lone penalty gets a full-size step, 50 times AdamW\'s decay, while beside a large data gradient it is drowned. AdamW decays every weight by the same share, $\\eta\\lambda$, whatever its gradient.'))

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
        part('The desk switches only if the network is better with $t \\ge 2$. What do you recommend?',
             choice([
                 ('keep', 'Keep the trees: even before costs the gap is within the noise of these days.', True),
                 ('switch', 'Switch to the network, since its mean daily P&L is the higher of the two.',
                  'A mean of 0.040% a day with $t = 1.28$ is within noise, and costs cut it to 0.96.'),
                 ('tune', 'Tune the network further on these 256 days, then switch once it clears 2.',
                  'Tuning on the test days uses them twice; a fresh period is needed.'),
                 ('blend', 'Trade a blend of the two models, since neither one is clearly better.',
                  'A blend is a new model with no test of its own; without evidence, keep the incumbent.')]),
             fb('Neither $t = 1.28$ before costs nor $t = 0.96$ after them reaches 2, so the incumbent stays.',
                'Compare both values of $t$ with the rule.'))],
    explain='Costs take a quarter of the edge, and $t$ falls from 1.28 to 0.96. A comparison that leaves out costs tests the wrong quantity, since the desk earns P&L after costs.'))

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
