# The two code items of topic-2.9 (difficulty 5). Executed by build.py in its own namespace (fb, r, items, DATA, np, os).
# Route A writes each expect by running the model solution here in CPython; check_numbers.py re-runs everything from the
# written file and recomputes the expects by a second route (the shipped gpt_ops_l2 and gpt_ops_l3 modules for the exit
# item, a second harness written from the item's rules for the agent item).

VOCAB = "\n !$&',-.3:;?ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

GPT_PRELUDE = '''import base64
import json

import numpy as np

VOCAB = %r
STOI = {c: i for i, c in enumerate(VOCAB)}
N_HEAD = 4


def _read(*paths):
    W = {}
    for p in paths:
        for k, v in json.load(open(p, encoding="utf8")).items():
            W[k] = np.frombuffer(base64.b64decode(v["b64"]), dtype="<f4").reshape(v["shape"]).astype(np.float64)
    return W


W2 = _read("gpt-w2-embed.json", "gpt-w2-block0.json", "gpt-w2-block1.json")
_IDS = np.array([STOI[c] for c in open("tiny-shakespeare.txt", encoding="utf8").read()])
TRAIN, VAL = _IDS[:225000], _IDS[225000:]


def layer_norm(x, g, b):
    mu = x.mean(-1, keepdims=True)
    var = ((x - mu) ** 2).mean(-1, keepdims=True)
    return g * (x - mu) / np.sqrt(var + 1e-5) + b


def softmax(z):
    e = np.exp(z - z.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def planted(seed, n_layer, flat=False, d=8, mlp=16):
    """Random weights in the tiny GPT's layout: width d (4 heads of d/4), n_layer blocks, vocabulary 65, context 32.
    flat=True zeroes the query and key weights and biases, so every head weighs its allowed keys equally."""
    g = np.random.default_rng(seed)
    W = {"wte": g.standard_normal((65, d)), "wpe": g.standard_normal((32, d))}
    for i in range(n_layer):
        p = "h%%d." %% i
        W[p + "ln1_g"], W[p + "ln1_b"] = 1 + 0.5 * g.standard_normal(d), 0.5 * g.standard_normal(d)
        W[p + "qkv_w"], W[p + "qkv_b"] = g.standard_normal((d, 3 * d)), 0.5 * g.standard_normal(3 * d)
        if flat:
            W[p + "qkv_w"][:, :2 * d], W[p + "qkv_b"][:2 * d] = 0.0, 0.0
        W[p + "proj_w"], W[p + "proj_b"] = g.standard_normal((d, d)) / np.sqrt(d), 0.5 * g.standard_normal(d)
        W[p + "ln2_g"], W[p + "ln2_b"] = 1 + 0.5 * g.standard_normal(d), 0.5 * g.standard_normal(d)
        W[p + "fc_w"], W[p + "fc_b"] = g.standard_normal((d, mlp)) / np.sqrt(d), 0.5 * g.standard_normal(mlp)
        W[p + "out_w"], W[p + "out_b"] = g.standard_normal((mlp, d)) / np.sqrt(mlp), 0.5 * g.standard_normal(d)
    W["lnf_g"], W["lnf_b"] = 1 + 0.5 * g.standard_normal(d), 0.5 * g.standard_normal(d)
    W["head_w"], W["head_b"] = g.standard_normal((d, 65)), 0.5 * g.standard_normal(65)
    return W
''' % VOCAB

GPT_STARTER = '''import numpy as np


def gpt_logits(W, idx):
    # idx: ids of shape (T,) or (B, T); every block of W in order h0, h1, ...; N_HEAD heads
    # embed + positions; per block: x + attn(ln1(x)), then x + mlp(ln2(x)); lnf; head
    ...


def held_out_bits(W, ids):
    # side-by-side windows of 32 inputs, targets one place on; mean -log2 p over every target
    ...


def bigram_bits(train, val, alpha):
    # 65 by 65 pair counts on train only, alpha added to every count, rows normalised; mean -log2 P over val's pairs
    ...
'''

