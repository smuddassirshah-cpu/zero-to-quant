"""Check that each printed working line adds up: in every `$a + b + c = t$` span of a solution, the terms must sum to t.

A span is read as a chain split on `=`; a part counts as a sum when, after its last `\\approx`, it holds only numbers,
signs, spaces and brackets with at least two terms. Its printed total is the leading number of the next part. Spans with
fractions, products or functions are not sums and are skipped. Used by the fluency-ai number scripts.
"""
import re
from decimal import Decimal

SUM = re.compile(r'^[\d\s+\-.()]+$')
TERM = re.compile(r'([+-]?)\s*(\d+(?:\.\d+)?)')
LEAD = re.compile(r'^\s*(-?\d+(?:\.\d+)?)')


def terms(text):
    text = text.replace('(', '').replace(')', '')
    text = re.sub(r'\+\s*-', '-', text)
    text = re.sub(r'-\s*-', '+', text)
    return [Decimal(('-' if s == '-' else '') + n) for s, n in TERM.findall(text)]


def sums_of(line):
    """Yield (terms, printed_total) for every addition printed in the line."""
    for span in re.findall(r'\$([^$]*)\$', line):
        parts = span.split('=')
        for left, right in zip(parts, parts[1:]):
            expr = left.split('\\approx')[-1]
            m = LEAD.match(right.split('\\approx')[0])
            if not SUM.match(expr) or not m:
                continue
            t = terms(expr)
            if len(t) >= 2:
                yield t, Decimal(m.group(1))


def check_addup(ck, label, lines):
    for line in lines:
        for t, total in sums_of(line):
            ck.checked += 1
            if sum(t) != total:
                ck.fail('%s: printed terms %s add to %s, the line prints %s' % (label, [str(x) for x in t], sum(t), total))
