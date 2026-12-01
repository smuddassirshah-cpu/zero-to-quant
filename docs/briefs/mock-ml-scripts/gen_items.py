"""Writes the ML interview bank family, app/content/bank/ml-1.json to ml-4.json (method A: closed forms in floats).

Run from the repo root: python3 docs/briefs/mock-ml-scripts/gen_items.py   (gen_mocks.py writes the two mocks)
check_numbers.py recomputes every stated figure a second way and checks it at its JSON path.
Each item was searched against every course, exam, bank and drill stem for a shared setup and method (report: freshness).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_lib import fmt as F, num_item, ch_item, bank_item, code_widget, write  # noqa: E402
import code_items as C  # noqa: E402

CODE_FB = {'correct': 'Every hidden test passed.'}
HOW_CLOSE = 'Submit runs 8 hidden tests. Each result must equal the expected value, to a relative 1e-9.'
HOW_INT = 'Submit runs 8 hidden tests. Each result must equal the expected whole number.'

# ======================================================================= ml-1
ml1 = []

ml1.append(num_item(
    'ml1-broadcast-bug', 3, 'bp-arrays', ['bp-arrays', 'array-shapes', 'mi-theory'], 120, 'backprop/l14-broadcasting-backwards',
    'A model returns predictions `pred` of shape (256, 1), and the targets `y` have shape (256,). A colleague computes the loss as `((pred - y) ** 2).mean()`. How many numbers does that mean average?',
    256 * 256, None,
    [('intended', 256, 'You counted what the loss should average. The two shapes broadcast to (256, 256) first.'),
     ('added', 512, 'You added the two lengths. Broadcasting multiplies them: every prediction meets every target.')],
    'The shapes broadcast to (256, 256), so 65,536 squared gaps are averaged.',
    'Line the shapes up from the right: (256, 1) against (1, 256).',
    'NumPy reads `y` as (1, 256), so `pred - y` is (256, 256): every prediction minus every target. The mean runs over 65,536 numbers and no error is raised. Flatten `pred` first.',
    label='Count', placeholder='a whole number'))

lora = 24 * 2 * (1024 * 8 + 8 * 1024)
ml1.append(num_item(
    'ml1-lora-count', 3, 'gpt-scale', ['network-params', 'parameter-counts', 'mi-theory'], 150, 'gpt/l13-counting-parameters',
    'You fine-tune a 24-layer model of width 1,024 with rank-8 low-rank adapters on the query and value projections of every layer. Each adapter adds a 1,024 by 8 and an 8 by 1,024 matrix beside a frozen 1,024 by 1,024 one. How many parameters do you train?',
    lora, None,
    [('one-factor', lora // 2, 'You counted one of the two thin matrices. Each adapter has both, $1024 \\times 8$ and $8 \\times 1024$.'),
     ('full', 24 * 2 * 1024 * 1024, 'You counted the frozen matrices. Only the adapters are trained.')],
    'Each adapter trains $2 \\times 1024 \\times 8$ numbers.',
    'Count one adapter, then multiply by 2 projections and 24 layers.',
    f'One adapter holds $1024 \\times 8 + 8 \\times 1024 = 16{{,}}384$ parameters. Two per layer over 24 layers gives {F(lora, 0)}. That is about 1.6% of the 50,331,648 frozen numbers it sits beside.',
    label='Parameters', placeholder='a whole number'))

ce_t = math.log(1 + math.exp(-1))
ml1.append(num_item(
    'ml1-temperature-loss', 3, 'mk-loss', ['cross-entropy', 'softmax-cross-entropy', 'mi-theory'], 150, 'makemore/l12-temperature',
    'A two-class model outputs logits (2, 0), and the true class is the first. You divide the logits by a temperature of 2 before the softmax. What is the cross-entropy loss in nats? Give four decimals.',
    round(ce_t, 4), 4,
    [('no-temperature', round(math.log(1 + math.exp(-2)), 4), 'You used the logits as they were. Divided by 2 they become (1, 0).'),
     ('multiplied', round(math.log(1 + math.exp(-4)), 4), 'You multiplied by the temperature. Dividing by 2 flattens the softmax, so the loss rises.')],
    'At temperature 2 the logits are (1, 0), and the loss is $\\ln(1 + e^{-1})$.',
    'Divide each logit by 2 first.',
    f'The logits become (1, 0), so the true class has probability $1/(1 + e^{{-1}}) = {F(1 / (1 + math.exp(-1)), 4)}$. The loss is $\\ln(1 + e^{{-1}}) = {F(ce_t, 4)}$ nats. At temperature 1 it would be {F(math.log(1 + math.exp(-2)), 4)}.',
    placeholder='four decimals'))

ml1.append(num_item(
    'ml1-norm-gradient', 3, 'bp-chain', ['backprop-by-hand', 'mi-theory'], 120, 'backprop/l4-every-gradient-by-hand',
    'A regulariser uses the length of a vector, $f = \\lVert \\mathbf{v} \\rVert = \\sqrt{v_1^2 + v_2^2}$. At $\\mathbf{v} = (3, 4)$, what is $\\partial f / \\partial v_1$?',
    0.6, 2,
    [('squared-norm', 6, 'You differentiated the squared length, $2v_1$. The square root divides by $2\\lVert\\mathbf{v}\\rVert$.'),
     ('no-divide', 3, 'You gave $v_1$ alone. The chain rule through the root divides it by the length 5.')],
    'The gradient of a length is the vector over its length: $3/5$.',
    'Write $f = \\sqrt{s}$ with $s = v_1^2 + v_2^2$ and chain the two steps.',
    'Here $\\partial f/\\partial s = 1/(2\\sqrt s) = 1/10$ and $\\partial s/\\partial v_1 = 2v_1 = 6$. Their product is $6/10 = 0.6$. The gradient $(0.6, 0.8)$ is the unit vector along $\\mathbf{v}$.',
    placeholder='a decimal', wtol={'abs': 0.005}))

s2, k, b2 = 0.36, 4, 0.05
e_knn = b2 + s2 / k + s2
ml1.append(num_item(
    'ml1-knn-error', 3, 'nt-general', ['bias-variance', 'mi-theory'], 150, 'research-int/l6-bias-variance-aloud',
    'A $k$-nearest-neighbour regression averages $k = 4$ training targets, each with independent noise of variance 0.36. At one test point its squared bias is 0.05. What is the expected squared error on a fresh noisy target there?',
    round(e_knn, 2), 2,
    [('no-noise', round(b2 + s2 / k, 2), 'You left out the noise on the fresh target. It adds 0.36 that no model removes.'),
     ('no-average', round(b2 + s2 + s2, 2), 'You took the variance of one neighbour. The average of 4 divides it by 4.')],
    'Squared bias, plus the variance of an average of 4, plus the noise.',
    'The variance of a mean of $k$ independent values is $\\sigma^2/k$.',
    f'The prediction varies by $0.36/4 = {F(s2 / k, 2)}$. Add the squared bias 0.05 and the target noise 0.36. That gives {F(e_knn, 2)}.',
    placeholder='two decimals'))

ml1.append(num_item(
    'ml1-l1-pull', 3, 'nt-general', ['sl-regularise', 'mi-theory'], 120, 'nn-train/l9-weight-decay',
    'A weight sits at $w = 0.002$. One run adds the penalty $\\lambda \\lvert w \\rvert$ to the loss and another adds $\\tfrac{\\lambda}{2} w^2$, both with $\\lambda = 0.01$. How many times larger is the first penalty\'s gradient on $w$?',
    500, None,
    [('no-half', 250, 'You took the gradient of $\\lambda w^2$, which is $2\\lambda w$. With the half it is $\\lambda w$.'),
     ('squared', 250000, 'You divided by $w^2$. The ratio is $\\lambda$ over $\\lambda w$, so $1/w$.')],
    'The L1 gradient is $\\lambda$ whatever the size; the L2 gradient is $\\lambda w$.',
    'Differentiate each penalty at $w = 0.002$.',
    'The L1 gradient is $\\lambda = 0.01$; the L2 gradient is $\\lambda w = 0.00002$. Their ratio is $1/w = 500$. Near zero only the L1 pull stays strong, which is why it sets weights to exactly zero.',
    label='Ratio', placeholder='a whole number'))

ent = -(0.5 * math.log2(0.5) + 0.25 * math.log2(0.25) + 2 * 0.125 * math.log2(0.125))
ml1.append(num_item(
    'ml1-attention-entropy', 3, 'sqn-attend', ['sqn-attend', 'attention-arithmetic', 'mi-theory'], 120, 'sequence/l9-self-attention',
    'One query\'s attention weights over four keys are 1/2, 1/4, 1/8 and 1/8. What is the entropy of that attention pattern in bits?',
    ent, 2,
    [('uniform', 2, 'You gave the entropy of even attention over 4 keys. This pattern is more focused, so lower.'),
     ('nats', round(ent * math.log(2), 4), 'You used the natural log, which gives nats. Bits use base 2.')],
    'Sum $-w \\log_2 w$ over the four weights.',
    'Each weight is a power of 2, so each $\\log_2$ is a whole number.',
    'The terms are $\\tfrac12 \\times 1 + \\tfrac14 \\times 2 + 2 \\times \\tfrac18 \\times 3 = 0.5 + 0.5 + 0.75 = 1.75$ bits. Even attention over 4 keys would give 2 bits. Low entropy marks a head that looks at few positions.',
    placeholder='a number', wtol={'abs': 0.0005}))

bub = 3 / 15
ml1.append(num_item(
    'ml1-pipeline-bubble', 4, 'gpt-hardware', ['gpt-hardware', 'flop-memory', 'mi-theory'], 160, 'gpt/l17-waiting-for-memory',
    'A model is split across 4 devices as pipeline stages, and each batch is cut into 12 microbatches. In the simple fill-and-drain schedule, a step lasts $m + p - 1$ microbatch slots, of which each device is busy for $m$. What share of each device\'s time is idle?',
    bub, 2,
    [('over-m', 0.25, 'You divided the idle slots by $m = 12$. Divide by the whole step, $m + p - 1 = 15$ slots.'),
     ('stages', 0.75, 'You gave $(p - 1)/p$. The idle share falls as microbatches are added.')],
    'Idle share is $(p - 1)/(m + p - 1) = 3/15$.',
    'Count the slots in a step and the slots a device works.',
    'A step lasts $12 + 4 - 1 = 15$ slots and each device works 12 of them. The idle share is $3/15 = 0.2$. More microbatches shrink it.',
    label='Idle share', placeholder='a decimal', wtol={'abs': 0.005}))

ml1.append(bank_item(
    'ml1-smoothed-ce', 3, 'mi-code', ['mi-code', 'softmax-cross-entropy'], 360, 'ml-int/l5-stable-softmax',
    'Complete `smoothed_ce`.',
    code_widget('import math\n\n\ndef smoothed_ce(logits, target, eps):\n    ...\n',
                [C.sm_tests[0], C.sm_tests[2]], C.sm_tests, C.SM_SOL,
                [(C.SM_BITS, 1, 'Divides by ln 2, so the loss comes out in bits.'),
                 (C.SM_K1, 2, 'Spreads the smoothing over the other K - 1 classes instead of all K.'),
                 (C.SM_NAIVE, 4, 'Exponentiates the raw logits, so a logit of 1000 overflows.')], HOW_CLOSE),
    dict(CODE_FB, generic='Not all tests pass yet. Try one huge logit, and a smoothing of 0.1 on three classes.',
         byKey={'test-1': 'The loss is in nats: use the natural log and do not divide by ln 2.',
                'test-2': 'The smoothed target puts eps/K on every class, the true one included, plus 1 - eps on the true one.',
                'test-4': 'A logit of 1000 overflows `math.exp`. Subtract the largest logit before you exponentiate.'}),
    'Compute log-softmax as the logit minus a log-sum-exp taken after subtracting the largest logit. The target mixes $1 - \\varepsilon$ on the true class with $\\varepsilon/K$ on every class. The loss is minus the target-weighted sum of log-probabilities.',
    prose='Label smoothing trains against a softened target: $q_i = \\varepsilon/K$ for every class, plus $1 - \\varepsilon$ on the true class. `smoothed_ce(logits, target, eps)` returns $-\\sum_i q_i \\ln p_i$ in nats, where $\\mathbf{p}$ is the softmax of `logits` (a list of $K$ floats). It must not overflow for logits as large as 1,000. With `eps = 0` it is the plain cross-entropy: `smoothed_ce([2.0, 1.0, 0.0], 0, 0.0)` is about 0.4076.',
    style='coding'))

write('bank/ml-1.json', {'id': 'ml-1', 'name': 'Machine learning interviews, set 1',
                         'description': 'Questions of the kind asked in machine learning research interviews: a broadcasting bug, adapter counts, temperature, gradients, bias and variance, penalties, attention entropy and pipeline idle time, with one short coding task. Each item unlocks when the lesson that teaches its idea is finished.',
                         'items': ml1})

# ======================================================================= ml-2
ml2 = []

ml2.append(num_item(
    'ml2-head-index', 4, 'sqn-self', ['bp-arrays', 'array-shapes', 'mi-theory'], 160, 'sequence/l11-many-heads',
    'A fused projection returns `x` of shape (2, 10, 144), with queries, keys and values side by side. Code splits it with `out = x.reshape(2, 10, 3, 4, 12).transpose(2, 0, 3, 1, 4)`, of shape (3, 2, 4, 10, 12): query, key or value first, then batch, head, token and head dimension. The entry `out[1, 0, 3, 7, 5]` equals `x[0, 7, c]`. What is `c`?',
    1 * 48 + 3 * 12 + 5, None,
    [('no-which', 3 * 12 + 5, 'You left out which of query, key or value. Each owns a block of 48 columns, and the key is the second block.'),
     ('head-first', 3 * 36 + 1 * 12 + 5, 'You put the head before the query-key-value index. The last axis reads as (3, 4, 12), so the three-way index comes first.')],
    'The key block starts at column 48, head 3 adds 36, and the fifth entry adds 5.',
    'The reshape reads the 144 columns as 3 blocks of 4 heads of 12; the transpose only moves the other axes.',
    'The last axis of 144 is read as (3, 4, 12), with the 12 changing fastest. So the column is $48 \\times 1 + 12 \\times 3 + 5 = 89$. The transpose moves the token and query-key-value axes but leaves every column where it was.',
    label='Column', placeholder='a whole number'))

std, sep = 64 * 128 * 9, 64 * 9 + 64 * 128
ml2.append(num_item(
    'ml2-separable-saving', 4, 'cnn-layers', ['network-params', 'parameter-counts', 'mi-theory'], 160, 'cnn/l7-counting-parameters',
    'A 3 by 3 convolution maps 64 channels to 128, with no biases. A depthwise separable version uses one 3 by 3 filter per input channel, then a 1 by 1 convolution from 64 to 128. How many times more weights does the standard layer have? Give two decimals.',
    round(std / sep, 2), 2,
    [('no-depthwise', round(std / (64 * 128), 2), 'You left out the depthwise filters, $64 \\times 9 = 576$ weights.'),
     ('inverse', round(sep / std, 2), 'You divided the other way. The standard layer has the larger count.')],
    'Compare $64 \\times 128 \\times 9$ with $64 \\times 9 + 64 \\times 128$.',
    'Count the two stages of the separable layer and add them.',
    f'The standard layer has $64 \\times 128 \\times 9 = 73{{,}}728$ weights. The separable one has $576 + 8{{,}}192 = 8{{,}}768$. The ratio is {F(std / sep, 2)}, close to 9 because the depthwise part is small.',
    label='Ratio', placeholder='two decimals'))

jm = (math.log2(5) + math.log2(1.25)) / 2
ml2.append(num_item(
    'ml2-mixed-confidence', 4, 'if-cross', ['cross-entropy', 'softmax-cross-entropy', 'mi-theory'], 160, 'info/l5-paying-for-the-wrong-model',
    'On half the tokens of a test text a model gives the true token probability 0.2, and on the other half 0.8. What is its mean loss in bits per token? Give four decimals.',
    round(jm, 4), 4,
    [('mean-prob', 1, 'You averaged the probabilities to 0.5 first. The loss averages the logs, and $-\\log_2$ is convex, so it is higher.'),
     ('nats', round(jm * math.log(2), 4), 'You used the natural log, which gives nats. Bits use base 2.')],
    'Average $-\\log_2 0.2$ and $-\\log_2 0.8$.',
    'Take the loss on each half, then average.',
    f'$-\\log_2 0.2 = {F(math.log2(5), 4)}$ and $-\\log_2 0.8 = {F(math.log2(1.25), 4)}$, so the mean is {F(jm, 4)} bits. The mean probability 0.5 would suggest 1 bit. The confident misses cost more than the confident hits save.',
    placeholder='four decimals'))

ml2.append(num_item(
    'ml2-sum-not-mean', 2, 'bp-backward', ['backprop-by-hand', 'mi-theory'], 90, 'backprop/l11-the-training-loop',
    'A training loop uses plain SGD and was tuned with the loss averaged over a batch of 64. A refactor sums the per-example losses instead and keeps the same learning rate. By what factor does each step\'s size change?',
    64, None,
    [('root', 8, 'You took the square root of 64. Summing 64 losses multiplies every gradient by 64 exactly.'),
     ('inverted', 1 / 64, 'You divided. A sum is 64 times the mean, so the steps grow.')],
    'The sum is 64 times the mean, and so is its gradient.',
    'Compare the sum of 64 terms with their mean.',
    'The gradient of a sum is the sum of the gradients, which is 64 times their mean. So every plain SGD step is 64 times larger at the same rate: divide the rate by 64, or average again. Adam would barely notice, since it divides the gradient by its own scale.',
    label='Factor', placeholder='a number', wtol={'abs': 0.0005}))

ml2.append(ch_item(
    'ml2-window-overlap', 4, 'mk-eval', ['vl-leakage', 'mi-theory'], 150, 'makemore/l10-train-dev-test',
    'You cut 2,000 documents into overlapping 512-token windows, shuffle all the windows, and put 10% aside as a test set. Test loss is far below the loss on a fresh batch of documents. Why?',
    [('a', 'Overlapping windows of one document land in both sets, so the test text was trained on.', None),
     ('b', 'Ten per cent is too small a test set to measure loss well, so the figure is noisy and could land either way.', 'You blamed the test size. A small set is noisy, not biased low.'),
     ('c', 'Shuffling changes the order of tokens inside each window.', 'You thought the shuffle reorders tokens. It moves whole windows only.'),
     ('d', 'The model underfits, so its loss on the test windows is lower than its loss on any fresh text.', 'You blamed underfitting. That raises loss on both sets.')],
    'The split must be made by document, before the windows are cut.',
    'Ask whether any test token also appeared in training.',
    'Windows overlap, so most of each test window also sits inside a training window. Split by document first, then cut windows. The fresh documents give the honest figure.'))

ml2.append(num_item(
    'ml2-grouped-cache', 3, 'gpt-hardware', ['gpt-hardware', 'flop-memory', 'mi-theory'], 120, 'gpt/l20-the-kv-cache',
    'A model with 32 attention heads holds a 6 GB key-value cache for one long request. A variant keeps 32 query heads but shares keys and values across groups, with 8 key-value heads. How many GB does its cache take? Give one decimal.',
    1.5, 1,
    [('inverted', 24, 'You multiplied by 4. Fewer key-value heads store fewer keys and values.'),
     ('halved', 3, 'You halved it. The cache shrinks by $32/8 = 4$.')],
    'The cache scales with the number of key-value heads: $6 \\times 8/32$.',
    'Only keys and values are cached; queries are not.',
    'The cache holds keys and values per key-value head, so it scales by $8/32 = 1/4$. That gives $6/4 = 1.5$ GB. The query heads do not enter.',
    label='GB', placeholder='one decimal'))

g_n = 1 + 0.9 * 0 + 0.81 * 2 + 0.729 * 4
ml2.append(num_item(
    'ml2-three-step-return', 3, 'rl-td', ['rl-td', 'bellman-backups', 'mi-theory'], 150, 'rl/l10-one-step-ahead',
    'From state $s_0$ an agent collects rewards 1, 0 and 2 over three steps and reaches $s_3$, where its value estimate is 4. With $\\gamma = 0.9$, what is the three-step return it uses as a target? Give three decimals.',
    round(g_n, 3), 3,
    [('no-bootstrap', round(1 + 0.81 * 2, 3), 'You stopped at the rewards. A three-step target adds $\\gamma^3 V(s_3)$.'),
     ('undiscounted', 7, 'You added everything at face value. Each later term carries a power of 0.9.')],
    'Discount each reward and the final value by its step.',
    'The value at $s_3$ is three steps away, so it carries $0.9^3$.',
    f'$1 + 0.9 \\times 0 + 0.81 \\times 2 + 0.729 \\times 4 = 1 + 1.62 + 2.916 = {F(g_n, 3)}$. One step would lean almost wholly on the estimate; the full episode would need no estimate at all.',
    placeholder='three decimals'))

ml2.append(ch_item(
    'ml2-probe-control', 4, 'ip-features', ['ip-features', 'mi-theory'], 150, 'interp/l9-more-features-than-dimensions',
    'A linear probe is a small classifier fitted to one layer\'s activations, so that a property can be read off them. One on layer 6 predicts each word\'s part of speech with accuracy 0.91. The same probe trained on a control task, where every word type gets a fixed random label, reaches 0.86. What is the fair reading?',
    [('a', 'Most of the 0.91 is the probe memorising word types, not the layer.', None),
     ('b', 'Layer 6 clearly encodes part of speech, since 0.91 is far above chance for a tagging task.', 'You read the accuracy alone. The control shows the probe gets 0.86 with no linguistic signal.'),
     ('c', 'The control task proves the layer holds random noise, so the probe result should be thrown out.', 'You read the control as a test of the layer. It measures what the probe can learn by itself.'),
     ('d', 'A larger probe would settle it by raising both scores.', 'You reached for capacity. A bigger probe memorises more and narrows the gap.')],
    'The gap of 0.05 over the control is the evidence, and it is small.',
    'Ask what the probe can reach on labels that mean nothing.',
    'A control task keeps the probe and the inputs but makes the labels meaningless. Selectivity is the gap, $0.91 - 0.86 = 0.05$. A small gap says the probe, not the layer, does most of the work.'))

ml2.append(bank_item(
    'ml2-llama-params', 3, 'mi-code', ['mi-code', 'parameter-counts'], 300, 'gpt/l13-counting-parameters',
    'Complete `llama_params`.',
    code_widget('def llama_params(vocab, d, n_layers, n_heads, n_kv_heads, d_ff, tied):\n    ...\n',
                [C.lp_tests[4], C.lp_tests[5]], C.lp_tests, C.LP_SOL,
                [(C.LP_FINAL, 1, 'Leaves out the final norm.'),
                 (C.LP_TIED, 2, 'Never adds an output head of its own, even when the head is not tied.'),
                 (C.LP_NORM, 3, 'Counts one norm per layer instead of two.'),
                 (C.LP_MHA, 4, 'Gives keys and values a full set of heads instead of n_kv_heads.'),
                 (C.LP_PLAIN, 5, 'Counts two matrices in the MLP instead of three.')], HOW_INT),
    dict(CODE_FB, generic='Not all tests pass yet. Try zero layers first, then one layer with no MLP.',
         byKey={'test-1': 'One more norm follows the last layer, with a gain for each of the d features.',
                'test-2': 'When tied is false the output head is a further vocab by d matrix.',
                'test-3': 'Each layer has two norms, one before attention and one before the MLP, with d gains each.',
                'test-4': 'Keys and values have n_kv_heads heads of size d // n_heads, not a full d.',
                'test-5': 'The gated MLP has three matrices of d by d_ff: gate, up and down.'}),
    'Per layer add attention, the MLP and two norms. Queries and the output projection are $d \\times d$ each, keys and values are $d \\times n_{kv}(d/n_h)$ each, the gated MLP is $3 d\\, d_{ff}$, and the norms are $2d$. Then add the token table, a final norm of $d$, and a $V \\times d$ head when it is not tied.',
    prose="`llama_params(vocab, d, n_layers, n_heads, n_kv_heads, d_ff, tied)` counts the parameters of a decoder with no biases anywhere. The token table is `vocab` by `d`. Each layer holds a query and an output matrix, both `d` by `d`, and a key and a value matrix, each `d` by `n_kv_heads * (d // n_heads)`, because several query heads can share one key-value head. It also holds a gated MLP of three `d` by `d_ff` matrices, and two RMS norms with `d` gains each. One more RMS norm follows the last layer. With `tied` true the output head reuses the token table; otherwise it is another `vocab` by `d` matrix. `llama_params(100, 8, 1, 2, 2, 16, True)` is 1464.",
    style='coding'))

write('bank/ml-2.json', {'id': 'ml-2', 'name': 'Machine learning interviews, set 2',
                         'description': 'Machine learning research interview questions: splitting heads, separable convolutions, mixed confidence, summed losses, leakage, shared key-value heads, multi-step returns and probe controls, with one short coding task.',
                         'items': ml2})

# ======================================================================= ml-3
ml3 = []

ml3.append(num_item(
    'ml3-inputs-from-count', 2, 'bp-networks', ['network-params', 'parameter-counts', 'mi-theory'], 90, 'backprop/l10-layers-and-networks',
    'A dense layer with biases has 80 outputs and 9,280 parameters. How many inputs does it take?',
    (9280 - 80) // 80, None,
    [('no-bias', 9280 // 80, 'You divided 9,280 by 80 without removing the 80 biases first.'),
     ('weights', 9280 - 80, 'You gave the number of weights. Divide them by the 80 outputs.')],
    'Remove the 80 biases, then divide by 80.',
    'The count is $80 n_{in} + 80$.',
    'Solve $80 n_{in} + 80 = 9{,}280$: $80 n_{in} = 9{,}200$, so $n_{in} = 115$. Counting backwards like this checks a printed model summary.',
    label='Inputs', placeholder='a whole number'))

ppl_b = 2 ** 1.75
ml3.append(num_item(
    'ml3-batch-perplexity', 4, 'if-cross', ['cross-entropy', 'softmax-cross-entropy', 'mi-theory'], 160, 'info/l7-perplexity',
    'A model gives four test tokens true-token probabilities 0.5, 0.25, 0.125 and 0.5. What is its perplexity on those four tokens? Give four decimals.',
    round(ppl_b, 4), 4,
    [('arith', round(1 / 0.34375, 4), 'You inverted the plain mean of the probabilities. Perplexity uses their geometric mean.'),
     ('mean-inverse', 4, 'You averaged $1/p$. Perplexity is 2 to the mean loss in bits.')],
    'The losses are 1, 2, 3 and 1 bits, with mean 1.75; perplexity is $2^{1.75}$.',
    'Turn each probability into a loss in bits first.',
    f'The losses are 1, 2, 3 and 1 bits, so the mean is 1.75 bits. Perplexity is $2^{{1.75}} = {F(ppl_b, 4)}$. That is the inverse of the geometric mean probability.',
    placeholder='four decimals'))

ml3.append(num_item(
    'ml3-ratio-gradient', 3, 'bp-chain', ['backprop-by-hand', 'mi-theory'], 120, 'backprop/l2-local-derivatives',
    'A normalised feature is $f = a/b$, with $a = 6$ and $b = 4$. What is $\\partial f / \\partial b$? Give three decimals.',
    -6 / 16, 3,
    [('no-sign', 6 / 16, 'You dropped the minus sign. A larger $b$ shrinks $f$.'),
     ('other-input', 1 / 4, 'You found $\\partial f/\\partial a = 1/b$. The question asks about $b$.')],
    'The local derivative of $a/b$ in $b$ is $-a/b^2$.',
    'Write $f = a b^{-1}$ and differentiate in $b$.',
    '$\\partial f/\\partial b = -a/b^2 = -6/16 = -0.375$. Raising $b$ by 0.01 lowers $f$ by about 0.00375. The gradient on $a$ is $1/b = 0.25$.',
    placeholder='three decimals'))

wv = (3, -4, 12)
n2 = sum(x * x for x in wv)
tot = 0.42 + 0.01 / 2 * n2
ml3.append(num_item(
    'ml3-penalised-loss', 3, 'nt-general', ['sl-regularise', 'mi-theory'], 120, 'nn-train/l9-weight-decay',
    'A model\'s data loss is 0.42. The objective adds $\\tfrac{\\lambda}{2}\\lVert \\mathbf{w} \\rVert^2$ with $\\lambda = 0.01$ and $\\mathbf{w} = (3, -4, 12)$. What is the full objective? Give three decimals.',
    round(tot, 3), 3,
    [('no-half', round(0.42 + 0.01 * n2, 3), 'You left out the half. The penalty is $\\tfrac{0.01}{2} \\times 169$.'),
     ('unsquared', round(0.42 + 0.01 / 2 * math.sqrt(n2), 3), 'You used the length 13, not its square. The penalty uses the squared norm, 169.')],
    'The penalty is $0.005 \\times 169$.',
    'Square and add the weights first.',
    f'$\\lVert \\mathbf{{w}} \\rVert^2 = 9 + 16 + 144 = 169$. The penalty is $0.005 \\times 169 = 0.845$, so the objective is {F(tot, 3)}. Its gradient on each weight is $\\lambda w$.',
    placeholder='three decimals'))

up = 1 - 0.2 ** 4
ml3.append(num_item(
    'ml3-upsample-leak', 4, 'llm-lookahead', ['vl-leakage', 'mi-theory'], 160, 'validation/l9-knows-the-answer',
    'To balance classes you copy rare-class rows until each appears 5 times in all, then split all rows at random, 80% to training and 20% to test. One copy of a rare-class row lands in test. What is the chance that at least one of its other 4 copies is in training? Give four decimals.',
    round(up, 4), 4,
    [('one-copy', 0.8, 'You checked one copy only. Any of the 4 copies in training leaks the row.'),
     ('all-copies', round(0.8 ** 4, 4), 'You asked for all 4 copies in training. One is enough.')],
    'The row is safe only if all 4 copies also land in test: $0.2^4$.',
    'Find the chance that no copy reaches training.',
    f'Each copy goes to test with chance 0.2, so all 4 do with chance $0.2^4 = 0.0016$. The leak chance is {F(up, 4)}. Split first, then copy rows inside the training set only.',
    placeholder='four decimals'))

ml3.append(num_item(
    'ml3-loss-floor', 4, 'gpt-scale', ['scaling-law', 'mi-theory'], 160, 'gpt/l15-power-laws',
    'Three models, each ten times larger than the last, reach losses 3.0, 2.5 and 2.25. Assume $L = E + A N^{-\\alpha}$, so the reducible part shrinks by the same factor each tenfold. What is the floor $E$?',
    2.0, 2,
    [('last', 2.25, 'You took the largest model\'s loss as the floor. The loss is still falling there.'),
     ('extend-drop', 1.75, 'You extended the first drop of 0.5. The drops shrink: 0.5, then 0.25.')],
    'Equal ratios give $(3 - E)/(2.5 - E) = (2.5 - E)/(2.25 - E)$.',
    'Write the reducible parts as $3 - E$, $2.5 - E$ and $2.25 - E$.',
    'Equal ratios give $(3 - E)(2.25 - E) = (2.5 - E)^2$, so $6.75 - 5.25E = 6.25 - 5E$ and $E = 2$. The reducible parts are then 1, 0.5 and 0.25, halving each tenfold. Without $E$ the log-log points would bend.',
    placeholder='a number', wtol={'abs': 0.005}))

ml3.append(ch_item(
    'ml3-shifted-rewards', 3, 'rl-mdp', ['rl-mdp', 'mi-theory'], 150, 'rl/l5-states-and-rewards',
    'A maze agent gets reward 0 each step and 10 at the exit, and episodes end at the exit. A colleague adds 1 to every step\'s reward, and another multiplies every reward by 3. Which change can alter the best policy?',
    [('a', 'Adding 1: a bonus for each step can make long wandering pay more than reaching the exit.', None),
     ('b', 'Multiplying by 3: larger rewards change which path is best.', 'You thought scale changes the ranking. Every return triples, so the order of policies stays.'),
     ('c', 'Neither: shifting and scaling rewards never change the policy, since the best path stays the best path.', 'You treated a shift like a scale. A shift changes returns by the episode length, which differs by policy.'),
     ('d', 'Both, because any change to rewards changes the values, and the policy follows the values.', 'You confused values with the policy. Values change under both, but scaling keeps their order.')],
    'A per-step shift pays by episode length, so policies with different lengths move by different amounts.',
    'Write each policy\'s return as a sum over its steps.',
    'Scaling by 3 multiplies every return by 3 and keeps their order. Adding 1 per step adds the episode length, which favours long episodes. So the shift can change the best policy and the scale cannot.'))

ml3.append(num_item(
    'ml3-ties-win-rate', 2, 'post-eval', ['post-eval', 'standard-error', 'mi-theory'], 90, 'post-train/l14-comparing-two-models',
    'Over 200 head-to-head comparisons a judge prefers model A 120 times, model B 60 times, and calls 20 a tie. Counting a tie as half a win, what is A\'s win rate?',
    (120 + 10) / 200, 2,
    [('ties-lost', 0.6, 'You counted ties as losses. Each tie is half a win for each side.'),
     ('ties-dropped', round(120 / 180, 4), 'You dropped the ties and divided by 180. The rule keeps all 200, with half a win each.')],
    'Half the 20 ties go to A: $(120 + 10)/200$.',
    'Give A 120 wins plus half of each tie.',
    '$(120 + 0.5 \\times 20)/200 = 130/200 = 0.65$. Dropping ties would give 0.6667 and counting them as losses 0.60. Say which rule you used, since each moves the headline.',
    placeholder='a decimal', wtol={'abs': 0.005}))

ml3.append(bank_item(
    'ml3-adaptive-ece', 4, 'mi-code', ['mi-code', 'calibration'], 420, 'stat-learning/l13-calibration',
    'Complete `adaptive_ece`.',
    code_widget('def adaptive_ece(conf, correct, n_bins):\n    ...\n',
                [C.ae_tests[0], C.ae_tests[1]], C.ae_tests, C.AE_SOL,
                [(C.AE_SIGN, 1, 'Drops the absolute value, so over- and underconfident runs cancel.'),
                 (C.AE_MAX, 2, 'Returns the largest run gap instead of the weighted sum.'),
                 (C.AE_WIDTH, 3, 'Cuts equal-width confidence bins instead of equal-count runs.'),
                 (C.AE_INPUT, 4, 'Cuts the runs in input order instead of sorting by confidence first.'),
                 (C.AE_FLOOR, 5, 'Gives every run n // n_bins predictions and the remainder to the last run.'),
                 (C.AE_UNW, 6, 'Averages the run gaps without weighting by run size.')], HOW_CLOSE),
    dict(CODE_FB, generic='Not all tests pass yet. Try confidences that are not in order, and a count that does not divide evenly.',
         byKey={'test-1': 'Take the absolute gap in each run: an overconfident run must not cancel an underconfident one.',
                'test-2': 'Calibration error adds the weighted gaps; it is not the largest gap.',
                'test-3': 'Cut the sorted list into runs of nearly equal count, not into equal-width confidence bins.',
                'test-4': 'Sort the indices by confidence first, then cut the sorted list into runs.',
                'test-5': 'Run j runs from position j * n // n_bins to (j + 1) * n // n_bins, so the sizes differ by at most one.',
                'test-6': 'Weight each run\'s gap by its share of the predictions.'}),
    'Sort the indices by confidence, then cut run $j$ from position $\\lfloor jn/k \\rfloor$ to $\\lfloor (j+1)n/k \\rfloor$ with whole-number division. In each run take the absolute gap between the share correct and the mean confidence. Weight each gap by the run\'s share of the predictions and add.',
    prose='Equal-count calibration error sorts the predictions by confidence and cuts the sorted list into runs of nearly equal size, so no bin is crowded or empty. `adaptive_ece(conf, correct, n_bins)` takes confidences, 0 or 1 outcomes and the number of runs, which never exceeds the number of predictions. Sort by confidence, keeping ties in input order. With `n` predictions, run `j` holds the sorted positions from `j * n // n_bins` up to but not including `(j + 1) * n // n_bins`, using whole-number division, so no rounding of floats decides who goes where. In each run take the absolute gap between the share correct and the mean confidence, weight it by the run\'s share of the predictions, and add. `adaptive_ece([0.9, 0.9, 0.9, 0.9], [1, 1, 1, 0], 2)` is 0.25.',
    style='coding'))

write('bank/ml-3.json', {'id': 'ml-3', 'name': 'Machine learning interviews, set 3',
                         'description': 'Machine learning research interview questions: counting back from a summary, perplexity, a ratio gradient, a penalised loss, copied rows, a loss floor, shifted rewards and ties. One short coding task.',
                         'items': ml3})

# ======================================================================= ml-4
ml4 = []

ml4.append(ch_item(
    'ml4-learning-curve', 3, 'nt-general', ['bias-variance', 'mi-theory'], 120, 'stat-learning/l3-bias-variance',
    'With 1,000 training rows a model has training error 0.10 and validation error 0.30. With 4,000 rows the validation error is 0.22 and the training error 0.13. What is the best next step?',
    [('a', 'Collect more data or regularise: the gap is closing as rows are added, a sign of variance.', None),
     ('b', 'Use a bigger model: the training error rose as rows were added, so the model is too small to fit them.', 'You read the small rise in training error as bias. It rises because more rows are harder to memorise.'),
     ('c', 'Stop: the validation error of 0.22 is now close to the noise floor, so more data cannot help much.', 'You assumed a floor of 0.22. Nothing here measures the noise, and the curve is still falling.'),
     ('d', 'Train longer on the 1,000 rows to lower the training error.', 'You chased training error. The gap to validation is the problem, and longer training widens it.')],
    'A wide gap that narrows with more data marks variance.',
    'Compare the gap between training and validation error at both sizes.',
    'The gap falls from 0.20 to 0.09 as rows grow fourfold, and validation error keeps falling. That is a high-variance model that data helps. Regularising attacks the same gap from the other side.'))

clip = 6 * 2.5 / 10
ml4.append(num_item(
    'ml4-clip-gradient', 3, 'nt-optim', ['optimisers', 'mi-theory'], 120, 'nn-train/l3-adam',
    'A gradient is $(6, -8, 0)$. Clipping by global norm rescales it to length 2.5 whenever its length is above 2.5. What is the first component after clipping?',
    clip, 2,
    [('elementwise', 2.5, 'You clipped each entry to 2.5 on its own. Norm clipping scales the whole vector, keeping its direction.'),
     ('unit', 0.6, 'You divided by the length but did not scale back up to 2.5.')],
    'Scale the vector by $2.5/10$.',
    'Find the length first: $\\sqrt{36 + 64}$.',
    'The length is 10, so every entry is scaled by $2.5/10 = 0.25$. The first becomes $6 \\times 0.25 = 1.5$. The direction is kept, unlike clipping each entry.',
    placeholder='a number', wtol={'abs': 0.005}))

ctx = 0.2 * 4 + 0.8 * 2
ml4.append(num_item(
    'ml4-longer-context', 4, 'gpt-scale', ['sqn-attend', 'attention-arithmetic', 'mi-theory'], 160, 'gpt/l14-counting-compute',
    'At a context of 2,048 tokens, the attention scores and their weighted sums take 20% of a forward pass on one sequence; everything else costs the same per token. You double the context to 4,096 tokens. By what factor does the compute per sequence grow?',
    round(ctx, 6), 1,
    [('all-linear', 2, 'You scaled everything with the length. The attention part grows with its square.'),
     ('all-quadratic', 4, 'You scaled everything with the square. Only the 20% of attention does.')],
    'The 20% grows fourfold and the 80% twofold.',
    'Split the compute into the part that grows with the length and the part that grows with its square.',
    'Doubling the length multiplies the attention part by 4 and the rest by 2. So $0.2 \\times 4 + 0.8 \\times 2 = 0.8 + 1.6 = 2.4$. At long contexts the quadratic part takes over.',
    label='Factor', placeholder='one decimal'))

tok = 64 * 8 * 4 * 2048 / 1e6
ml4.append(num_item(
    'ml4-tokens-per-step', 3, 'gpt-hardware', ['gpt-hardware', 'flop-memory', 'mi-theory'], 120, 'gpt/l16-a-fixed-budget',
    'Training runs on 64 GPUs. Each GPU takes micro-batches of 8 sequences of 2,048 tokens and accumulates gradients over 4 micro-batches before every optimiser step. How many million tokens does one optimiser step see? Give two decimals.',
    round(tok, 2), 2,
    [('no-accum', round(tok / 4, 2), 'You left out the 4 accumulated micro-batches. Each step sums all of them.'),
     ('no-gpus', round(tok / 64, 2), 'You counted one GPU. Data parallelism averages the gradients of all 64.')],
    'Multiply GPUs, sequences, accumulation steps and tokens per sequence.',
    'A step sees every micro-batch of every GPU since the last step.',
    f'$64 \\times 8 \\times 4 \\times 2{{,}}048 = 4{{,}}194{{,}}304$ tokens, or {F(tok, 2)} million. Accumulation lets a small GPU reach a large batch at the cost of more passes per step.',
    label='Million tokens', placeholder='two decimals'))

dmul = 2 ** (1 / 0.3)
ml4.append(num_item(
    'ml4-halve-data-term', 3, 'gpt-scale', ['scaling-law', 'mi-theory'], 150, 'gpt/l15-power-laws',
    'A fit says the data part of the loss scales as $D^{-0.3}$ in the number of training tokens $D$. By what factor must $D$ grow to halve that part? Give two decimals.',
    round(dmul, 2), 2,
    [('wrong-way', round(2 ** 0.3, 2), 'You raised 2 to the power 0.3. Solve $k^{-0.3} = 1/2$, which gives $k = 2^{1/0.3}$.'),
     ('reciprocal', round(1 / 0.3, 2), 'You took $1/0.3$. That is the exponent, not the factor.')],
    'Solve $k^{-0.3} = 0.5$: $k = 2^{1/0.3}$.',
    'Write the factor as $k$ and set $k^{-0.3} = 1/2$.',
    f'$k = 2^{{1/0.3}} = 2^{{3.333}} = {F(dmul, 2)}$. So about ten times the data halves the data term. A small exponent makes each halving expensive.',
    label='Factor', placeholder='two decimals'))

ml4.append(num_item(
    'ml4-steering-size', 3, 'ip-stream', ['ip-stream', 'mi-theory'], 150, 'interp/l3-direct-logit-attribution',
    'The model prefers token B to token A by 2.0 logits. You add $\\alpha \\mathbf{v}$ to the final residual stream, where $\\mathbf{v}$ has dot product 0.75 with A\'s unembedding row and 0.5 with B\'s. Ignoring the final layer norm, what is the smallest $\\alpha$ that makes A and B tie?',
    8.0, 2,
    [('only-a', round(2 / 0.75, 4), 'You used A\'s row alone. The gap moves by the difference, $0.75 - 0.5$, per unit of $\\alpha$.'),
     ('multiplied', 0.5, 'You multiplied the gap by 0.25. Divide the gap by the shift per unit instead.')],
    'Each unit of $\\alpha$ closes the gap by $0.75 - 0.5 = 0.25$.',
    'Find how much one unit of $\\alpha$ moves logit A minus logit B.',
    'Logit A minus logit B moves by $\\alpha(0.75 - 0.5) = 0.25\\alpha$. Closing a gap of 2.0 needs $\\alpha = 2.0/0.25 = 8$. With a final layer norm the effect would be scaled down.',
    placeholder='a number', wtol={'abs': 0.005}))

se_s = math.sqrt(100 * 0.09 + 100 * 0.25) / 200
ml4.append(num_item(
    'ml4-sampling-noise', 4, 'post-eval', ['post-eval', 'standard-error', 'mi-theory'], 200, 'post-train/l13-error-bars',
    'A fixed set of 200 questions is answered once each at a nonzero temperature. On 100 questions the model is right with chance 0.9 per answer, on the other 100 with chance 0.5. What is the standard error of one run\'s accuracy from the sampling alone? Give four decimals.',
    round(se_s, 4), 4,
    [('pooled', round(math.sqrt(0.7 * 0.3 / 200), 4), 'You treated every answer as a coin with chance 0.7. Per-question chances differ, and their variances $p(1 - p)$ add.'),
     ('no-root', round(34 / 200 ** 2, 5), 'You stopped at the variance. Take its square root.')],
    'Add $p(1 - p)$ over the questions, take the root, divide by 200.',
    'Each answer is a coin with its own chance; the variances add.',
    f'The variance of the count right is $100 \\times 0.09 + 100 \\times 0.25 = 34$. The standard error of the accuracy is $\\sqrt{{34}}/200 = {F(se_s, 4)}$. Treating all answers alike at 0.7 overstates it.',
    placeholder='four decimals', wtol={'abs': 0.0005}))

ml4.append(num_item(
    'ml4-scaled-rate', 2, 'nt-optim', ['optimisers', 'mi-theory'], 90, 'nn-train/l1-noisy-steps',
    'A run uses a learning rate of $3 \\times 10^{-4}$ at a batch of 256. You move to a batch of 2,048 and follow the linear scaling rule. What learning rate do you use, in units of $10^{-3}$? Give one decimal.',
    2.4, 1,
    [('square-root', round(0.3 * math.sqrt(8), 2), 'You scaled by $\\sqrt 8$. The linear rule scales by the batch ratio itself, 8.'),
     ('same', 0.3, 'You kept the rate. The linear rule scales it with the batch.')],
    'The batch grows 8 times, and so does the rate.',
    'Find the batch ratio, $2048/256$.',
    'The batch grows by $2048/256 = 8$, so the rate becomes $8 \\times 3 \\times 10^{-4} = 2.4 \\times 10^{-3}$. Larger batches average away more noise, so a larger step is safe, up to a point.',
    label='Units of $10^{-3}$', placeholder='one decimal', wtol={'abs': 0.005}))

ml4.append(bank_item(
    'ml4-gae', 3, 'mi-code', ['mi-code', 'bellman-backups'], 360, 'rl/l15-baselines',
    'Complete `gae`.',
    code_widget('def gae(rewards, values, dones, last_value, gamma, lam):\n    ...\n',
                [C.ga_tests[0], C.ga_tests[3]], C.ga_tests, C.GA_SOL,
                [(C.GA_NOBOOT, 1, 'Starts the lookahead at 0 instead of last_value.'),
                 (C.GA_NOLAM, 2, 'Returns the one-step error with no advantage carried back.'),
                 (C.GA_NOGAMMA, 3, 'Carries the advantage back with lam alone, leaving gamma out.'),
                 (C.GA_NODONE, 4, 'Ignores episode ends, so value and advantage leak across them.')], HOW_CLOSE),
    dict(CODE_FB, generic='Not all tests pass yet. Try one step with a non-zero last_value, then a rollout with an episode end in the middle.',
         byKey={'test-1': 'The final step looks ahead to the value of the state after it: start from last_value.',
                'test-2': 'Carry the advantage back with a factor of gamma times lam, so that with both at 1 every later error is summed.',
                'test-3': 'The carried factor is gamma times lam: leaving gamma out makes later errors count for too much.',
                'test-4': 'At an episode end nothing follows: use 0 for the next value and carry no advantage back across it.'}),
    'Walk the steps backwards, carrying $A \\leftarrow \\delta + \\gamma\\lambda(1 - d)A$ and counting the next value only when the episode goes on. Each step costs a few operations, so the rollout is linear. At $\\lambda = 0$ the result is the one-step error, and at $\\lambda = 1$ it is the discounted return minus the baseline.',
    prose='An advantage says how much better an action did than the value estimate expected. The generalised advantage estimate blends one-step errors, $\\delta_t = r_t + \\gamma V(s_{t+1}) - V(s_t)$, by $A_t = \\delta_t + \\gamma\\lambda A_{t+1}$. `gae(rewards, values, dones, last_value, gamma, lam)` returns $A_t$ for every step of a rollout that may hold several episodes, as floats. `values[t]` is $V(s_t)$, and `last_value` is $V$ of the state after the final step. `dones[t]` is 1 when an episode ended at step `t`: nothing follows it, so $V(s_{t+1})$ counts as 0 and no advantage is carried back across it. `gae([1.0], [0.5], [0], 2.0, 0.9, 0.95)` is `[2.3]`.',
    style='coding'))

write('bank/ml-4.json', {'id': 'ml-4', 'name': 'Machine learning interviews, set 4',
                         'description': 'Machine learning research interview questions: a learning curve, norm clipping, longer contexts, tokens per step, a data term, steering, sampling noise and the learning rate. One short coding task.',
                         'items': ml4})