GPT_SOLUTION = '''import numpy as np


def gpt_logits(W, idx):
    idx = np.asarray(idx)
    T = idx.shape[-1]
    d = W["wte"].shape[1]
    dh = d // N_HEAD
    x = W["wte"][idx] + W["wpe"][:T]
    mask = np.triu(np.full((T, T), -np.inf), 1)
    n_layer = sum(1 for k in W if k.endswith(".qkv_w"))
    for i in range(n_layer):
        p = f"h{i}."
        a = layer_norm(x, W[p + "ln1_g"], W[p + "ln1_b"])
        qkv = a @ W[p + "qkv_w"] + W[p + "qkv_b"]
        q, k, v = (np.swapaxes(qkv[..., j * d:(j + 1) * d].reshape(*idx.shape, N_HEAD, dh), -2, -3) for j in range(3))
        att = softmax(q @ np.swapaxes(k, -1, -2) / np.sqrt(dh) + mask)
        z = np.swapaxes(att @ v, -2, -3).reshape(*idx.shape, d)
        x = x + z @ W[p + "proj_w"] + W[p + "proj_b"]
        a2 = layer_norm(x, W[p + "ln2_g"], W[p + "ln2_b"])
        x = x + np.maximum(a2 @ W[p + "fc_w"] + W[p + "fc_b"], 0.0) @ W[p + "out_w"] + W[p + "out_b"]
    return layer_norm(x, W["lnf_g"], W["lnf_b"]) @ W["head_w"] + W["head_b"]


def held_out_bits(W, ids):
    ids = np.asarray(ids)
    n = (len(ids) - 1) // 32
    X = ids[:n * 32].reshape(n, 32)
    Y = ids[1:n * 32 + 1].reshape(n, 32)
    z = gpt_logits(W, X)
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    return float(-np.take_along_axis(lp, Y[..., None], -1).mean() / np.log(2))


def bigram_bits(train, val, alpha):
    train, val = np.asarray(train), np.asarray(val)
    C = np.zeros((65, 65))
    np.add.at(C, (train[:-1], train[1:]), 1)
    P = (C + alpha) / (C + alpha).sum(1, keepdims=True)
    return float(-np.log2(P[val[:-1], val[1:]]).mean())
'''


def mutate(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new)


GPT_MUTANTS = [
    (mutate(GPT_SOLUTION, " + mask)", ")"), "No causal mask: each position reads the characters after it."),
    (mutate(GPT_SOLUTION, 'a = layer_norm(x, W[p + "ln1_g"], W[p + "ln1_b"])', "a = x"),
     "Attention reads the raw stream: the first layer norm is left out."),
    (mutate(GPT_SOLUTION, 'return layer_norm(x, W["lnf_g"], W["lnf_b"]) @ W["head_w"]', 'return x @ W["head_w"]'),
     "The final layer norm lnf is left out."),
    (mutate(GPT_SOLUTION, ' + W["wpe"][:T]', ""), "No position embeddings."),
    (mutate(GPT_SOLUTION, ".reshape(*idx.shape, N_HEAD, dh), -2, -3)", ".reshape(*idx.shape[:-1], N_HEAD, T, dh), -2, -2)"),
     "Splits the heads by reshaping alone, so a head gets a block of positions, not of features."),
    (mutate(GPT_SOLUTION, " / np.sqrt(dh) + mask", " / np.sqrt(d) + mask"), "Scales the scores by the model width, not the head width."),
    (mutate(GPT_SOLUTION, "for i in range(n_layer):", "for i in range(1):"), "Runs the first block only."),
    (mutate(GPT_SOLUTION, "for i in range(n_layer):", "for i in range(2):"), "Runs exactly two blocks, so a one-block model raises a KeyError."),
    (mutate(GPT_SOLUTION, "T = idx.shape[-1]", "T = idx.shape[0]"), "Takes T from the first axis, so a batch of windows fails."),
    (mutate(GPT_SOLUTION, ".mean() / np.log(2))", ".mean())"), "Returns the GPT's loss in nats, not bits."),
    (mutate(GPT_SOLUTION, "n = (len(ids) - 1) // 32", "n = len(ids) // 32"), "Counts one window too many when the length is a multiple of 32."),
    (mutate(GPT_SOLUTION, "np.add.at(C, (train[:-1], train[1:]), 1)",
            "both = np.concatenate([train, val])\n    np.add.at(C, (both[:-1], both[1:]), 1)"),
     "Counts the bigram on the training and held-out text together."),
    (mutate(GPT_SOLUTION, "P = (C + alpha) / (C + alpha).sum(1, keepdims=True)", "P = (C + 1) / (C + 1).sum(1, keepdims=True)"),
     "Always adds 1, whatever alpha is."),
    (mutate(GPT_SOLUTION, "-np.log2(P[val[:-1], val[1:]])", "-np.log(P[val[:-1], val[1:]])"), "Returns the bigram's loss in nats."),
]

