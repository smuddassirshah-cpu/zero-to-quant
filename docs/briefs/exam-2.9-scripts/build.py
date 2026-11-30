"""Build app/content/exams/topic-2.9.json (topic 2.9, Language models: gpt L1 to L5, post-train L1 to L4, llm-apps L1 to L3).

Route A for every key: plain floats and closed forms here, and the two code solutions run in CPython to write their
expects. check_numbers.py recomputes every value by a second route (exact Fractions where the data allow, a BPE trainer
written there, the shipped gpt_ops_l2, gpt_ops_l3, gpt_ops_l5 and post_ops modules, a bf16 rounding by bits, numpy fits)
and asserts it at its path in the written file.
Run from anywhere: python3 docs/briefs/exam-2.9-scripts/build.py
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
OUT = os.path.join(APP, 'content', 'exams', 'topic-2.9.json')
DATA = os.path.join(APP, 'content', 'data', 'ai')
LN2 = math.log(2)


def r(x, n=6):
    return round(float(x), n)


def sig(z):
    return 1 / (1 + math.exp(-z))


def tc(n):
    """A whole number with thousands commas for inside maths: 4{,}294{,}967{,}296."""
    return f"{n:,}".replace(",", "{,}")


def fb(correct, generic, by_key=None):
    d = {"correct": correct, "generic": generic}
    if by_key:
        d["byKey"] = by_key
    return d


def num(answer, tol, wrong=(), label="Answer"):
    w = {"kind": "numeric", "answer": answer, "tol": {"abs": tol}, "placeholder": "a number", "label": label}
    if wrong:
        w["wrong"] = [{"id": i, "value": v, "tol": {"abs": t}} for i, v, t in wrong]
    return w


def choice(options):
    return {"kind": "choice", "layout": "stack", "options": options}


def opt(id, text, why=None, correct=False):
    o = {"id": id, "text": text}
    if correct:
        o["correct"] = True
    if why:
        o["why"] = why
    return o


def item(id, d, skills, tags, pace, title, prose, question, widget, feedback, explain):
    it = {"id": id, "difficulty": d, "skills": skills, "tags": tags, "pace": pace, "title": title}
    if prose:
        it["prose"] = prose
    it.update({"question": question, "widget": widget, "feedback": feedback, "explain": {"text": explain}})
    return it


def parts(id, d, skills, tags, pace, title, prose, question, ps, explain):
    return {"id": id, "difficulty": d, "skills": skills, "tags": tags, "pace": pace, "title": title,
            "prose": prose, "question": question,
            "parts": [{"question": q, "widget": w, "feedback": f} for q, w, f in ps],
            "explain": {"text": explain}}


items = []

# ================================================================ difficulty 2
# 1 (gpt l1): UTF-8 bytes of a label
lab1 = 'Łódź €4'
nb1 = len(lab1.encode('utf-8'))
items.append(item(
    "e-utf8-label", 2, ["gpt-token"], ["utf8-bytes"], 60, "A label with accents",
    "A settlement file stores the label `Łódź €4`. Its characters have code points 321, 243, 100, 378, 32, 8,364 and 52.",
    "How many bytes does the label take in UTF-8?",
    num(nb1, 0, [("chars", len(lab1), 0), ("euro2", nb1 - 1, 0), ("three", nb1 + 3, 0)], label="Bytes"),
    fb("Ł, ó and ź are below 2,048, so 2 bytes each; € is 8,364, so 3; `d`, the space and `4` take 1 each: "
       "$6 + 3 + 3 = 12$.",
       "Give each code point its byte count: below 128 one byte, below 2,048 two, below 65,536 three.",
       {"chars": "7 counts the characters. The accented letters and the euro sign take more than one byte each.",
        "euro2": "The euro sign, 8,364, is at least 2,048, so UTF-8 spends 3 bytes on it.",
        "three": "Ł, ó and ź are below 2,048, so they need only 2 bytes each."}),
    "UTF-8 spends 1 byte below 128, 2 below 2,048 and 3 below 65,536. The label is 7 characters but 12 bytes, and a "
    "byte-level tokeniser reads the 12."))

# 2 (gpt l20): a KV cache for a batch
L2_, d2_, T2_, b2_, B2_ = 28, 3072, 8192, 2, 4
kv2 = 2 * L2_ * d2_ * T2_ * b2_ * B2_
gib2 = kv2 / 2 ** 30
items.append(item(
    "e-kv-batch", 2, ["gpt-hardware"], ["kv-cache"], 75, "A cache for a batch",
    "A model has 28 layers of width 3,072. It serves 4 sequences of 8,192 tokens at once and keeps its keys and values "
    "in bf16, 2 bytes a number.",
    "How many GiB does its KV cache take? (1 GiB is $2^{30}$ bytes.)",
    num(r(gib2, 4), 0.01, [("nokv", r(gib2 / 2, 4), 0.01), ("nobatch", r(gib2 / 4, 4), 0.01),
                           ("gb", r(kv2 / 1e9, 4), 0.01), ("fp32", r(gib2 * 2, 4), 0.01)], label="GiB"),
    fb("$2 \\times 28 \\times 3{,}072 \\times 8{,}192 \\times 2 \\times 4 = 11{,}274{,}289{,}152$ bytes, which is 10.5 GiB.",
       "Each layer keeps a key and a value of width $d$ for every token of every sequence.",
       {"nokv": "That counts the keys only. Each layer also caches a value of the same size, so double it.",
        "nobatch": "That is one sequence; the batch holds 4.",
        "gb": "You divided by $10^9$. A GiB is $2^{30} = 1{,}073{,}741{,}824$ bytes.",
        "fp32": "bf16 stores each number in 2 bytes, not 4."}),
    "The cache grows with layers, width, context and batch alike: $2LdTbB$ bytes. At 8,192 tokens a batch of 4 already "
    "needs 10.5 GiB beside the weights."))

# 3 (llm-apps l5): the clean share with a buffer
n3, cut3, buf3 = 2268, 1701, 63
clean3 = n3 - cut3 - buf3
items.append(item(
    "e-clean-share", 2, ["llm-lookahead"], ["clean-window"], 75, "How much is clean",
    "A text-signal backtest covers 2,268 trading days. The scoring model's training cut-off falls after day 1,701, and "
    "the desk skips a buffer of 63 trading days after it.",
    "What share of the backtest is in the clean window? Give 4 decimal places.",
    num(r(clean3 / n3, 4), 0.0005, [("nobuf", r((n3 - cut3) / n3, 4), 0.0005), ("before", r(cut3 / n3, 4), 0.0005)],
        label="Share"),
    fb("$2{,}268 - 1{,}701 - 63 = 504$ clean days, and $504/2{,}268 = 0.2222$.",
       "Take off the days up to the cut-off and the buffer after it, then divide by all the days.",
       {"nobuf": "That is the share after the cut-off. The 63 buffer days come off too.",
        "before": "0.75 is the share up to the cut-off, where the model may remember what happened."}),
    "Only days after the cut-off and its buffer test the model's reading rather than its memory. Here that is 0.2222 of "
    "the backtest: 2 years of 9, at 252 trading days a year."))

# 4 (llm-apps l6): a half-life weight
h4, a4 = 2, 2.5
w4 = 0.5 ** (a4 / h4)
items.append(item(
    "e-half-life", 2, ["llm-features"], ["decayed-feature"], 60, "An older note",
    "A daily text feature weights each note known at the close by $0.5^{a/h}$, where $a$ is the note's age in days and "
    "$h$ the half-life. The half-life is 2 days.",
    "What weight does a note 2.5 days old get? Give 4 decimal places.",
    num(r(w4, 4), 0.0005, [("exp", r(math.exp(-a4 / h4), 4), 0.0005), ("inv", r(0.5 ** (h4 / a4), 4), 0.0005)],
        label="Weight"),
    fb("$0.5^{2.5/2} = 0.5^{1.25} = 0.4204$: a little under the half it would keep at exactly 2 days.",
       "Divide the age by the half-life and raise 0.5 to that power.",
       {"exp": "That uses $e^{-a/h}$. The half-life rule is $0.5^{a/h}$, so the weight halves every $h$ days.",
        "inv": "Divide the age by the half-life, $2.5/2 = 1.25$, not the other way round."}),
    "The weight halves every 2 days, so a note 2.5 days old keeps 0.4204 of a fresh note's say. A note published after "
    "the close gets no weight until the next close."))

# 5 (post-train l2): new ids for a chat template
d5_, k5 = 40, 3
per5 = d5_ + d5_ + 1
items.append(item(
    "e-new-ids", 2, ["post-sft"], ["chat-template"], 60, "Room for chat markers",
    "A character model of width 40 has an untied head with a bias. A chat template adds 3 special ids: a user marker, "
    "an assistant marker and an end marker.",
    "How many numbers does the model gain?",
    num(k5 * per5, 0, [("tied", k5 * d5_, 0), ("nobias", k5 * 2 * d5_, 0), ("one", per5, 0)], label="Numbers"),
    fb("Each id needs a row of `wte` (40), a column of `head_w` (40) and an entry of `head_b` (1): 81 each, 243 for 3.",
       "Ask what each new id needs in the embedding table and in the head.",
       {"tied": "120 adds only the embedding rows. An untied head needs its own column and bias for each new id too.",
        "nobias": "The head has a bias, so each new id adds one more number.",
        "one": "81 is one id; the template adds 3."}),
    "A new id must be read, through a row of the embedding, and written, through a column and a bias of the head. The "
    "trained numbers stay; only these 243 start fresh."))

# 6 (post-train l5, l6): Bradley-Terry from two scores
ra6, rb6 = 0.4, -0.9
p6 = sig(ra6 - rb6)
items.append(item(
    "e-bt-chance", 2, ["post-pref"], ["bradley-terry"], 60, "A preference from two scores",
    "A reward model scores answer A at 0.4 and answer B at $-0.9$.",
    "Under Bradley-Terry, what is the chance a rater prefers A? Give 4 decimal places.",
    num(r(p6, 4), 0.0005, [("flip", r(1 - p6, 4), 0.0005), ("odds", r(math.exp(ra6 - rb6), 4), 0.0005),
                           ("gap", r(ra6 - rb6, 4), 0.0005)], label="Chance"),
    fb("The gap is $0.4 - (-0.9) = 1.3$, and $\\sigma(1.3) = 1/(1 + e^{-1.3}) = 0.7858$.",
       "Bradley-Terry passes the score gap through the sigmoid.",
       {"flip": "That is the chance of B: the gap is A's score minus B's.",
        "odds": "3.6693 is $e^{1.3}$, the odds. The chance is $e^{1.3}/(1 + e^{1.3})$.",
        "gap": "1.3 is the score gap. Pass it through the sigmoid to get a chance."}),
    "Bradley-Terry reads only the gap between two scores. Adding the same number to both leaves the chance at 0.7858."))

# ================================================================ difficulty 3
# 7 (gpt l2): BPE on tick ticket tickets
items.append(parts(
    "e-bpe-ticket", 3, ["gpt-token"], ["bpe-merges"], 150, "Merges on ticket",
    "Train our byte-pair encoding on `tick ticket tickets`, 19 bytes. Count every position where a pair starts, merge "
    "the most frequent pair everywhere, and on a tie merge the pair that occurs first in the sequence.",
    "Run the training by hand.",
    [("Which pair is merged first?",
      choice([opt("ti", "`t` then `i`", correct=True),
              opt("ic", "`i` then `c`", "It ties with `t i` at 3, but `t i` occurs first."),
              opt("ck", "`c` then `k`", "It ties with `t i` at 3, but `t i` occurs first."),
              opt("ke", "`k` then `e`", "It occurs twice; `t i`, `i c` and `c k` occur 3 times each.")]),
      fb("`t i`, `i c` and `c k` each occur 3 times, and `t i` comes first in the text.",
         "Count each pair of neighbours, then apply the tie rule.")),
     ("How many tokens is the text after five merges?",
      num(6, 0, [("four", 8, 0), ("six", 4, 0)], label="Tokens"),
      fb("The merges are `ti`, `tic`, `tick`, space-`tick` and space-`ticke`. That leaves `tick`, space-`ticke`, `t`, "
         "space-`ticke`, `t`, `s`: 6 tokens.",
         "After each merge, count the pairs again on the new sequence.",
         {"four": "8 is after four merges. The fifth joins space-`tick` and `e`, which stand together twice.",
          "six": "4 is after six merges. Stop at five."}))],
    "Three pairs tie at the start, and the rule picks the one that comes first. After five merges each space-`ticket` is "
    "two tokens, space-`ticke` and `t`; a sixth merge would join those too."))

# 8 (gpt l3): bits per byte back to nats per token
bpb8, b8 = 1.15, 4.0
L8 = bpb8 * b8 * LN2
items.append(item(
    "e-bpb-back", 3, ["gpt-token"], ["bits-per-byte"], 100, "Back to nats per token",
    "A report gives a model's loss as 1.15 bits per byte on a set of filings. On those filings its tokeniser averages "
    "4.0 bytes per token.",
    "What loss in nats per token does the model score there? Give 4 decimal places.",
    num(r(L8, 4), 0.0005, [("noln", r(bpb8 * b8, 4), 0.0005), ("log2", r(bpb8 * b8 / LN2, 4), 0.0005),
                           ("perbyte", r(bpb8 * LN2, 4), 0.0005), ("divb", r(bpb8 * LN2 / b8, 4), 0.0005)],
        label="Nats per token"),
    fb("Bits per byte is $L/(b \\ln 2)$, so $L = 1.15 \\times 4.0 \\times \\ln 2 = 3.1885$ nats per token.",
       "Undo both steps of the conversion: the division by the bytes per token and the division by $\\ln 2$.",
       {"noln": "4.6 is in bits per token. Multiply by $\\ln 2$ to turn bits into nats.",
        "log2": "To go from bits to nats multiply by $\\ln 2$; dividing goes the other way.",
        "perbyte": "0.7971 is nats per byte. Each token covers 4.0 bytes, so multiply by 4.0.",
        "divb": "Multiply by the bytes per token: a token's loss covers all its bytes."}),
    "Bits per byte compares models whose tokenisers differ; nats per token does not. With 4.0 bytes a token, the same "
    "predictions read as 3.1885 nats per token."))

# 9 (gpt l5): a three-block parameter count
V9, T9, d9, L9, m9 = 72, 64, 24, 3, 96
blk9 = 4 * d9 * d9 + 2 * d9 * m9 + 9 * d9 + m9
N9 = V9 * d9 + T9 * d9 + L9 * blk9 + 2 * d9 + d9 * V9 + V9
items.append(item(
    "e-desk-count", 3, ["gpt-forward"], ["param-count"], 120, "Counting a three-block model",
    "A character model for trade confirmations has vocabulary 72, context 64, width 24, 3 blocks and MLP 96. It follows "
    "the course's convention: biases on every linear layer, layer norms with a gain and a bias, and an untied head with "
    "a bias.",
    "How many parameters does it have?",
    num(N9, 0, [("oneblock", N9 - 2 * blk9, 0), ("tied", N9 - d9 * V9 - V9, 0), ("rule", 12 * L9 * d9 * d9, 0)],
        label="Parameters"),
    fb("Each block holds $4d^2 + 2dm + 9d + m = 2{,}304 + 4{,}608 + 216 + 96 = 7{,}224$. With $Vd + Td = 3{,}264$, three "
       "blocks, $2d = 48$ for `lnf` and the head's $dV + V = 1{,}800$, the total is 26,784.",
       "Add the embeddings, every block, the final norm and the head.",
       {"oneblock": "That counts one block. Each of the 3 blocks has its own 7,224 numbers.",
        "tied": "The head here is untied, with its own $24 \\times 72$ weights and 72 biases.",
        "rule": "$12Ld^2$ leaves out the embeddings, the head, the biases and the norms, which matter at this size."}),
    "At width 24 the vocabulary tables are a large share: 5,064 of the 26,784 numbers sit in `wte`, `wpe` and the head. "
    "The $12Ld^2$ rule holds only once the blocks dominate."))

# 10 (gpt l8): top-k with temperature
z10, tau10 = [2.0, 1.2, 0.4, -1.0], 0.5
zz10 = sorted([z / tau10 for z in z10], reverse=True)[:2]
p10 = math.exp(zz10[0]) / sum(math.exp(z) for z in zz10)
all10 = math.exp(z10[0] / tau10) / sum(math.exp(z / tau10) for z in z10)
items.append(item(
    "e-topk-temp", 3, ["gpt-forward"], ["sampling"], 100, "Top two at a low temperature",
    "A sampler sees four logits, 2.0, 1.2, 0.4 and $-1.0$. It divides them by the temperature $\\tau = 0.5$, keeps the "
    "2 largest and takes the softmax.",
    "What chance does it give the first character? Give 4 decimal places.",
    num(r(p10, 4), 0.0005, [("nok", r(all10, 4), 0.0005), ("notau", r(sig(z10[0] - z10[1]), 4), 0.0005),
                            ("times", r(sig((z10[0] - z10[1]) * tau10), 4), 0.0005)], label="Chance"),
    fb("Divided by 0.5 the top two are 4.0 and 2.4. Their softmax gives $1/(1 + e^{-1.6}) = 0.8320$.",
       "Divide by $\\tau$, drop all but the 2 largest, then take the softmax of what is left.",
       {"nok": "That is the softmax over all four. Top-$k$ with $k = 2$ sets the other two to $-\\infty$ first.",
        "notau": "That leaves out the temperature. Dividing by 0.5 doubles the gap between the top two.",
        "times": "You multiplied by $\\tau$. The logits are divided by it, so a temperature below 1 widens the gaps."}),
    "A temperature below 1 stretches the gaps between logits, and top-$k$ cuts the tail. Both push the sampler towards "
    "the likeliest character, here to 0.8320."))

# 11 (gpt l10): the relative error of a gradient check
ga11 = np.array([0.25, -0.5, 1.0])
gn11 = np.array([0.2501, -0.4998, 1.0003])
diff11 = float(np.linalg.norm(ga11 - gn11))
rel11 = diff11 / (float(np.linalg.norm(ga11)) + float(np.linalg.norm(gn11)))
items.append(item(
    "e-grad-rel", 3, ["gpt-train"], ["gradient-check"], 120, "Two gradients compared",
    "Backprop gives $(0.25, -0.5, 1.0)$ for three weights, and central differences give $(0.2501, -0.4998, 1.0003)$. "
    "The course compares them by $\\lVert g_a - g_n\\rVert / (\\lVert g_a\\rVert + \\lVert g_n\\rVert)$.",
    "What is the relative error, in units of $10^{-4}$? Give 3 decimal places.",
    num(r(rel11 * 1e4, 3), 0.002, [("noden", r(diff11 * 1e4, 3), 0.002),
                                   ("one", r(diff11 / float(np.linalg.norm(ga11)) * 1e4, 3), 0.002)],
        label="Relative error"),
    fb(f"The difference is $(-0.0001, -0.0002, -0.0003)$, of length $\\sqrt{{14}} \\times 10^{{-4}} = 3.742 \\times 10^{{-4}}$. "
       f"The two lengths add to {r(np.linalg.norm(ga11) + np.linalg.norm(gn11), 4)}, so the error is "
       f"${r(rel11 * 1e4, 3)} \\times 10^{{-4}}$.",
       "Take the length of the difference, then divide by the sum of the two lengths.",
       {"noden": "That is the length of the difference alone. Divide by the sum of the two gradients' lengths.",
        "one": "Divide by the sum of both lengths, $\\lVert g_a\\rVert + \\lVert g_n\\rVert$, not by one of them."}),
    f"The course's float64 bar is $10^{{-6}}$, and ${r(rel11 * 1e4, 3)} \\times 10^{{-4}}$ is far above it, so this backward "
    "pass needs a closer look. The relative form does not care how large the gradient is."))

# 12 (gpt l14): days for a run
N12, D12, g12, peak12, u12 = 13e9, 260e9, 256, 312e12, 0.4
C12 = 6 * N12 * D12
rate12 = g12 * peak12 * u12
s12 = C12 / rate12
items.append(item(
    "e-run-days", 3, ["gpt-scale"], ["training-compute"], 100, "A run on a cluster",
    "A 13-billion-parameter model is trained on 260 billion tokens. The cluster has 256 GPUs of 312 TFLOP/s peak and runs "
    "at 40% utilisation.",
    "How many days does training take, by $C \\approx 6ND$? Give 1 decimal place.",
    num(r(s12 / 86400, 1), 0.05, [("twond", r(s12 / 3 / 86400, 1), 0.05), ("noutil", r(s12 * u12 / 86400, 1), 0.05),
                                  ("hours", r(s12 / 3600, 1), 0.05)], label="Days"),
    fb(f"$C = 6 \\times 1.3 \\times 10^{{10}} \\times 2.6 \\times 10^{{11}} = 2.028 \\times 10^{{22}}$ FLOPs. The cluster "
       f"achieves $256 \\times 312 \\times 10^{{12}} \\times 0.4 = 3.195 \\times 10^{{16}}$ a second, so "
       f"{round(s12):,} s, or {r(s12 / 86400, 1)} days.",
       "Compute $6ND$, then divide by the rate the cluster really achieves.",
       {"twond": "$2ND$ is the forward pass alone. Training adds the backward pass, about $4ND$ more.",
        "noutil": "That assumes the peak rate. At 40% utilisation the cluster does 0.4 of it.",
        "hours": "That is in hours. Divide by 24 for days."}),
    f"Training costs about $6N$ FLOPs a token: $2N$ forward and $4N$ backward. Utilisation turns the peak into the real "
    f"rate, and the run takes {r(s12 / 86400, 1)} days."))

# 14 (gpt l17): intensity and time of a batched product
m14, k14, n14 = 32, 8192, 8192
F14 = 2 * m14 * k14 * n14
B14 = 2 * (m14 * k14 + k14 * n14 + m14 * n14)
I14 = F14 / B14
peak14, bw14 = 990e12, 3.35e12
t14 = max(F14 / peak14, B14 / bw14)
items.append(parts(
    "e-intensity-time", 3, ["gpt-hardware"], ["roofline"], 150, "A batch through one layer",
    "A server multiplies a batch of 32 token vectors, a 32 by 8,192 bf16 matrix, by one 8,192 by 8,192 bf16 weight "
    "matrix. It reads both inputs and writes the 32 by 8,192 output, 2 bytes a number.",
    "Place the product on the roof.",
    [("What is the arithmetic intensity, in FLOPs per byte? Give 1 decimal place.",
      num(r(I14, 1), 0.05, [("noout", r(F14 / (2 * (m14 * k14 + k14 * n14)), 1), 0.04), ("mul", r(I14 / 2, 1), 0.05)],
          label="FLOPs per byte"),
      fb(f"$2 \\times 32 \\times 8{{,}}192^2 = {tc(F14)}$ FLOPs over {B14:,} bytes moved gives {r(I14, 1)}.",
         "Count $2mkn$ FLOPs and every number read or written, at 2 bytes each.",
         {"noout": "That leaves out the 32 by 8,192 output, which is written back too.",
          "mul": "Each multiply comes with an add: a product of these sizes does $2mkn$ FLOPs."})),
     ("The chip peaks at 990 TFLOP/s and reads 3.35 TB/s. Using the FLOPs and bytes above, at least how many microseconds "
      "does the product take? Give 1 decimal place.",
      num(r(t14 * 1e6, 1), 0.05, [("compute", r(F14 / peak14 * 1e6, 1), 0.05),
                                  ("sum", r((F14 / peak14 + B14 / bw14) * 1e6, 1), 0.05)], label="Microseconds"),
      fb(f"Reading {B14:,} bytes at $3.35 \\times 10^{{12}}$ a second takes {r(B14 / bw14 * 1e6, 1)} µs; the arithmetic "
         f"alone would take {r(F14 / peak14 * 1e6, 1)} µs. The chip waits on memory.",
         "The time is at least the larger of the arithmetic time and the reading time.",
         {"compute": "That is the arithmetic time. Moving the bytes takes longer, and the slower of the two sets the time.",
          "sum": "The two overlap: the bound is the larger of them, not their sum."}))],
    f"Intensity {r(I14, 1)} sits far below this chip's ridge of $990/3.35 \\approx {round(990 / 3.35)}$ FLOPs per byte, "
    "so the product is memory-bound. A larger batch reuses the same weights and raises the intensity."))

# 16 (post-train l2, l3): ids and the masked mean
u16, a16 = 'Stand, ho.', 'Who goes?'
ids16 = 1 + len(u16) + 1 + 1 + len(a16) + 1
mk16 = len(a16) + 1
s16, o16 = 6.4, 19.8
items.append(parts(
    "e-chat-mask", 3, ["post-sft"], ["loss-mask"], 150, "One short exchange",
    "The course's chat template writes a conversation as ids: the user marker, the message's characters, the end "
    "marker, the assistant marker, the reply's characters, the end marker. A user says `Stand, ho.` and the assistant "
    "replies `Who goes?`.",
    "Turn the exchange into training data.",
    [("How many ids does the template give?",
      num(ids16, 0, [("chars", len(u16) + len(a16), 0), ("oneend", ids16 - 1, 0)], label="Ids"),
      fb("$1 + 10 + 1 + 1 + 9 + 1 = 23$: four marker ids around 10 and 9 characters.",
         "Count every character of both turns, then add the markers.",
         {"chars": "19 counts the characters only. The template adds a user marker, an assistant marker and an end "
                   "marker after each turn.",
          "oneend": "Each turn closes with its own end marker, so there are two."})),
     ("The model's losses on the targets the mask marks sum to 6.4 nats, and on the other targets to 19.8. What is the "
      "masked loss? Give 2 decimal places.",
      num(r(s16 / mk16, 2), 0.005, [("all", r((s16 + o16) / (ids16 - 1), 2), 0.005), ("noend", r(s16 / len(a16), 2), 0.005),
                                    ("len", r(s16 / (ids16 - 1), 2), 0.005)], label="Masked loss"),
      fb("The mask marks the 9 reply characters and the end marker after them: $6.4/10 = 0.64$.",
         "Divide the marked losses by the number of marked targets.",
         {"all": "That averages every target, the user's text and the markers included. SFT trains on the reply only.",
          "noend": "The end marker after the reply is marked too: it teaches the model to stop. Divide by 10.",
          "len": "That divides the marked sum by all 22 targets. Divide by the 10 marked ones."}))],
    "SFT averages over the marked targets only, so the 19.8 nats spent on the user's text and the markers never enter. "
    "Dividing by every target would make long questions look like good replies."))

# 18 (post-train l8): one DPO pair
beta18 = 0.25
pw, rw, pl, rl = -31.0, -32.2, -27.5, -27.1
m18 = beta18 * ((pw - rw) - (pl - rl))
loss18 = math.log(1 + math.exp(-m18))
noref18 = beta18 * (pw - pl)
items.append(item(
    "e-dpo-pair", 3, ["post-pref"], ["dpo"], 120, "One DPO pair",
    "DPO with $\\beta = 0.25$ meets one pair. The policy gives the preferred answer a log-probability of $-31.0$, and "
    "the reference gives it $-32.2$. For the rejected answer the two are $-27.5$ and $-27.1$.",
    "What is the DPO loss on this pair? Give 4 decimal places.",
    num(r(loss18, 4), 0.0005, [("noref", r(math.log(1 + math.exp(-noref18)), 4), 0.0005),
                               ("nobeta", r(math.log(1 + math.exp(-m18 / beta18)), 4), 0.0005),
                               ("sign", r(math.log(1 + math.exp(m18)), 4), 0.0005)], label="Loss"),
    fb("The log-ratios are $+1.2$ and $-0.4$, so the margin is $0.25 \\times 1.6 = 0.4$ and the loss "
       "$-\\ln \\sigma(0.4) = 0.5130$.",
       "Find each answer's log-ratio to the reference, scale their difference by $\\beta$, then take $-\\ln\\sigma$.",
       {"noref": "That uses the policy's log-probabilities alone. DPO subtracts the reference's from each.",
        "nobeta": "Scale the difference of log-ratios by $\\beta = 0.25$ before the sigmoid.",
        "sign": "The margin is the preferred answer's log-ratio minus the rejected one's: $+0.4$, not $-0.4$."}),
    "The rejected answer is likelier than the preferred one under both models, yet the margin is positive and the loss "
    "only 0.5130. DPO reads how each answer moved from the reference, not its raw probability."))

# 20 (post-train l11): a fourth judge with coin ties
p20 = 0.8
four20 = p20 ** 4 + 4 * p20 ** 3 * (1 - p20) + 0.5 * 6 * p20 ** 2 * (1 - p20) ** 2
items.append(item(
    "e-four-judges", 3, ["post-cai"], ["judge-panel"], 100, "A fourth judge",
    "Each judge in a panel picks the better of two answers correctly with chance 0.8, independently. The panel takes the "
    "majority of 4 judges, and a 2 to 2 tie is settled by a fair coin.",
    "How often is the panel right? Give 3 decimal places.",
    num(r(four20, 3), 0.0005, [("tielose", r(four20 - 0.5 * 6 * 0.64 * 0.04, 3), 0.0005),
                               ("tiewin", r(four20 + 0.5 * 6 * 0.64 * 0.04, 3), 0.0005), ("one", 0.8, 0.0005)],
        label="Chance"),
    fb("Four right: $0.8^4 = 0.4096$. Three right: $4 \\times 0.8^3 \\times 0.2 = 0.4096$. A tie: "
       "$6 \\times 0.8^2 \\times 0.2^2 = 0.1536$, of which the coin wins half. In all 0.896.",
       "Add the chances of 4 and of 3 right judges, and half the chance of a tie.",
       {"tielose": "That counts every tie as wrong. The coin settles half of them the right way.",
        "tiewin": "That counts every tie as right. A fair coin settles only half of them the right way.",
        "one": "0.8 is one judge. The majority of several independent judges does better."}),
    "That is exactly what 3 judges give: $0.8^3 + 3 \\times 0.8^2 \\times 0.2 = 0.896$. With ties settled by a coin, a "
    "fourth judge adds nothing."))

# 21 (post-train l14): the paired z
n21, a21, b21 = 900, 58, 34
dbar21 = (a21 - b21) / n21
s2_21 = (a21 + b21 - n21 * dbar21 ** 2) / (n21 - 1)
se21 = math.sqrt(s2_21 / n21)
z21 = dbar21 / se21
items.append(item(
    "e-paired-z", 3, ["post-eval"], ["paired-comparison"], 120, "Disagreements decide",
    "Models A and B answer the same 900 questions. A alone is right on 58, B alone on 34, and they agree on the rest. "
    "Give each question $d = a - b$, with 1 for right and 0 for wrong.",
    "What is the paired $z = \\bar d/(s_d/\\sqrt n)$, with $s_d$ the sample standard deviation of the 900 differences? "
    "Give 2 decimal places.",
    num(r(z21, 2), 0.005, [("mcnemar", r((a21 - b21) ** 2 / (a21 + b21), 2), 0.005), ("nosqrt", r(dbar21 / math.sqrt(s2_21), 2), 0.005)],
        label="z"),
    fb(f"$\\bar d = 24/900 = {r(dbar21, 5)}$ and $s_d^2 = (92 - 900\\bar d^2)/899 = {r(s2_21, 5)}$, so "
       f"$s_d/\\sqrt{{900}} = {r(se21, 6)}$ and $z = {r(z21, 2)}$.",
       "Each difference is $+1$, $-1$ or 0. Find their mean and sample standard deviation first.",
       {"mcnemar": "6.26 is McNemar's statistic, $(58 - 34)^2/92$. The question asks for the paired $z$.",
        "nosqrt": "Divide $s_d$ by $\\sqrt{900}$ first: the standard error of a mean shrinks with $\\sqrt n$."}),
    f"Only the 92 questions where the models disagree carry evidence; the 808 where they agree add zeros. $z = {r(z21, 2)}$ "
    "clears 1.96, so on this one benchmark the gap is significant at 5%."))

# 22 (llm-apps l7): IDF inside the fold
nf22, df22, nall22, dall22 = 7, 2, 15, 9
idf_fold22 = math.log((1 + nf22) / (1 + df22)) + 1
idf_all22 = math.log((1 + nall22) / (1 + dall22)) + 1
items.append(item(
    "e-fold-idf", 3, ["llm-lookahead"], ["fold-fitting"], 100, "IDF inside the fold",
    "A walk-forward fold trains on 7 notes, and 'covenant' appears in 2 of them. Across all 15 notes of the backtest, "
    "test years included, it appears in 9. The feature uses the smooth IDF, $\\ln\\frac{1+n}{1+\\text{df}} + 1$.",
    "What IDF should the fold give 'covenant'? Give 4 decimal places.",
    num(r(idf_fold22, 4), 0.0005, [("full", r(idf_all22, 4), 0.0005), ("nosmooth", r(math.log(nf22 / df22) + 1, 4), 0.0005),
                                   ("noone", r(idf_fold22 - 1, 4), 0.0005)], label="IDF"),
    fb(f"Fitted on the fold's 7 notes: $\\ln(8/3) + 1 = {r(idf_fold22, 4)}$. The full sample would give "
       f"$\\ln(16/10) + 1 = {r(idf_all22, 4)}$, a weight shaped by the test years.",
       "Use only the notes the fold trains on: $n = 7$ and df $= 2$.",
       {"full": "That fits the IDF on all 15 notes, test years included: a leak from the future.",
        "nosmooth": "The smooth IDF adds 1 to both the count of notes and the document frequency.",
        "noone": "The smooth IDF adds 1 after the log."}),
    f"Fitting the IDF on every note lets the test years' word counts into the training features. The fold's "
    f"{r(idf_fold22, 4)} is what it could know; a word that becomes common later looks less informative."))

# 24 (llm-apps l1, l2): one word's TF-IDF weight
n24 = 9
df24 = {'gilt': 1, 'auction': 5, 'weak': 3}
idf24 = {w: math.log((1 + n24) / (1 + d)) + 1 for w, d in df24.items()}
len24 = math.sqrt(sum(v * v for v in idf24.values()))
w24 = idf24['gilt'] / len24
raw24 = {w: math.log((1 + n24) / (1 + d)) for w, d in df24.items()}
items.append(item(
    "e-tfidf-weight", 3, ["llm-retrieve"], ["tf-idf"], 120, "One word's weight",
    "An index holds 9 notes. One note reads `gilt auction weak`, each word once: 'gilt' is in 1 note, 'auction' in 5 and "
    "'weak' in 3. Weights are smooth TF-IDF, and each note is scaled to length 1.",
    "What is the weight of 'gilt' in this note? Give 4 decimal places.",
    num(r(w24, 4), 0.0005, [("nonorm", r(idf24['gilt'], 4), 0.0005), ("tf", r(1 / math.sqrt(3), 4), 0.0005),
                            ("noone", r(raw24['gilt'] / math.sqrt(sum(v * v for v in raw24.values())), 4), 0.0005)],
        label="Weight"),
    fb(f"The IDFs are $\\ln 5 + 1 = {r(idf24['gilt'], 4)}$, $\\ln(10/6) + 1 = {r(idf24['auction'], 4)}$ and "
       f"$\\ln(10/4) + 1 = {r(idf24['weak'], 4)}$. The length is {r(len24, 4)}, so 'gilt' weighs "
       f"${r(idf24['gilt'], 4)}/{r(len24, 4)} = {r(w24, 4)}$.",
       "Find each word's smooth IDF, then divide by the length of the note's vector.",
       {"nonorm": "That is the raw weight. Divide by the vector's length so the note has length 1.",
        "tf": "That uses counts alone. IDF gives the rare word 'gilt' more weight than the others.",
        "noone": "The smooth IDF adds 1 after the log, so a word in every note still keeps weight 1."}),
    f"'gilt' is the rarest word, so it carries the most weight, {r(w24, 4)}. The scaling only puts every note on the "
    "same footing."))

# 25 (llm-apps l4): MRR over defined queries
rr25 = [1 / 3, 1.0, 0.0]
items.append(item(
    "e-mrr-four", 3, ["llm-retrieve"], ["retrieval-metrics"], 100, "Four labelled queries",
    "A search is run on four labelled queries. Q1's first relevant note is at rank 3 and Q2's at rank 1. Q3 has two "
    "relevant notes, and the ranked list holds neither. Q4 has no relevant note in the file at all.",
    "What is the mean reciprocal rank over the queries where it is defined? Give 4 decimal places.",
    num(r(sum(rr25) / 3, 4), 0.0005, [("q4zero", r(sum(rr25) / 4, 4), 0.0005), ("dropq3", r((rr25[0] + rr25[1]) / 2, 4), 0.0005)],
        label="MRR"),
    fb("Q1 scores $1/3$, Q2 scores 1 and Q3, whose notes are never found, scores 0. Q4 has nothing to find and is left "
       "out: $(1/3 + 1 + 0)/3 = 0.4444$.",
       "Score each query by 1 over the rank of its first relevant note, then average over the queries that have one.",
       {"q4zero": "Q4 has no relevant note, so its reciprocal rank is undefined, not 0. Leave it out.",
        "dropq3": "Q3 has relevant notes that the search missed: it scores 0 and stays in the mean."}),
    "A query that finds nothing still counts, as 0; a query with nothing to find cannot be scored. Mixing up the two "
    "moves the figure away from 0.4444 either way."))

# 28 (llm-apps l11): when the loop stops
items.append(item(
    "e-repeat-count", 3, ["llm-agents"], ["stop-conditions"], 100, "When does the loop stop?",
    "An agent loop stops on an answer, once the last 3 tool calls are identical in name and arguments, or after 8 model "
    "calls. A scripted model calls `search_notes` with query 'debt' twice, then with query 'covenant' at every turn "
    "after that, and never answers.",
    "How many tool calls does the loop run before it stops?",
    num(5, 0, [("cap", 8, 0), ("names", 3, 0), ("early", 4, 0)], label="Tool calls"),
    fb("Calls 3, 4 and 5 are the same 'covenant' search, so the repeat check stops the loop after the fifth call, "
       "before the cap of 8.",
       "Write out the calls in order and find the first point where the last 3 match.",
       {"cap": "The cap would stop it at 8, but the repeat check fires first, at the third 'covenant' call.",
        "names": "Calls 1 and 2 search for 'debt' and call 3 for 'covenant': the arguments differ, so that is no repeat.",
        "early": "The check reads the last 3 calls after each one runs, so the third identical call is made."}),
    "A repeat check is cheaper than the cap: three identical calls in a row give the same result, so a fourth adds "
    "nothing. The loop stops after 5 calls. The cap still bounds a model that keeps varying its calls."))

# ================================================================ difficulty 4
# A (gpt l18): small steps in bf16
def bf16(x):
    """Nearest bf16 to a float, ties to even (8 significant bits; no overflow in this range)."""
    if x == 0:
        return 0.0
    mant, ex = math.frexp(abs(x))          # x = mant * 2**ex, mant in [0.5, 1)
    scaled = mant * 2 ** 8
    fl = math.floor(scaled)
    rem = scaled - fl
    if rem > 0.5 or (rem == 0.5 and fl % 2 == 1):
        fl += 1
    return math.copysign(fl * 2.0 ** (ex - 8), x)


wA = 12.0
for _ in range(80):
    wA = bf16(wA + 0.04)
items.append(item(
    "e-bf16-climb", 4, ["gpt-hardware"], ["bf16-rounding"], 210, "Small steps in bf16",
    "A weight of 12.0 is kept in bf16, which holds 8 significant bits, with no float32 master copy. It takes 80 updates "
    "of $+0.04$, and each sum is rounded to the nearest bf16 number, ties to even.",
    "What is the weight after the 80 updates?",
    num(wA, 0.001, [("exact", r(12 + 80 * 0.04, 4), 0.001), ("nostall", r(12 + 80 * 0.0625, 4), 0.001), ("vanish", 12.0, 0.001)],
        label="Weight"),
    fb("From 8 to 16 bf16 numbers are $2^{-4} = 0.0625$ apart, so each $+0.04$ rounds up a full step. After 64 steps the "
       "weight reaches 16, where the gap is 0.125 and $+0.04$ is under half of it: it stays at 16.",
       "Find the gap between bf16 numbers near the weight, and compare the update with half of it.",
       {"exact": "15.2 is $12 + 80 \\times 0.04$, the exact sum. Each sum is rounded to bf16, so the weight moves in "
                 "whole gaps.",
        "nostall": "17 assumes every update moves one step of 0.0625. Past 16 the gap doubles to 0.125, and $+0.04$ "
                   "rounds back down.",
        "vanish": "Below 16 the update is more than half the gap of 0.0625, so it rounds up, not away."}),
    "Low precision can overshoot as well as stall: the weight first moves 56% too fast, then sticks at 16. A float32 "
    "master copy, rounded only for the matmuls, keeps the true sum."))

# B (gpt l15): a least-squares power law through three runs
NB = [1e7, 1e8, 1e9]
LB = [4.2, 3.4, 2.9]
xB, yB = np.log(NB), np.log(LB)
slopeB, interB = np.polyfit(xB, yB, 1)
alphaB = -slopeB
predB = math.exp(interB + slopeB * math.log(1e10))
items.append(parts(
    "e-three-runs-fit", 4, ["gpt-scale"], ["power-law-fit"], 210, "A fit through three runs",
    "Three models of a new family reach held-out losses 4.2, 3.4 and 2.9 at $10^7$, $10^8$ and $10^9$ parameters. Fit "
    "$L = aN^{-\\alpha}$ by least squares on $(\\ln N, \\ln L)$.",
    "Fit the law, then use it.",
    [("What exponent $\\alpha$ does the fit give? Give 4 decimal places.",
      num(r(alphaB, 4), 0.0002, [("first", r(math.log(LB[0] / LB[1]) / math.log(10), 4), 0.0002),
                                 ("last", r(math.log(LB[1] / LB[2]) / math.log(10), 4), 0.0002)], label="Exponent"),
      fb(f"The $\\ln N$ are evenly spaced, so the least-squares slope is $(\\ln 2.9 - \\ln 4.2)/(2 \\ln 10) = "
         f"{r(slopeB, 4)}$ and $\\alpha = {r(alphaB, 4)}$.",
         "Fit a line to $\\ln L$ against $\\ln N$; $\\alpha$ is minus its slope.",
         {"first": "That is the slope of the first two runs alone. Least squares uses all three.",
          "last": "That is the slope of the last two runs alone. Least squares uses all three."})),
     ("What loss does the fitted law predict at $10^{10}$ parameters? Give 3 decimal places.",
      num(r(predB, 3), 0.002, [("anchor", r(LB[2] * 10 ** (-alphaB), 3), 0.002),
                               ("linear", r(LB[2] - (LB[1] - LB[2]), 3), 0.002)], label="Loss"),
      fb(f"The line passes through the mean point, so $\\ln L = \\overline{{\\ln L}} - \\alpha(\\ln 10^{{10}} - "
         f"\\overline{{\\ln N}})$, which gives $L = {r(predB, 3)}$.",
         "Extend the fitted line, not the last run, to $\\ln 10^{10}$.",
         {"anchor": "That starts from the last run's 2.9. The fitted line does not pass through it; extend the line.",
          "linear": "That drops the loss by the same amount each tenfold. A power law drops it by the same factor."}))],
    "With three points the fit averages out the bend between the two pairs of runs, 0.0918 and 0.0691. A prediction "
    "a tenfold past the data still leans on the law holding there."))

# C (post-train l7): the leashed best policy and its KL
piC = np.array([0.5, 0.3, 0.2])
rC = np.array([1.0, 0.0, 2.0])
betaC = 0.5
wC = piC * np.exp(rC / betaC)
pistarC = wC / wC.sum()
shownC = [r(v, 4) for v in pistarC]
klC = float(sum(p * math.log(p / q) for p, q in zip(shownC, piC)))
klC_exact = float(np.sum(pistarC * np.log(pistarC / piC)))
wtC = piC * np.exp(rC * betaC)
items.append(parts(
    "e-leash-three", 4, ["post-pref"], ["kl-penalty"], 210, "The leashed best policy",
    "A prompt has three answers. The reference policy gives them 0.5, 0.3 and 0.2, and the reward model scores them 1, 0 "
    "and 2. RLHF maximises $E_\\pi[r] - \\beta\\,\\mathrm{KL}(\\pi \\,\\|\\, \\pi_{\\text{ref}})$ with $\\beta = 0.5$.",
    "Find the best policy under the leash.",
    [("What chance does the best policy give the third answer? Give 4 decimal places.",
      num(r(pistarC[2], 4), 0.0005, [("times", r(wtC[2] / wtC.sum(), 4), 0.0005),
                                     ("noref", r(math.exp(4) / (math.exp(2) + 1 + math.exp(4)), 4), 0.0005),
                                     ("greedy", 1, 0.0005)], label="Chance"),
      fb(f"The weights are $0.5e^{{2}}$, $0.3e^{{0}}$ and $0.2e^{{4}}$: {r(wC[0], 4)}, 0.3 and {r(wC[2], 4)}, "
         f"adding to {r(wC.sum(), 4)}. So $\\pi^*$ of the third is {r(pistarC[2], 4)}.",
         "Weight each answer by $\\pi_{\\text{ref}}\\,e^{r/\\beta}$, then normalise.",
         {"times": "You multiplied the rewards by $\\beta$. The optimum divides them: $e^{r/\\beta}$.",
          "noref": "That leaves out the reference. Each weight is $\\pi_{\\text{ref}}(y)\\,e^{r(y)/\\beta}$.",
          "greedy": "Everything on the best answer is the optimum with no leash. With $\\beta = 0.5$ the others keep "
                    "some chance."})),
     (f"Using $\\pi^* = ({shownC[0]}, {shownC[1]}, {shownC[2]})$, what is $\\mathrm{{KL}}(\\pi^* \\,\\|\\, \\pi_{{\\text{{ref}}}})$ "
      "in nats? Give 4 decimal places.",
      num(r(klC, 4), 0.0005, [("reverse", r(sum(q * math.log(q / p) for p, q in zip(shownC, piC)), 4), 0.0005),
                              ("bits", r(klC / LN2, 4), 0.0005)], label="KL"),
      fb(f"$\\sum \\pi^* \\ln(\\pi^*/\\pi_{{\\text{{ref}}}})$: the three terms add to {r(klC, 4)}.",
         "Weight each log-ratio $\\ln(\\pi^*/\\pi_{\\text{ref}})$ by $\\pi^*$ and add.",
         {"reverse": "That is $\\mathrm{KL}(\\pi_{\\text{ref}} \\,\\|\\, \\pi^*)$. The penalty weights by the new policy.",
          "bits": "That is in bits. Use the natural log for nats."}))],
    f"The leash keeps the best policy from putting everything on the third answer: the first still gets {shownC[0]}. A "
    "larger $\\beta$ pulls it towards the reference and shrinks the KL."))

# D (post-train l10): a judge that flips
dD, epsD = 1.2, 0.15
pobsD = epsD + (1 - 2 * epsD) * sig(dD)
pobs_shownD = r(pobsD, 4)
fitD = math.log(pobs_shownD / (1 - pobs_shownD))
qD = (pobs_shownD - epsD) / (1 - 2 * epsD)
corrD = math.log(qD / (1 - qD))
items.append(parts(
    "e-judge-flips", 4, ["post-cai"], ["noisy-labels"], 240, "A judge that flips",
    "Two answer styles have a true Bradley-Terry gap of $d = 1.2$. An AI judge reports the verdict careful people would "
    "give, except that with chance $\\epsilon = 0.15$ it reports the opposite.",
    "Follow the noise into the fit and out again.",
    [("How often does the judge prefer the better style? Give 4 decimal places.",
      num(pobs_shownD, 0.0005, [("true", r(sig(dD), 4), 0.0005), ("oneminus", r((1 - epsD) * sig(dD), 4), 0.0005)],
          label="Rate"),
      fb(f"People prefer it with chance $\\sigma(1.2) = {r(sig(dD), 4)}$. The judge gives "
         f"$0.15 + 0.7 \\times {r(sig(dD), 4)} = {pobs_shownD}$.",
         "The judge keeps a true verdict with chance $1 - \\epsilon$ and turns a wrong one right with chance $\\epsilon$.",
         {"true": "That is the people's rate. The judge's flips pull it towards one half.",
          "oneminus": "That counts only kept verdicts. A flipped wrong verdict also lands on the better style, adding "
                      "$0.15 \\times (1 - \\sigma(1.2))$."})),
     ("Taking the judge's rate as 0.6880, what gap does Bradley-Terry fit to its verdicts? Give 4 decimal places.",
      num(r(fitD, 4), 0.0005, [("true", dD, 0.0005), ("odds", r(pobs_shownD / (1 - pobs_shownD), 4), 0.0005)], label="Gap"),
      fb(f"The fit returns the log-odds: $\\ln(0.688/0.312) = {r(fitD, 4)}$.",
         "Bradley-Terry fits the gap whose sigmoid is the observed rate: its log-odds.",
         {"true": "1.2 is the true gap. The fit sees only the judge's verdicts, so it finds a smaller one.",
          "odds": "That is the odds. The gap is their natural log."})),
     ("Correct the rate of 0.6880 for $\\epsilon = 0.15$. What gap do you recover? Give 2 decimal places.",
      num(r(corrD, 2), 0.005, [("noscale", r(math.log((pobs_shownD - epsD) / (1 - (pobs_shownD - epsD))), 2), 0.005),
                               ("nolog", r(qD, 2), 0.005)], label="Gap"),
      fb(f"$q = (0.688 - 0.15)/0.7 = {r(qD, 4)}$, and $\\ln(q/(1 - q)) = {r(corrD, 2)}$: the true gap again.",
         "Solve $p_{\\text{obs}} = \\epsilon + (1 - 2\\epsilon)\\,\\sigma(d)$ for $\\sigma(d)$, then take the log-odds.",
         {"noscale": "Subtracting $\\epsilon$ is half the step: divide by $1 - 2\\epsilon = 0.7$ as well.",
          "nolog": "That is the corrected chance $\\sigma(d)$. The gap is its log-odds."}))],
    f"Flips pull every preference towards one half, so a fit to the judge's labels shrinks the gap from 1.2 to "
    f"{r(fitD, 2)}. Knowing $\\epsilon$, from a gold set labelled by people, undoes it."))

# E (post-train l16): twelve benchmarks
mE, aE, qE = 12, 0.05, 0.05
pvE = [0.001, 0.006, 0.011, 0.019, 0.03, 0.043, 0.08, 0.15, 0.27, 0.41, 0.66, 0.9]
famE = 1 - (1 - aE) ** mE
bhE = max([k for k in range(1, mE + 1) if sorted(pvE)[k - 1] <= k * qE / mE] or [0])
items.append(parts(
    "e-twelve-benchmarks", 4, ["post-eval"], ["multiple-tests"], 210, "Twelve benchmarks",
    "A release compares a new model with the old one on 12 benchmarks, each tested at 5%, two-sided.",
    "Count the false alarms the release risks.",
    [("If the new model is truly no better on any of them and the tests are independent, what is the chance of at least "
      "one false alarm? Give 4 decimal places.",
      num(r(famE, 4), 0.0005, [("sum", r(mE * aE, 4), 0.0005), ("one", aE, 0.0005)], label="Chance"),
      fb(f"Each test stays quiet with chance 0.95, so all 12 do with $0.95^{{12}} = {r(1 - famE, 4)}$, and at least one "
         f"alarm comes with {r(famE, 4)}.",
         "Find the chance that every test stays quiet, then take it from 1.",
         {"sum": "$12 \\times 0.05$ adds the chances as if alarms never came together; it is only an upper bound.",
          "one": "0.05 is one test. With 12, the chance of some alarm grows."})),
     ("The 12 p-values are 0.001, 0.006, 0.011, 0.019, 0.03, 0.043, 0.08, 0.15, 0.27, 0.41, 0.66 and 0.9. How many "
      "benchmarks does Benjamini-Hochberg keep at $q = 0.05$?",
      num(bhE, 0, [("raw", sum(p < aE for p in pvE), 0), ("bonf", sum(p <= aE / mE for p in pvE), 0)], label="Benchmarks"),
      fb("The bars are $k \\times 0.05/12$: 0.0042, 0.0083, 0.0125, 0.0167 and so on. The third p-value, 0.011, is under "
         "0.0125, and no later one is under its bar, so it keeps 3.",
         "Sort the p-values and find the largest rank $k$ with $p_{(k)} \\le kq/m$.",
         {"raw": "6 counts every p-value under 0.05, with no correction for the 12 tests.",
          "bonf": "1 is Bonferroni, which tests each at $0.05/12$. Benjamini-Hochberg's bar rises with the rank."}))],
    f"With 12 tests, chance alone gives at least one false alarm with probability {r(famE, 4)}. Benjamini-Hochberg keeps 3 "
    "benchmarks and holds the expected share of false alarms among them at or below 0.05."))

# F (llm-apps l8): an honest Sharpe ratio
muF, sdF, costF, NF, TF = 0.072, 1.15, 0.015, 8, 2
srF = (muF - costF) / sdF * math.sqrt(252)
sr_shownF = r(srF, 2)
allowF = math.sqrt(2 * math.log(NF)) / math.sqrt(TF)
hcF = sr_shownF - allowF
items.append(parts(
    "e-honest-sharpe", 4, ["llm-features"], ["honest-backtest"], 240, "A clean window, costs and a haircut",
    "In the 2 clean years after a model's cut-off, a news signal's daily P&L has mean 0.072% and standard deviation "
    "1.15% before costs. Trading it costs 0.015% a day, and the team tried 8 prompt wordings.",
    "Report the signal honestly.",
    [("What is the annualised Sharpe ratio after costs, over 252 trading days? Give 2 decimal places.",
      num(sr_shownF, 0.005, [("nocost", r(muF / sdF * math.sqrt(252), 2), 0.005), ("daily", r((muF - costF) / sdF, 2), 0.005),
                             ("x252", r((muF - costF) / sdF * 252, 2), 0.005)], label="Sharpe ratio"),
      fb(f"$(0.072 - 0.015)/1.15 \\times \\sqrt{{252}} = {r((muF - costF) / sdF, 4)} \\times {r(math.sqrt(252), 4)} = "
         f"{sr_shownF}$.",
         "Take the costs off the daily mean, divide by the daily standard deviation, then scale by $\\sqrt{252}$.",
         {"nocost": "That is before costs. Take the 0.015% a day off the mean first.",
          "daily": "That is the daily ratio. Multiply by $\\sqrt{252}$ to annualise it.",
          "x252": "The mean grows with 252 days but the spread only with $\\sqrt{252}$: multiply by $\\sqrt{252}$."})),
     ("Using 0.79, what is the haircut Sharpe ratio, $\\text{SR} - \\sqrt{2 \\ln N}/\\sqrt T$? Give 2 decimal places.",
      num(r(hcF, 2), 0.01, [("noT", r(sr_shownF - math.sqrt(2 * math.log(NF)), 2), 0.005),
                             ("log10", r(sr_shownF - math.sqrt(2 * math.log10(NF)) / math.sqrt(TF), 2), 0.005),
                             ("sign", r(-hcF, 2), 0.005)],
          label="Haircut Sharpe"),
      fb(f"$\\sqrt{{2 \\ln 8}}/\\sqrt 2 = {r(allowF, 4)}$, so $0.79 - {r(allowF, 4)} = {r(hcF, 2)}$.",
         "Compute the allowance for $N = 8$ tries over $T = 2$ years, then subtract it.",
         {"noT": "Divide the allowance by $\\sqrt T$: over 2 years noise reaches less than over one.",
          "log10": "The rule uses the natural log, $\\ln 8 = 2.0794$.",
          "sign": "The allowance, 1.4420, is larger than 0.79, so what is left is negative."})),
     ("What should the research note say?",
      choice([opt("none", "After 8 tries in 2 clean years, the signal shows no evidence of skill.", correct=True),
              opt("sr", "It has a Sharpe ratio of 0.79 after costs.",
                  "True of the best try, but it hides the 8 tries and the short window."),
              opt("gross", "It has a Sharpe ratio of 0.99 before costs.", "Costs are real; a figure before them flatters the signal."),
              opt("more", "Try more wordings until one clears the haircut.",
                  "Every new try raises $N$ and the allowance with it.")]),
      fb("A negative haircut ratio means the best of 8 tries does no better than noise could.",
         "Compare the measured ratio with what 8 noise strategies could reach in 2 years."))],
    f"The rule of thumb allows the best of 8 noise strategies over 2 years up to about {r(allowF, 2)}, above the 0.79 "
    "measured. The allowance is generous, but nothing here clears it."))

# ================================================================ difficulty 5 (numeric)
# G (gpt l13, l14, l19): planning a training run
VG, TG, dG, LG = 32000, 4096, 2560, 32
NG = LG * (12 * dG * dG + 13 * dG) + (VG + TG) * dG + 2 * dG
NG_shown = r(NG / 1e9, 2)
DG = 20 * NG_shown * 1e9
CG = 6 * NG_shown * 1e9 * DG
CG_shown = r(CG / 1e20, 2)
memG = NG_shown * 16
daysG = CG_shown * 1e20 / (8 * 312e12 * 0.45) / 86400
items.append(parts(
    "e-train-plan", 5, ["gpt-scale", "gpt-hardware"], ["training-plan"], 360, "Planning a training run",
    "A lab plans a tied GPT: vocabulary 32,000, context 4,096, width 2,560, 32 blocks and an MLP 4 times wider, with "
    "biases and layer norms as in GPT-2. It will see 20 tokens per parameter and train with Adam in mixed precision.",
    "Size the run.",
    [("How many parameters does the model have, in billions? Give 2 decimal places.",
      num(NG_shown, 0.005, [("rule", r(12 * LG * dG * dG / 1e9, 2), 0.005), ("untied", r((NG + dG * VG) / 1e9, 2), 0.005)],
          label="Billions"),
      fb(f"$N = L(12d^2 + 13d) + (V + T)d + 2d = {tc(NG)}$, or {NG_shown} billion.",
         "Count every block, the two embedding tables and the final norm; a tied head adds nothing.",
         {"rule": "$12Ld^2$ leaves out the embeddings, biases and norms: here about 93 million numbers.",
          "untied": "The head is tied to `wte`, so it adds no weights of its own."})),
     ("Using 2.61 billion parameters, what is the training compute $6ND$, in units of $10^{20}$ FLOPs? Give 2 decimal "
      "places.",
      num(CG_shown, 0.005, [("twond", r(CG / 3 / 1e20, 2), 0.005), ("notok", r(6 * (NG_shown * 1e9) ** 2 / 1e20, 2), 0.005)],
          label="Units of 1e20"),
      fb(f"$D = 20 \\times 2.61 \\times 10^9 = 5.22 \\times 10^{{10}}$ tokens, and $6 \\times 2.61 \\times 10^9 \\times "
         f"5.22 \\times 10^{{10}} = {CG_shown} \\times 10^{{20}}$.",
         "Find $D$ from the 20 tokens per parameter, then multiply $6ND$.",
         {"twond": "$2ND$ is the forward pass alone; training costs about $6ND$.",
          "notok": "That takes $D = N$. The plan sees 20 tokens per parameter."})),
     ("Using 2.61 billion parameters, how many GB does the training state take before activations? Give 2 decimal places.",
      num(r(memG, 2), 0.005, [("bf16", r(NG_shown * 2, 2), 0.005), ("nomaster", r(NG_shown * 12, 2), 0.005)], label="GB"),
      fb(f"Adam in mixed precision holds $2 + 2 + 4 + 4 + 4 = 16$ bytes a parameter: $2.61 \\times 16 = {r(memG, 2)}$ GB.",
         "Add the bytes per parameter of the weights, gradients, Adam's two moments and the master copy.",
         {"bf16": "That is the bf16 weights alone. Training also holds gradients, two moments and a float32 master copy.",
          "nomaster": "Mixed precision keeps a float32 master copy too, 4 more bytes a parameter."})),
     ("Using $8.17 \\times 10^{20}$ FLOPs, how many days does the run take on 8 GPUs of 312 TFLOP/s peak at 45% "
      "utilisation? Give 1 decimal place.",
      num(r(daysG, 1), 0.05, [("noutil", r(daysG * 0.45, 1), 0.05), ("hours", r(daysG * 24, 1), 0.05)], label="Days"),
      fb(f"$8 \\times 312 \\times 10^{{12}} \\times 0.45 = 1.1232 \\times 10^{{15}}$ FLOPs a second, so "
         f"$8.17 \\times 10^{{20}}/1.1232 \\times 10^{{15}} = {tc(round(CG_shown * 1e20 / 1.1232e15))}$ s, or {r(daysG, 1)} days.",
         "Divide the FLOPs by the rate the 8 GPUs really achieve.",
         {"noutil": "That assumes the full peak. At 45% utilisation the GPUs do less than half of it.",
          "hours": "That is in hours. Divide by 24."}))],
    f"At this size the rule $12Ld^2$ misses only about {r(100 * (NG - 12 * LG * dG * dG) / NG, 1)}%, mostly the 92 million "
    f"embedding numbers. The run is small by frontier standards: {r(daysG, 1)} days on 8 GPUs."))

# ================================================================ the two code items (difficulty 5)
exec(open(os.path.join(HERE, 'code_items.py'), encoding='utf8').read())

# ================================================================ the exam
order = {2: 0, 3: 1, 4: 2, 5: 3}
items.sort(key=lambda it: order[it['difficulty']])
COURSES = ['gpt', 'post-train', 'llm-apps']
skills = {}
for c in COURSES:
    with open(os.path.join(APP, 'content', 'courses', c, 'course.json'), encoding='utf8') as f:
        skills.update(json.load(f)['skills'])
doc = {"id": "topic-2.9", "topic": "2.9", "name": "Language models", "minutes": 95, "pass": 0.7, "skills": skills,
       "items": items}
with open(OUT, 'w', encoding='utf8') as f:
    json.dump(doc, f, indent=2, ensure_ascii=False)
    f.write('\n')
paces = sum(it['pace'] for it in items)
print(f'wrote {OUT}: {len(items)} items, paces {paces} s = {paces / 60:.1f} min')
