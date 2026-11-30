"""Writes app/content/exams/mock-ml-research.json and mock-ml-research-2.json (method A: closed forms in floats).

Run from the repo root after gen_items.py: python3 docs/briefs/mock-ml-scripts/gen_mocks.py
The two versions share no template (setup plus method): see the table in docs/reports/mock-ml-research.md.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_lib import fmt as F, num_part, ch_part, numeric, by_key, tol, code_widget, write  # noqa: E402
import code_items as C  # noqa: E402

QUICK_TAGS = ['mi-theory']
SKILLS = {'mi-theory': 'Theory questions', 'mi-code': 'Coding', 'mi-case': 'Research discussion'}
MODELS = ("Reported, as of Nov 2026: machine learning interview rounds as Chang's Machine Learning Interviews (O'Reilly, 2023) "
          "sets them out: algorithms, model training and evaluation, and coding.")
DESC = ("The format follows one published guide, Susan Shu Chang's Machine Learning Interviews (O'Reilly, 2023), as reported by Nov 2026. "
        "It describes technical rounds on machine learning algorithms, on model training and evaluation, and on coding. "
        "The research discussion paper is this app's own addition, not a reported round. "
        "Real rounds are spoken, so say each answer aloud before you type it. "
        "Six quickfire questions and one coding task are drawn afresh each time you sit. "
        "No calculator and no search engine. "
        "The 70% pass mark on each paper is the exit line of the Frontier AI topic, not a published cut-off.")
SCORING = {'right': 1, 'wrong': 0, 'blank': 0}


def num_item(iid, diff, tags, pace, title, question, answer, d, wrongs, correct, generic, explain, prose=None, placeholder='a number', wtol=None, label='Your answer', atol=None):
    t = {'abs': atol} if atol is not None else tol(d)
    wr = [(i, v, wtol or t, line) for i, v, line in wrongs]
    it = {'id': iid, 'difficulty': diff, 'skills': ['mi-theory'], 'tags': tags, 'pace': pace, 'title': title}
    if prose:
        it['prose'] = prose
    it.update({'question': question, 'widget': numeric(answer, t, wr, label, placeholder),
               'feedback': {'correct': correct, 'generic': generic, 'byKey': by_key(wr)}, 'explain': {'text': explain}})
    return it


def parts_item(iid, diff, tags, pace, title, prose, parts):
    return {'id': iid, 'difficulty': diff, 'skills': ['mi-theory'], 'tags': tags, 'pace': pace, 'title': title, 'prose': prose, 'parts': parts}


def code_item(iid, tags, title, prose, widget, generic, by, explain):
    return {'id': iid, 'difficulty': 4, 'skills': ['mi-code'], 'tags': tags, 'pace': 900, 'title': title, 'prose': prose,
            'question': f'Complete `{title}`.', 'widget': widget,
            'feedback': {'correct': 'Every hidden test passed.', 'generic': generic, 'byKey': by}, 'explain': {'text': explain}}


def talk_item(iid, tags, title, prompt, model, rubric):
    assert sum(p for p, _ in rubric) == 10
    return {'id': iid, 'difficulty': 5, 'skills': ['mi-case'], 'tags': tags, 'pace': 1200, 'title': title, 'kind': 'longform',
            'prompt': prompt, 'model': model, 'rubric': [{'points': p, 'text': t} for p, t in rubric]}


def mock(mid, name, quick, worked, code, talk, version_of=None):
    doc = {'id': mid}
    if version_of:
        doc['versionOf'] = version_of
    doc.update({'name': name, 'style': 'research', 'models': MODELS, 'description': DESC,
                'requires': ['ml-int/L3', 'interp/L2', 'gpt/L5', 'post-train/L4', 'rl/L4'], 'skills': SKILLS,
                'parts': [
                    {'kind': 'paper', 'id': 'quick', 'name': 'Quickfire', 'minutes': 25, 'scoring': SCORING, 'pass': 0.7, 'items': quick,
                     'draw': [{'from': 'bank/ml', 'tags': QUICK_TAGS, 'n': 6}]},
                    {'kind': 'paper', 'id': 'worked', 'name': 'Worked problems', 'minutes': 40, 'scoring': SCORING, 'pass': 0.7, 'items': worked},
                    {'kind': 'paper', 'id': 'code', 'name': 'Coding', 'minutes': 35, 'scoring': SCORING, 'pass': 0.7, 'items': [code],
                     'draw': [{'from': 'bank/ml', 'tags': ['mi-code'], 'n': 1}]},
                    {'kind': 'paper', 'id': 'talk', 'name': 'Research discussion', 'minutes': 20, 'scoring': SCORING, 'pass': 0.7, 'items': [talk]},
                    {'kind': 'check', 'id': 'aloud', 'name': 'I said each answer aloud before I typed it',
                     'detail': 'Tick this only if you spoke every answer, as a real round asks.'},
                    {'kind': 'check', 'id': 'no-lookup', 'name': 'I used no search engine, no notes and no calculator',
                     'detail': 'Tick this only if you sat all four papers without them.'}]})
    return doc


# ======================================================================= version 1
em = 0.9 ** 10
q1 = [num_item(
    'v1-exact-match', 3, ['scaling-law'], 150, 'Per token against exact match',
    'A model gets each token of a 10-token answer right with chance 0.9, independently. An answer scores only if every token is right. What is its exact-match score? Give four decimals.',
    round(em, 4), 4,
    [('per-token', 0.9, 'You gave the per-token accuracy. Exact match needs all 10 tokens right.'),
     ('subtracted', 0.0, 'You subtracted ten misses of 0.1 from 1. The chances multiply: $0.9^{10}$.')],
    'Ten independent tokens, each right with chance 0.9: $0.9^{10}$.',
    'Multiply the chance for each token.',
    f'$0.9^{{10}} = {F(em, 4)}$. At 0.8 per token it would be $0.8^{{10}} = {F(0.8 ** 10, 4)}$. A smooth rise per token shows as a sudden jump in exact match, which can look like a new ability.',
    placeholder='four decimals'),
    num_item(
    'v1-probe-base-rate', 4, ['ip-features'], 180, 'A probe against the base rate',
    'A linear probe reads sentiment from layer 8 and scores 0.83 on 600 held-out sentences. Three quarters of the sentences are positive. How many standard errors is the probe above always guessing positive? Use the base rate for the standard error and give two decimals.',
    round(0.08 / math.sqrt(0.75 * 0.25 / 600), 3), None,
    [('probe-se', round(0.08 / math.sqrt(0.83 * 0.17 / 600), 2), 'You used 0.83 in the standard error. Under the guess-positive baseline the rate is 0.75.'),
     ('no-root', 256, 'You divided by the variance, not its square root.')],
    'The gap is 0.08 and the standard error $\\sqrt{0.75 \\times 0.25/600}$.',
    'Compare 0.83 with the 0.75 a constant guess gets.',
    f'The standard error under the baseline is $\\sqrt{{0.75 \\times 0.25/600}} = {F(math.sqrt(0.75 * 0.25 / 600), 4)}$. The gap of 0.08 is {F(0.08 / math.sqrt(0.75 * 0.25 / 600), 2)} of them. So the probe beats the base rate, though a control task would still be needed.',
    placeholder='two decimals', atol=0.01, wtol={'abs': 0.01})]

pe = 2 * 1024 * 4096
moe = parts_item(
    'v1-mixture-of-experts', 4, ['network-params', 'parameter-counts'], 420, 'Experts in the MLP',
    'A transformer layer of width 1,024 replaces its MLP with 8 experts. Each expert is an MLP from 1,024 to 4,096 and back, with no biases. A router sends each token to its top 2 experts.',
    [num_part('How many parameters does one expert hold?', pe, None,
              [('one-matrix', pe // 2, 'You counted one matrix. An expert has an up and a down projection.'),
               ('all-experts', 8 * pe, 'You counted all 8 experts. The question asks for one.')],
              'Two matrices of $1024 \\times 4096$.', 'Count the up and the down projection.',
              f'Each projection has $1024 \\times 4096 = 4{{,}}194{{,}}304$ weights, so one expert has {F(pe, 0)}. Eight experts hold 67,108,864.',
              label='Parameters', placeholder='a whole number'),
     num_part('What share of the layer\'s expert parameters does one token use?', 0.25, 2,
              [('one-expert', 0.125, 'You used one expert. The router picks the top 2.'),
               ('all', 1, 'You assumed every expert runs. Only the 2 chosen experts compute for a token.')],
              '2 of 8 experts run for each token.', 'Count the experts a token passes through.',
              'Each token passes through 2 of the 8 experts, so it uses $2/8 = 0.25$ of the expert weights. Its compute is that of a dense MLP twice the size of one expert.',
              placeholder='a decimal', wtol={'abs': 0.005}),
     ch_part('What does the mixture of experts save, compared with a dense layer of the same total size?',
             [('a', 'Compute per token, but not memory: all 8 experts must still be held.', None),
              ('b', 'Memory, because only 2 experts are loaded at a time.', 'You assumed idle experts leave memory. Any token may need any expert, so all stay loaded.'),
              ('c', 'Both compute and memory by a factor of 4.', 'You applied the 0.25 to memory too. Only the arithmetic per token falls.'),
              ('d', 'Neither, since the router adds as much work as it saves.', 'You overrated the router. It is one small matrix product per token.')],
             'Compute falls with the experts used; memory still holds them all.', 'Separate what runs from what is stored.',
             'Each token runs 2 experts, so its arithmetic is a quarter of the dense layer\'s. Every expert stays in memory, because the next token may need it. That is why such models are large to serve but cheap to run per token.')])

bn = 4.0 / 0.01
noise = parts_item(
    'v1-noise-scale', 5, ['optimisers'], 480, 'How large a batch',
    'A gradient noise model says the per-example gradient noise has total variance $\\operatorname{tr}\\Sigma = 4.0$, and the true gradient has squared length $\\lvert G \\rvert^2 = 0.01$. The noise scale is $B_{\\text{noise}} = \\operatorname{tr}\\Sigma / \\lvert G \\rvert^2$. Steps to a target loss behave like $S = S_{\\min}(1 + B_{\\text{noise}}/B)$ for batch size $B$.',
    [num_part('What is the noise scale $B_{\\text{noise}}$?', bn, None,
              [('inverted', 0.0025, 'You divided the other way. The noise variance goes on top.'),
               ('root', 20, 'You took a square root. The ratio of variance to squared length is the scale itself.')],
              '$4.0/0.01 = 400$.', 'Divide the noise variance by the squared gradient length.',
              '$B_{\\text{noise}} = 4.0/0.01 = 400$. Batches well below 400 are dominated by noise; well above it, extra examples add little.',
              placeholder='a whole number', wtol={'abs': 0.0005}),
     num_part('How many times fewer steps does a batch of 400 need than a batch of 100?', 2.5, 2,
              [('linear', 4, 'You scaled steps with the batch ratio. The step count follows $1 + 400/B$.'),
               ('one-side', 5, 'You gave the step count at 100 alone, $S_{\\min}(1 + 4)$, without dividing by the count at 400.')],
              '$(1 + 4)/(1 + 1) = 2.5$.', 'Work out $1 + 400/B$ for each batch.',
              'At $B = 100$ the factor is $1 + 4 = 5$; at $B = 400$ it is $1 + 1 = 2$. So the larger batch needs $5/2 = 2.5$ times fewer steps, not 4.',
              placeholder='a decimal', wtol={'abs': 0.005}),
     ch_part('Examples processed behave like $E = E_{\\min}(1 + B/B_{\\text{noise}})$. Which summary of moving from batch 100 to 400 is right?',
             [('a', 'It takes 2.5 times fewer steps but reads 1.6 times as many examples.', None),
              ('b', 'It takes 4 times fewer steps and reads the same number of examples.', 'You assumed perfect scaling. Near the noise scale the gain per example falls.'),
              ('c', 'It takes 2.5 times fewer steps and reads fewer examples.', 'You missed that each step now reads 4 times as many examples.'),
              ('d', 'It takes the same number of steps, since the noise is unchanged.', 'You forgot the batch averages the noise down.')],
             'Steps fall by 2.5 while examples rise by $2/1.25 = 1.6$.', 'Work out $1 + B/400$ at both batches.',
             'Examples scale by $(1 + 400/400)/(1 + 100/400) = 2/1.25 = 1.6$. So the larger batch trades 1.6 times the data for 2.5 times fewer steps. Near the noise scale that trade stays good; far above it, it does not.')])

po, pe_ = 0.8, 0.72 * 0.68 + 0.28 * 0.32
kap = (po - pe_) / (1 - pe_)
kappa = parts_item(
    'v1-judge-agreement', 4, ['post-eval'], 420, 'Do two judges agree',
    'Two graders mark 100 model answers as good or bad. Both say good on 60, both say bad on 20, the first says good and the second bad on 12, and the reverse on 8.',
    [num_part('On what share of answers do the graders agree?', po, 2,
              [('good-only', 0.6, 'You counted the agreements on good only. Agreeing on bad counts too.'),
               ('disagreement', 0.2, 'You gave the share where they disagree.')],
              '$(60 + 20)/100$.', 'Add the two agreeing cells.',
              'They agree on $60 + 20 = 80$ of 100 answers, a share of 0.8.', placeholder='a decimal', wtol={'abs': 0.005}),
     num_part('What agreement would two graders with these same good rates reach by chance? Give four decimals.', round(pe_, 4), 4,
              [('coin', 0.5, 'You assumed each grader says good half the time. Their rates are 0.72 and 0.68.'),
               ('good-only', round(0.72 * 0.68, 4), 'You counted chance agreement on good only. Add both saying bad.')],
              '$0.72 \\times 0.68 + 0.28 \\times 0.32$.', 'The first says good on 72, the second on 68.',
              f'Chance agreement is $0.72 \\times 0.68 + 0.28 \\times 0.32 = 0.4896 + 0.0896 = {F(pe_, 4)}$.', placeholder='four decimals'),
     num_part('What is Cohen\'s $\\kappa$, the agreement beyond chance as a share of the most possible? Give four decimals.', round(kap, 4), 4,
              [('no-divide', round(po - pe_, 4), 'You stopped at the gap $0.8 - 0.5792$. Divide it by $1 - 0.5792$.'),
               ('over-observed', round((po - pe_) / po, 4), 'You divided by the observed 0.8. The scale is the room above chance, $1 - 0.5792$.')],
              '$\\kappa = (0.8 - 0.5792)/(1 - 0.5792)$.', 'Measure the gap above chance, then scale it by the room above chance.',
              f'$\\kappa = 0.2208/0.4208 = {F(kap, 4)}$. Raw agreement of 0.8 looks strong, but half of it is what chance gives. Report $\\kappa$ before trusting either grader as a reference.',
              placeholder='four decimals')])

w_l, w_r = 0.5 / 0.8, 0.5 / 0.2
is_est = (w_l * 1 + w_l * 0 + w_l * 1 + w_r * 3) / 4
offp = parts_item(
    'v1-off-policy', 5, ['rl-mdp'], 480, 'Scoring a policy from old logs',
    'A logging policy chose action L with chance 0.8 and R with chance 0.2, once per episode. Four logged episodes went L with reward 1, L with reward 0, L with reward 1, and R with reward 3. You want the value of a new policy that picks each action with chance 0.5.',
    [num_part('What importance weight does an episode that chose L get?', w_l, 3,
              [('inverted', 1.6, 'You divided the logging chance by the new chance. The weight is new over old, $0.5/0.8$.'),
               ('target-only', 0.5, 'You used the new policy\'s chance alone. Divide it by the logging chance.')],
              '$0.5/0.8 = 0.625$.', 'Divide the new policy\'s chance by the logging policy\'s.',
              'The weight is $\\pi_{\\text{new}}/\\pi_{\\text{old}} = 0.5/0.8 = 0.625$. An R episode gets $0.5/0.2 = 2.5$.', placeholder='three decimals'),
     num_part('What is the ordinary importance-sampling estimate of the new policy\'s value? Give four decimals.', is_est, 4,
              [('plain-mean', 1.25, 'You averaged the rewards unweighted. That estimates the logging policy.'),
               ('normalised', 2.0, 'You divided by the sum of the weights, 4.375. That is the weighted estimator; the ordinary one divides by 4.')],
              'Average weight times reward over the 4 episodes.', 'Multiply each reward by its weight, then average.',
              f'$(0.625 + 0 + 0.625 + 2.5 \\times 3)/4 = 8.75/4 = {F(is_est, 4)}$. Unweighted, the rewards average 1.25.', placeholder='four decimals'),
     ch_part('Why is this estimate fragile?',
             [('a', 'The one R episode carries weight 2.5 and supplies most of the total.', None),
              ('b', 'The weights should sum to 1, and here they do not.', 'You expected normalised weights. Ordinary importance sampling is unbiased without that.'),
              ('c', 'The new policy is greedy, so importance weights do not apply.', 'You misread the new policy: it picks each action half the time.'),
              ('d', 'Importance sampling is biased whenever rewards differ.', 'You called it biased. It is unbiased; its trouble is variance.')],
             'One rare action with a large weight dominates.', 'Look at which episode contributes most to 8.75.',
             'The R episode contributes 7.5 of the 8.75. Without it, the three L episodes alone would give $1.25/3 = 0.42$. Large weights on rare actions make the estimate high-variance.')])

code1 = code_item(
    'v1-top-p', ['mi-code', 'softmax-cross-entropy'], 'top_p_keep',
    'Nucleus sampling keeps the smallest set of tokens whose probabilities add up to at least `p`, taking tokens from the most likely down. Ties in probability go to the lower index. At least one token is always kept. `top_p_keep(probs, p)` returns the kept token indices in ascending order. `top_p_keep([0.5, 0.3, 0.2], 0.6)` is `[0, 1]`: 0.5 alone falls short of 0.6.',
    code_widget('def top_p_keep(probs, p):\n    ...\n', [C.tp_tests[0], C.tp_tests[2]], C.tp_tests, C.TP_SOL,
                [(C.TP_SHORT, 1, 'Stops before the token that crosses p, so the kept mass falls short.'),
                 (C.TP_STRICT, 2, 'Uses > for >=, so a set that reaches p exactly takes one token too many.'),
                 (C.TP_ORDER, 4, 'Returns the indices in probability order, not ascending.')],
                'Submit runs 8 hidden tests. Each result must equal the expected list.'),
    'Not all tests pass yet. Try a set whose probabilities reach p exactly.',
    {'test-1': 'Keep adding tokens until the kept mass reaches p, including the token that crosses it.',
     'test-2': 'A kept mass exactly equal to p is enough: compare with >=.',
     'test-4': 'Return the kept indices sorted in ascending order.'},
    'Sort the indices by falling probability, breaking ties by index. Add tokens until the running total reaches `p`, keeping the one that crosses it. Return the kept indices sorted.')

talk1 = talk_item(
    'v1-one-seed-claim', ['ablation'], 'One seed each',
    'Say your answer aloud first, then type it in at most 250 words.\n\nA colleague says their new optimiser beats the baseline: 71.8% against 71.2% accuracy, one training run each. Across seeds, either method\'s accuracy varies with a standard deviation of about 0.4 points. What do you tell them, and what do you run before believing it?',
    '*An example answer. Your own words are the real answer.*\n\nOne run each cannot separate a 0.6-point gap from seed noise. With a spread of 0.4 points per run, the difference of two single runs has a standard deviation of about $0.4 \\times \\sqrt 2 = 0.57$ points. The gap is about one of those, which is what chance gives often.\n\nI would run five seeds of each, with the same seeds and data order for both methods so the runs pair up. Unpaired, the standard error of the mean difference is about $0.4 \\times \\sqrt{2/5} = 0.25$ points, and pairing usually lowers it. A gap of 0.6 would then be over two standard errors.\n\nI would also check the tuning was fair: the same budget of learning-rate trials for both. I would report the mean and spread over seeds, not the best run. If the gap holds, I would test one more dataset before any claim.',
    [(2, 'Says one run each cannot separate the gap from seed noise'),
     (2, 'Gives the spread of a single difference, about 0.57 points'),
     (2, 'Plans several seeds per method, paired by seed and data order'),
     (2, 'Gives the standard error with five seeds, about 0.25 points, and judges the gap against it'),
     (1, 'Checks the tuning budget was equal for both methods'),
     (1, 'Reports mean and spread over seeds, not the best run')])

write('exams/mock-ml-research.json', mock('mock-ml-research', 'ML research interview', q1, [moe, noise, kappa, offp], code1, talk1))

# ======================================================================= version 2
q2 = [num_item(
    'v2-direct-indirect', 4, ['ip-stream'], 150, 'Direct and total effects',
    'Removing one attention head lowers the logit difference between two answers by 2.0. The head\'s own direct contribution to that difference, read off the residual stream, is 3.0. If the total effect is the direct effect plus an indirect effect through later layers, what is the indirect effect?',
    -1.0, 2,
    [('added', 5.0, 'You added the two effects. The total is the sum, so the indirect part is the total minus the direct.'),
     ('sign', 1.0, 'You flipped the sign. Later layers made up part of the loss, so the indirect effect is negative.')],
    'Indirect equals total minus direct: $2.0 - 3.0$.',
    'Write total = direct + indirect and solve.',
    'The indirect effect is $2.0 - 3.0 = -1.0$. Later heads partly made up for the removed head. Direct attribution alone would overstate what removing the head does.',
    placeholder='a number', wtol={'abs': 0.005}),
    num_item(
    'v2-all-reduce', 4, ['gpt-hardware', 'flop-memory'], 180, 'Averaging gradients across GPUs',
    'A model of 1 billion parameters keeps its gradients in bf16. Eight GPUs average gradients each step with a ring all-reduce, in which each GPU sends $2(N - 1)/N$ times the gradient\'s size. How many GB does each GPU send per step? Give two decimals.',
    2 * 7 / 8 * 2, 2,
    [('once', 7 / 8 * 2, 'You counted one pass of the ring. An all-reduce makes two: one to sum and one to share the sums.'),
     ('everyone', 14, 'You had each GPU send the full gradient to the 7 others. The ring sends only pieces.')],
    'The gradient is 2 GB; each GPU sends $2 \\times 7/8$ of it.',
    'Find the gradient\'s size in bytes first.',
    'The gradient is $10^9 \\times 2$ bytes, or 2 GB. Each GPU sends $2 \\times 7/8 \\times 2 = 3.5$ GB. The amount barely grows with more GPUs, which is why the ring is used.',
    label='GB', placeholder='two decimals')]

tk = (1 - 0.8 ** 5) / 0.2
spec = parts_item(
    'v2-speculative', 4, ['gpt-hardware', 'flop-memory'], 420, 'Drafting tokens ahead',
    'A small draft model proposes 4 tokens at a time. The large model checks them in one pass, accepting each with chance 0.8 independently and stopping at the first rejection. Every pass also yields one token of its own, so a pass gives 1 plus the number of accepted drafts.',
    [num_part('How many tokens does one pass yield on average? Give two decimals.', round(tk, 2), 2,
              [('all-accepted', 5, 'You assumed every draft is accepted. Acceptance stops at the first rejection.'),
               ('k-times-alpha', 3.2, 'You multiplied 4 drafts by 0.8. Acceptance stops at the first rejection, and the pass adds its own token.')],
              'The mean is $1 + 0.8 + 0.8^2 + 0.8^3 + 0.8^4$.', 'Draft $j$ is used only if drafts 1 to $j$ are all accepted.',
              f'Draft $j$ counts with chance $0.8^j$, so the mean is $1 + 0.8 + 0.64 + 0.512 + 0.4096 = {F(tk, 4)}$. That equals $(1 - 0.8^5)/(1 - 0.8)$.', placeholder='two decimals'),
     num_part('Each draft token costs 0.1 of a large-model pass. What is the speed-up over plain decoding, one token per pass? Give two decimals.', round(tk / 1.4, 2), 2,
              [('no-draft-cost', round(tk, 2), 'You left out the drafting time. Each round costs $1 + 4 \\times 0.1 = 1.4$ passes.'),
               ('draft-only', round(tk / 0.4, 2), 'You charged the drafts only. The large model\'s pass costs 1 as well.')],
              'Divide the tokens per round by the round\'s cost, 1.4.', 'A round costs one large pass plus four drafts.',
              f'A round costs $1 + 0.4 = 1.4$ passes and yields {F(tk, 4)} tokens. The speed-up is $3.3616/1.4 = {F(tk / 1.4, 2)}$.', placeholder='two decimals'),
     ch_part('The acceptance chance falls to 0.5 on harder text. What happens?',
             [('a', 'It still helps, but less: about 1.94 tokens a round, a speed-up near 1.38.', None),
              ('b', 'It becomes slower than plain decoding.', 'You expected a loss. A round still yields about 1.94 tokens for 1.4 passes.'),
              ('c', 'Nothing changes, since the pass always yields its own token.', 'You ignored the drafts. Fewer are accepted, so a round yields less.'),
              ('d', 'The output quality drops, because more drafts are wrong.', 'You blamed quality. Rejected drafts are discarded; the large model decides every token.')],
             'Fewer drafts are accepted, so a round yields less, but still more than one.', 'Recompute $(1 - 0.5^5)/(1 - 0.5)$.',
             'At 0.5 a round yields $(1 - 0.5^5)/0.5 = 1.9375$ tokens, a speed-up of $1.9375/1.4 = 1.38$. The output is unchanged: the large model accepts or replaces every token.')])

e50, n90 = 1 - 0.99 ** 50, math.ceil(math.log(0.1) / math.log(0.99))
ema = parts_item(
    'v2-weight-average', 4, ['optimisers'], 420, 'An average of the weights',
    'You evaluate a moving average of the weights, $\\bar w_t = 0.99 \\bar w_{t-1} + 0.01 w_t$, starting from $\\bar w_0 = 0$. To see how it lags, suppose one weight jumps to 1 at step 1 and stays there.',
    [num_part('What is the average after 50 steps? Give three decimals.', round(e50, 3), 3,
              [('linear', 0.5, 'You moved a hundredth of the full way each step. Each step closes a hundredth of the gap that is left.'),
               ('decay-only', round(0.99 ** 50, 3), 'You gave the gap still left, $0.99^{50}$. The average is 1 minus that.')],
              'The gap to 1 shrinks by 0.99 each step: $1 - 0.99^{50}$.', 'Track the gap $1 - \\bar w_t$.',
              f'The gap starts at 1 and is multiplied by 0.99 each step, so after 50 steps $\\bar w = 1 - 0.99^{{50}} = {F(e50, 3)}$.', placeholder='three decimals'),
     num_part('After how many steps does the average first reach 0.9?', n90, None,
              [('window', 100, 'You used the window $1/(1 - 0.99) = 100$. Reaching 0.9 takes longer.'),
               ('floor', n90 - 1, 'You rounded down. After 229 steps the average is still just below 0.9.')],
              'Solve $0.99^n \\le 0.1$.', 'The gap must fall to 0.1.',
              f'$0.99^n \\le 0.1$ gives $n \\ge \\ln 0.1/\\ln 0.99 = {F(math.log(0.1) / math.log(0.99), 1)}$, so step {n90}. The average lags the weights by a few hundred steps.',
              label='Steps', placeholder='a whole number'),
     ch_part('Early in training the average sits far below the weights. What is the usual fix?',
             [('a', 'Divide by $1 - 0.99^t$, which corrects the pull towards the zero start.', None),
              ('b', 'Use a decay of 0.999, so the average changes less.', 'You slowed it further. A higher decay lags more, not less.'),
              ('c', 'Start the average at 1.', 'You picked the answer you expect. The start should be the first weights, not a guess.'),
              ('d', 'Average only the gradients instead.', 'You changed the quantity. That is momentum, a different tool.')],
             'The zero start biases the early average, and the correction divides it out.', 'Ask what pulls the early average down.',
             'With a zero start the average holds only a share $1 - 0.99^t$ of the weight\'s value. Dividing by that factor removes the bias, as Adam does for its moments. Starting at the first weights also works.')])

deff = 1 + 4 * 0.3
se_n = math.sqrt(0.7 * 0.3 / 1000)
clus = parts_item(
    'v2-clustered-benchmark', 5, ['post-eval', 'standard-error'], 480, 'Questions that come in groups',
    'A benchmark has 200 passages with 5 questions each, 1,000 questions in all. A model scores 0.70. Questions on one passage are correlated: the intraclass correlation is 0.3.',
    [num_part('What is the design effect, $1 + (m - 1)\\rho$ for groups of $m$?', deff, 2,
              [('m', 1 + 5 * 0.3, 'You used $m$ for $m - 1$. Within a group of 5, each question has 4 others.'),
               ('no-one', 4 * 0.3, 'You left out the 1. The design effect starts at 1 for independent questions.')],
              '$1 + 4 \\times 0.3 = 2.2$.', 'Use $m = 5$ and $\\rho = 0.3$.',
              'The design effect is $1 + 4 \\times 0.3 = 2.2$: the variance is 2.2 times what 1,000 independent questions give.', placeholder='a decimal', wtol={'abs': 0.005}),
     num_part('What is the standard error of the accuracy, allowing for the groups? Give four decimals.', round(se_n * math.sqrt(deff), 4), 4,
              [('naive', round(se_n, 4), 'You treated the 1,000 questions as independent. Multiply by $\\sqrt{2.2}$.'),
               ('no-root', round(se_n * deff, 4), 'You multiplied the standard error by 2.2. The design effect scales the variance, so the standard error grows by $\\sqrt{2.2}$.')],
              'The naive $\\sqrt{0.21/1000}$ times $\\sqrt{2.2}$.', 'Find the naive standard error first.',
              f'The naive standard error is $\\sqrt{{0.7 \\times 0.3/1000}} = {F(se_n, 4)}$. Times $\\sqrt{{2.2}} = {F(math.sqrt(deff), 4)}$ it is {F(se_n * math.sqrt(deff), 4)}.', placeholder='four decimals'),
     ch_part('What does the clustering mean for comparing two models on this benchmark?',
             [('a', 'It holds about as much information as 455 independent questions, so gaps need to be wider to count.', None),
              ('b', 'Nothing, since both models face the same clusters.', 'You assumed clustering cancels. It widens the error bars of each score.'),
              ('c', 'It is worth 5,000 questions, since each passage counts five times.', 'You multiplied where you should divide. Correlated questions add less than independent ones.'),
              ('d', 'The accuracy itself is biased by the clusters.', 'You confused bias and spread. The mean is fine; its standard error is larger.')],
             'The effective sample size is $1000/2.2$, about 455.', 'Divide the questions by the design effect.',
             'Dividing 1,000 by 2.2 gives about 455 effective questions. Error bars are $\\sqrt{2.2} = 1.48$ times wider than the naive ones. Report clustered standard errors when questions share a source.')])

g1, g2, g3, lam = 1 + 2.0, 1 + 0 + 1.0, 1 + 0 + 2, 0.5
glam = (1 - lam) * g1 + (1 - lam) * lam * g2 + lam ** 2 * g3
lret = parts_item(
    'v2-lambda-return', 5, ['rl-td', 'bellman-backups'], 480, 'Blending returns',
    'An episode from $s_0$ gives rewards 1, 0 and 2 and then ends, with $\\gamma = 1$. The value estimates are $V(s_1) = 2.0$ and $V(s_2) = 1.0$. So the one-step return is 3.0, the two-step return 2.0 and the full return 3. The $\\lambda$-return blends them with weights $(1 - \\lambda)$, $(1 - \\lambda)\\lambda$ and $\\lambda^2$, here with $\\lambda = 0.5$.',
    [num_part('What weight does the two-step return get?', 0.25, 2,
              [('lambda-only', 0.5, 'You gave $\\lambda$ alone. The two-step weight is $(1 - \\lambda)\\lambda$.'),
               ('one-minus', 0.75, 'You gave $1 - \\lambda^2$. The two-step weight is $(1 - \\lambda)\\lambda$.')],
              '$(1 - 0.5) \\times 0.5 = 0.25$.', 'Use the second weight in the list.',
              'The weights are 0.5, 0.25 and 0.25, and they sum to 1. The episode ends after three steps, so the full return takes the rest.', placeholder='a decimal', wtol={'abs': 0.005}),
     num_part('What is the $\\lambda$-return from $s_0$? Give two decimals.', glam, 2,
              [('mean', round((g1 + g2 + g3) / 3, 4), 'You averaged the three returns equally. The weights are 0.5, 0.25 and 0.25.'),
               ('full', 3.0, 'You gave the full return, which is $\\lambda = 1$. With 0.5 the shorter returns count too.')],
              '$0.5 \\times 3.0 + 0.25 \\times 2.0 + 0.25 \\times 3$.', 'Weight each return and add.',
              f'$0.5 \\times 3.0 + 0.25 \\times 2.0 + 0.25 \\times 3 = 1.5 + 0.5 + 0.75 = {F(glam, 2)}$.', placeholder='two decimals', wtol={'abs': 0.005}),
     ch_part('What do $\\lambda = 0$ and $\\lambda = 1$ give?',
             [('a', 'The one-step TD target and the full Monte Carlo return.', None),
              ('b', 'The full return and the one-step target, in that order.', 'You swapped them. At $\\lambda = 0$ only the first weight, $1 - \\lambda$, survives.'),
              ('c', 'Both give the plain average of the returns.', 'You assumed equal weights. The weights depend on $\\lambda$.'),
              ('d', 'Zero and the largest return.', 'You read $\\lambda$ as a scale on the target. It only shifts the blend.')],
             '$\\lambda$ slides from bootstrapping to the full return.', 'Put 0 and then 1 into the three weights.',
             'At $\\lambda = 0$ the weights are 1, 0, 0: the one-step target. At $\\lambda = 1$ they are 0, 0, 1: the full return. Values between trade bias from the estimates against variance from the rewards.')])

code2 = code_item(
    'v2-rank-auc', ['mi-code', 'standard-error'], 'rank_auc',
    'The area under the ROC curve equals the chance that a randomly chosen positive gets a higher score than a randomly chosen negative, counting a tie as half. `rank_auc(scores, labels)` returns that share over every positive-negative pair, as a float. Labels are 0 or 1 and both occur. `rank_auc([0.9, 0.8, 0.3, 0.1], [1, 1, 0, 0])` is 1.0.',
    code_widget('def rank_auc(scores, labels):\n    ...\n', [C.auc_tests[0], C.auc_tests[1]], C.auc_tests, C.AUC_SOL,
                [(C.AUC_SWAP, 1, 'Swaps the classes, so it measures negatives outranking positives.'),
                 (C.AUC_TIES0, 3, 'Counts a tie as a loss instead of half a win.'),
                 (C.AUC_DEN, 6, 'Divides by the positives squared instead of positives times negatives.')],
                'Submit runs 8 hidden tests. Each result must equal the expected value, to a relative 1e-9.'),
    'Not all tests pass yet. Try two equal scores, one from each class.',
    {'test-1': 'Count pairs where the positive outranks the negative, not the reverse.',
     'test-3': 'A tie between a positive and a negative counts as half a pair.',
     'test-6': 'Divide by the number of positive-negative pairs: positives times negatives.'},
    'Split the scores by label, then compare every positive with every negative: 1 for a win, 0.5 for a tie. Divide by the number of pairs. Sorting gives the same answer faster for long lists.')

talk2 = talk_item(
    'v2-loss-down-score-flat', ['contamination'], 'Loss down, score flat',
    'Say your answer aloud first, then type it in at most 250 words.\n\nYour new pretraining mix lowers held-out loss, yet a reasoning benchmark is flat. A teammate then finds that 300 of its 1,000 questions overlap the training data, and the old model scored 0.81 on those against 0.64 on the rest. What do you conclude, and what do you check next?',
    '*An example answer. Your own words are the real answer.*\n\nFirst, the headline score mixes two populations. The old model scored $0.3 \\times 0.81 + 0.7 \\times 0.64 = 0.691$ overall, and the overlapping items lift it. The gap of 0.17 between the two parts is about $0.17/0.029 = 5.9$ standard errors, using $\\sqrt{0.81 \\times 0.19/300 + 0.64 \\times 0.36/700} = 0.029$. That is no accident: the overlap probably reflects memorised items.\n\nSo I would report the clean 700 separately for both models, with standard errors. A flat headline can hide a real gain on clean items, or a loss masked by memorisation.\n\nNext I would check how the overlap was found, for example a 13-gram match, and test a looser threshold. I would also ask whether held-out loss is measured on text like the benchmark. Lower loss on web text need not mean better reasoning. Finally I would deduplicate the new mix against the benchmark before the next run.',
    [(2, 'Splits the score into overlapping and clean items, about 0.691 overall'),
     (2, 'Judges the 0.17 gap with a standard error, about 0.029, so about 6 standard errors'),
     (2, 'Reports both models on the clean 700 with error bars'),
     (2, 'Questions how overlap was detected and tests another threshold'),
     (1, 'Notes held-out loss on other text need not track the benchmark'),
     (1, 'Deduplicates the training mix against the benchmark next time')])

write('exams/mock-ml-research-2.json', mock('mock-ml-research-2', 'ML research interview, version 2', q2, [spec, ema, clus, lret], code2, talk2,
                                            version_of='mock-ml-research'))