AGENT_PRELUDE = '''import json

CLOSES = {("CORR", "2024-03-04"): 101.25, ("CORR", "2024-03-15"): 104.5,
          ("HALL", "2024-03-04"): 31.1, ("HALL", "2024-03-15"): 29.8}


def get_close(ticker, date):
    if (ticker, date) not in CLOSES:
        raise ValueError(f"no close for {ticker} on {date}")
    return CLOSES[(ticker, date)]


def pct_change(a, b):
    return round(100 * (b - a) / a, 2)


TOOLS = {"get_close": get_close, "pct_change": pct_change}


def call(name, **args):
    return {"type": "tool_call", "name": name, "arguments": json.dumps(args)}


def raw_call(name, text):
    return {"type": "tool_call", "name": name, "arguments": text}


def answer(text):
    return {"type": "answer", "text": text}


def scripted(*replies):
    """A stand-in model: it gives these replies in turn, whatever it reads, then repeats the last one."""
    n = [0]

    def model(messages):
        r = replies[min(n[0], len(replies) - 1)]
        n[0] += 1
        return r
    return model


def trace(run):
    """A short view of a run: the status, then one tag per message after the question."""
    status, messages = run
    tags = []
    for m in messages[1:]:
        c = m["content"]
        if m["role"] == "assistant":
            tags.append("answer" if c["type"] == "answer" else "call " + c["name"])
        else:
            tags.append(m["role"] + (" error" if "error" in c else " result"))
    return [status] + tags
'''

AGENT_STARTER = '''import json


def run_harness(question, model, tools, max_steps):
    # messages start as [{"role": "user", "content": question}]
    # each step: reply = model(messages), appended as an assistant message; an answer ends the run ("answered")
    # a tool call: its result {"result": value} or {"error": message}, appended as a tool message with the tool's name
    # stop with "repeating" when the last 3 calls are identical, and with "capped" after max_steps model calls
    ...


def scorecard(run, expected, required):
    # (success, tool calls, errors)
    ...
'''

AGENT_SOLUTION = '''import json


def run_harness(question, model, tools, max_steps):
    messages = [{"role": "user", "content": question}]
    calls = []
    for _ in range(max_steps):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply})
        if reply["type"] == "answer":
            return "answered", messages
        name = reply["name"]
        if name not in tools:
            result = {"error": f"unknown tool {name}; the tools are " + ", ".join(sorted(tools))}
        else:
            try:
                args = json.loads(reply["arguments"])
            except ValueError:
                result = {"error": "the arguments are not valid JSON"}
            else:
                try:
                    result = {"result": tools[name](**args)}
                except Exception as e:
                    result = {"error": str(e)}
        messages.append({"role": "tool", "name": name, "content": result})
        calls.append((name, reply["arguments"]))
        if len(calls) >= 3 and calls[-1] == calls[-2] == calls[-3]:
            return "repeating", messages
    return "capped", messages


def scorecard(run, expected, required):
    status, messages = run
    results = [m for m in messages if m["role"] == "tool"]
    errors = sum(1 for m in results if "error" in m["content"])
    used = {m["name"] for m in results if "result" in m["content"]}
    success = (status == "answered" and messages[-1]["content"]["text"] == expected
               and all(t in used for t in required))
    return success, len(results), errors
'''

AGENT_MUTANTS = [
    (mutate(AGENT_SOLUTION, 'messages.append({"role": "assistant", "content": reply})',
            'messages.append({"role": "assistant", "content": reply["text"] if reply["type"] == "answer" else reply})'),
     "Stores an answer as its bare text, not as the reply dict."),
    (mutate(AGENT_SOLUTION, 'messages.append({"role": "tool", "name": name, "content": result})',
            'messages.append({"role": "tool", "content": result})'),
     "Leaves the tool's name off each tool message."),
    (mutate(mutate(AGENT_SOLUTION, '        calls.append((name, reply["arguments"]))\n        if len(calls) >= 3 and calls[-1] == calls[-2] == calls[-3]:\n            return "repeating", messages\n', ''),
            '        name = reply["name"]\n', '        name = reply["name"]\n        calls.append((name, reply["arguments"]))\n        if len(calls) >= 3 and calls[-1] == calls[-2] == calls[-3]:\n            return "repeating", messages\n'),
     "Checks for a repeat before the call runs, so the third identical call is never made."),
    (mutate(AGENT_SOLUTION, 'success = (status == "answered" and messages[-1]["content"]["text"] == expected\n               and all(t in used for t in required))',
            'success = all(t in used for t in required)'),
     "Credits the required tools without checking that the run answered, so a capped run succeeds."),
    (mutate(AGENT_SOLUTION, 'status == "answered" and messages[-1]["content"]["text"] == expected\n               and all(',
            'status == "answered" and all('),
     "Never compares the answer with expected, so a wrong answer succeeds."),
    (mutate(AGENT_SOLUTION, 'calls.append((name, reply["arguments"]))', 'calls.append(reply["arguments"])'),
     "Compares the arguments text alone, so two different tools called alike look like a loop."),
    (mutate(AGENT_SOLUTION, '''                try:
                    result = {"result": tools[name](**args)}
                except Exception as e:
                    result = {"error": str(e)}''', '''                result = {"result": tools[name](**args)}'''),
     "Lets a tool's own failure raise, so one holiday date ends the run."),
    (mutate(AGENT_SOLUTION, '''            try:
                args = json.loads(reply["arguments"])
            except ValueError:
                result = {"error": "the arguments are not valid JSON"}
            else:
                try:''', '''            args = json.loads(reply["arguments"])
            if True:
                try:'''),
     "Parses the arguments with no check, so broken JSON raises."),
    (mutate(AGENT_SOLUTION, "        if name not in tools:\n", "        if False:\n"), "Looks the tool up with no check, so an unknown name raises."),
    (mutate(AGENT_SOLUTION, "for _ in range(max_steps):", "for _ in range(max_steps + 1):"), "Allows one model call more than the cap."),
    (mutate(AGENT_SOLUTION, 'calls.append((name, reply["arguments"]))', "calls.append(name)"),
     "Compares the tool names only, so three closes on three dates look like a loop."),
    (mutate(AGENT_SOLUTION, "if len(calls) >= 3 and calls[-1] == calls[-2] == calls[-3]:", "if calls.count(calls[-1]) >= 3:"),
     "Stops on any three equal calls, even when other calls come between them."),
    (mutate(AGENT_SOLUTION, 'messages.append({"role": "tool", "name": name, "content": result})',
            'messages.append({"role": "user", "name": name, "content": result})'),
     "Sends each tool result back as a user message, not a tool message."),
    (mutate(AGENT_SOLUTION, '                    result = {"result": tools[name](**args)}',
            '                    result = tools[name](**args)'), "Appends the bare value, not a dict with the key result."),
    (mutate(AGENT_SOLUTION, "\n               and all(t in used for t in required))", ")"),
     "Grades the answer alone, never checking the required tools."),
    (mutate(AGENT_SOLUTION, 'used = {m["name"] for m in results if "result" in m["content"]}', 'used = {m["name"] for m in results}'),
     "Counts a required tool as used even when every call to it failed."),
    (mutate(AGENT_SOLUTION, "return success, len(results), errors",
            'return success, sum(1 for m in messages if m["role"] == "assistant"), errors'),
     "Counts the model calls, the final answer included, as tool calls."),
]


def run_cases(prelude, src, cases, cwd):
    here = os.getcwd()
    os.chdir(cwd)
    try:
        ns = {}
        exec(prelude, ns)
        exec(src, ns)
        out = []
        for c in cases:
            if c.get('setup'):
                exec(c['setup'], ns)
            v = eval(c['call'], ns)
            out.append(v.tolist() if hasattr(v, 'tolist') else v)
        return out
    finally:
        os.chdir(here)


def with_expects(prelude, src, cases, cwd):
    for c, v in zip(cases, run_cases(prelude, src, cases, cwd)):
        c['expect'] = repr(v)
    return cases


def first_fail(prelude, src, tests, cwd):
    here = os.getcwd()
    os.chdir(cwd)
    try:
        ns = {}
        exec(prelude, ns)
        try:
            exec(src, ns)
        except Exception:
            return 1
        for k, c in enumerate(tests):
            try:
                if c.get('setup'):
                    exec(c['setup'], ns)
                got = eval(c['call'], ns)
                got = got.tolist() if hasattr(got, 'tolist') else got
                want = eval(c['expect'])
                if c['compare'] == 'equal':
                    ok = got == want
                else:
                    ok = bool(np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), rtol=0, atol=1e-9))
            except Exception:
                ok = False
            if not ok:
                return k + 1
        return None
    finally:
        os.chdir(here)


def mutants_of(prelude, ms, tests):
    out = []
    for src, symptom in ms:
        n = first_fail(prelude, src, tests, DATA)
        assert n is not None, symptom
        out.append({"source": src, "test": n, "symptom": symptom})
    return out


TOL9 = {"rel": 0, "abs": 1e-9}

# ---------------------------------------------------------------- the exit: a two-block GPT against the bigram
gpt_tests = [
    {"call": "list(gpt_logits(W2, VAL[:10]).shape)", "compare": "equal"},
    {"call": "list(gpt_logits(planted(2, 1), VAL[:3]).shape)", "compare": "equal"},
    {"call": "gpt_logits(planted(1, 1, flat=True), VAL[:6])", "compare": "isclose", "tol": TOL9},
    {"call": "gpt_logits(planted(2, 1), VAL[:7])", "compare": "isclose", "tol": TOL9},
    {"call": "gpt_logits(planted(3, 2), VAL[40:48])", "compare": "isclose", "tol": TOL9},
    {"call": "gpt_logits(W2, VAL[:64].reshape(2, 32))[:, -1]", "compare": "isclose", "tol": TOL9},
    {"call": "held_out_bits(planted(4, 1), VAL[:96])", "compare": "isclose", "tol": TOL9},
    {"call": "bigram_bits(VAL[:300], VAL[300:400], 0.5)", "compare": "isclose", "tol": TOL9},
    {"call": "held_out_bits(W2, VAL)", "compare": "isclose", "tol": TOL9},
    {"call": "bigram_bits(TRAIN, VAL, 1.0)", "compare": "isclose", "tol": TOL9},
    {"call": "held_out_bits(W2, VAL) < bigram_bits(TRAIN, VAL, 1.0)", "compare": "equal"},
]
gpt_examples = [
    {"call": "list(gpt_logits(W2, VAL[:5]).shape)", "compare": "equal"},
    {"call": "int(gpt_logits(W2, np.array([STOI[c] for c in 'First Citize']))[-1].argmax()) == STOI['n']", "compare": "equal"},
]
with_expects(GPT_PRELUDE, GPT_SOLUTION, gpt_tests, DATA)
with_expects(GPT_PRELUDE, GPT_SOLUTION, gpt_examples, DATA)
gpt_vals = run_cases(GPT_PRELUDE, GPT_SOLUTION, [{"call": "held_out_bits(W2, VAL)"}, {"call": "bigram_bits(TRAIN, VAL, 1.0)"}], DATA)
gpt_bits, bigram_b = gpt_vals

gpt_widget = {
    "kind": "code", "language": "python", "starter": GPT_STARTER, "solution": GPT_SOLUTION, "prelude": GPT_PRELUDE,
    "data": {"gpt-w2-embed.json": "content/data/ai/gpt-w2-embed.json", "gpt-w2-block0.json": "content/data/ai/gpt-w2-block0.json",
             "gpt-w2-block1.json": "content/data/ai/gpt-w2-block1.json", "tiny-shakespeare.txt": "content/data/ai/tiny-shakespeare.txt"},
    "examples": gpt_examples, "tests": gpt_tests, "budget": 3000,
    "how": "Submit runs 11 hidden tests, each within $10^{-9}$ of ours. One checks that a one-block model runs, three "
           "planted models check the mask, the norms, the heads, the scale and a second block, and one test reads a batch of two windows. The rest check both losses in bits "
           "on short texts and on the held-out 25,000 characters, then the comparison. Text: Tiny Shakespeare (public "
           "domain, via Andrej Karpathy's char-rnn); the weights were trained on its first 225,000 characters for this course.",
    "mutants": mutants_of(GPT_PRELUDE, GPT_MUTANTS, gpt_tests),
}

items.append({
    "id": "e-gpt-exit", "difficulty": 5, "skills": ["gpt-forward", "gpt-train"], "tags": ["gpt-beats-bigram"], "pace": 780,
    "title": "Two blocks against the bigram",
    "prose": "`W2` holds a two-block tiny GPT of 30,721 numbers, trained with level 3's recipe on the first 225,000 characters. "
             "It is not level 3's one-block model, which scores worse, so expect other figures. Its vocabulary is 65, its context 32 "
             "and its width 32 with 4 heads, its MLP is a ReLU of width 128, and its head is untied with a bias. "
             "Block $i$'s arrays are `h<i>.ln1_g`, `ln1_b`, `qkv_w`, `qkv_b`, "
             "`proj_w`, `proj_b`, `ln2_g`, `ln2_b`, `fc_w`, `fc_b`, `out_w` and `out_b`, as in level 2. "
             "Rows are positions, and `qkv_w` holds the queries, keys and values side by side. `TRAIN` and `VAL` are the first 225,000 and the last 25,000 characters of the course's "
             "Shakespeare as ids. `layer_norm`, `softmax` and `planted(seed, n_layer, flat)` are defined for you.",
    "question": "Write `gpt_logits(W, idx)` in NumPy for a model with any number of blocks, and for `idx` of shape $(T,)$ "
                "or $(B, T)$. Then write `held_out_bits(W, ids)`, the mean loss in bits per character over side-by-side "
                "windows of 32, and `bigram_bits(train, val, alpha)` for a bigram counted on `train` with `alpha` added "
                "to every count. Does the GPT beat the add-one bigram?",
    "widget": gpt_widget,
    "feedback": fb(f"The two-block GPT scores {r(gpt_bits, 4)} bits a character on the held-out text, and the add-one bigram "
                   f"{r(bigram_b, 4)}: it wins by {r(bigram_b - gpt_bits, 4)} bits.",
                   "Read the first failing test.",
                   {"test-2": "A weight set holds as many blocks as it has, and this planted model has one: count the `h<i>.qkv_w` "
                              "arrays in `W` rather than assuming two.",
                    "test-3": "With flat attention only the plumbing matters. Check the causal mask, the order inside a block "
                              "(norm, sublayer, add back), the position rows added to the embeddings, and `lnf` before the head.",
                    "test-4": "Cut queries, keys and values into 4 heads of consecutive features, $(T, 4, d/4)$ then heads "
                              "first, and divide the scores by $\\sqrt{d/4}$, the head's width.",
                    "test-5": "Run every block in turn: count the `h<i>.qkv_w` arrays rather than assuming one.",
                    "test-6": "Take $T$ from the last axis of `idx`, so a batch of windows of shape $(B, T)$ works too.",
                    "test-7": "Cut $\\lfloor (n - 1)/32 \\rfloor$ windows for $n$ ids, so every target has its input. Then "
                              "average $-\\log_2 p$, the loss in nats divided by $\\ln 2$.",
                    "test-8": "Count pairs in `train` only, add `alpha` to all $65 \\times 65$ counts, and average $-\\log_2 P$ "
                              "over the pairs of `val`. Counting the held-out pairs too is a leak."}),
    "explain": {"text": f"Both models are scored on the same 25,000 held-out characters, in bits: {r(gpt_bits, 4)} against "
                        f"{r(bigram_b, 4)}. The GPT's attention reads up to 32 characters back, where the bigram reads one."}})

# ---------------------------------------------------------------- an agent harness and its scorecard
A = "TOOLS, 6"
agent_tests = [
    {"setup": "m = scripted(answer('101.25'))", "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-04'), answer('101.25'))",
     "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='HALL', date='2024-03-15'), answer('29.8'))",
     "call": f"run_harness('q', m, {A})[1][2]", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-29'), call('get_close', ticker='CORR', date='2024-03-15'), answer('104.5'))",
     "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(raw_call('get_close', '{ticker: CORR}'), answer('none'))", "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": f"m = scripted(call('get_price', ticker='CORR'), answer('none'))\nrun = run_harness('q', m, {A})",
     "call": "trace(run) + [all(n in run[1][2]['content'].get('error', '') for n in TOOLS)]", "compare": "equal"},
    {"setup": "m = scripted(call('pct_change', a=10, b=11), call('pct_change', a=10, b=12), call('pct_change', a=10, b=11), call('pct_change', a=10, b=12), call('pct_change', a=10, b=11))",
     "call": "trace(run_harness('q', m, TOOLS, 4))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='HALL', date='2024-03-04'))", "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-04'), call('get_close', ticker='CORR', date='2024-03-15'), call('get_close', ticker='CORR', date='2024-03-29'), answer('3.21'))",
     "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('pct_change', a=1, b=2), call('pct_change', a=1, b=3), call('pct_change', a=1, b=2), call('pct_change', a=1, b=3), call('pct_change', a=1, b=2), call('pct_change', a=1, b=3))",
     "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='HALL', date='2024-03-04'), call('get_close', ticker='HALL', date='2024-03-15'), call('pct_change', a=31.1, b=29.8), answer('-4.18'))",
     "call": f"list(scorecard(run_harness('q', m, {A}), '-4.18', ['get_close', 'pct_change']))", "compare": "equal"},
    {"setup": "m = scripted(answer('101.25'))", "call": f"list(scorecard(run_harness('q', m, {A}), '101.25', ['get_close']))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-29'), answer('104.5'))",
     "call": f"list(scorecard(run_harness('q', m, {A}), '104.5', ['get_close']))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-04'), call('pct_change', a=1, b=2), call('get_close', ticker='CORR', date='2024-03-04'), call('pct_change', a=1, b=2), call('get_close', ticker='CORR', date='2024-03-04'), call('pct_change', a=1, b=2), answer('101.25'))",
     "call": f"list(scorecard(run_harness('q', m, {A}), '101.25', ['get_close']))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-04'), answer('104.5'))\n"
              "m2 = scripted(raw_call('get_price', '{\"ticker\": \"CORR\"}'), raw_call('get_close', '{\"ticker\": \"CORR\"}'), raw_call('get_price', '{\"ticker\": \"CORR\"}'), answer('none'))",
     "call": f"list(scorecard(run_harness('q', m, {A}), '101.25', ['get_close'])) + trace(run_harness('q', m2, {A}))", "compare": "equal"},
]
agent_examples = [
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-15'), answer('104.5'))",
     "call": f"trace(run_harness('q', m, {A}))", "compare": "equal"},
    {"setup": "m = scripted(call('get_close', ticker='CORR', date='2024-03-15'), answer('104.5'))",
     "call": f"list(scorecard(run_harness('q', m, {A}), '104.5', ['get_close']))", "compare": "equal"},
]
with_expects(AGENT_PRELUDE, AGENT_SOLUTION, agent_tests, DATA)
with_expects(AGENT_PRELUDE, AGENT_SOLUTION, agent_examples, DATA)

agent_widget = {
    "kind": "code", "language": "python", "starter": AGENT_STARTER, "solution": AGENT_SOLUTION, "prelude": AGENT_PRELUDE,
    "examples": agent_examples, "tests": agent_tests,
    "how": "Submit runs 15 hidden tests. Ten read runs through `trace`: an answer at once, good calls, a tool that fails, "
           "broken JSON, an unknown tool, the step cap and three kinds of repeated calls. Four score runs: a success, an "
           "answer with no tool call, a required tool that only failed, and a capped run. The last test scores a wrong "
           "answer, then traces two different tools called with the same arguments.",
    "mutants": mutants_of(AGENT_PRELUDE, AGENT_MUTANTS, agent_tests),
}

items.append({
    "id": "e-agent-harness", "difficulty": 5, "skills": ["llm-agents"], "tags": ["agent-loop"], "pace": 720,
    "title": "A harness with a scorecard",
    "prose": "A model is a function of the messages so far. It returns `{\"type\": \"answer\", \"text\": ...}` or "
             "`{\"type\": \"tool_call\", \"name\": ..., \"arguments\": <JSON text>}`. `TOOLS` maps a name to a Python "
             "function. `scripted(*replies)` builds a stand-in model, and `call`, `raw_call`, `answer` and `trace` help "
             "the tests.",
    "question": "Write `run_harness(question, model, tools, max_steps)`, returning `(status, messages)`. Append each reply as an "
                "assistant message and each tool's outcome as a `tool` message with the tool's `name`. The outcome is "
                "`{\"result\": value}`, or `{\"error\": text}` for an unknown name (its text lists the tool names), broken JSON or a tool that raises. Stop "
                "with `\"answered\"` on an answer, `\"repeating\"` once the last 3 calls match in name and arguments text, "
                "and `\"capped\"` after `max_steps` model calls. Then write `scorecard(run, expected, required)`, returning "
                "`(success, tool calls, errors)`. A run succeeds when it answered `expected` and every tool in `required` "
                "returned a result at least once.",
    "widget": agent_widget,
    "feedback": fb("The loop turns every failure into a message the model can read, and stops three ways. The scorecard "
                   "credits only answered runs whose required tools returned a result.",
                   "Read the first failing test.",
                   {"test-1": "Append every reply, the answer too, as `{\"role\": \"assistant\", \"content\": reply}`.",
                    "test-3": "Give each `tool` message the tool's `name` beside its `content`.",
                    "test-8": "The repeat check reads the last 3 calls after each one runs: the third identical call is made, "
                              "then the loop stops with `repeating`.",
                    "test-14": "A capped run never succeeds, whatever tools it used: success needs the status `answered`.",
                    "test-15": "The answer must equal `expected`: a run that used the right tools and answered wrongly is not a "
                               "success. And two calls repeat only when both the name and the arguments text match: compare the pair, "
                               "not the arguments alone.",
                    "test-2": "Append the reply as an `assistant` message, then the outcome as a `tool` message whose "
                              "`content` is a dict, `{\"result\": value}` on success.",
                    "test-4": "A tool that raises is not the end of the run: catch the exception and send its text back "
                              "as `{\"error\": ...}`, so the model can try again.",
                    "test-5": "Parse the arguments inside a check: text that is not valid JSON becomes an error result, "
                              "not an exception.",
                    "test-6": "Check the name before looking it up, and make the error list the real tool names, so the "
                              "model can correct its call.",
                    "test-7": "Count model calls, at most `max_steps` of them. Two calls repeat only when both the name and "
                              "the arguments text match.",
                    "test-10": "Only the last 3 calls in a row count as a loop: alternating calls never trigger it, and the "
                               "cap stops them.",
                    "test-11": "Count the `tool` messages for the second number, not the model's replies.",
                    "test-12": "A right answer is not enough: every tool in `required` must have returned a result.",
                    "test-13": "A required tool counts as used only when it returned a result; a call that came back as an "
                               "error does not."}),
    "explain": {"text": "A harness must never crash on a bad call: the error goes back to the model as the tool's result. "
                        "A run counts as a success only when it answers right and used the tools the task needs, so a "
                        "guess that happens to match fails."}})
