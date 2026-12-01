#!/usr/bin/env python3
"""Syntax-tree shape of Python sources, for fresh-check.mjs (ENGINE-BACKLOG 1401).
Reads a JSON list of source strings on stdin; writes a JSON list, one entry per source: the pre-order list of node type names
(a docstring dropped, load/store contexts dropped), or null when the source does not parse. Identifiers, attribute names,
argument names and constants carry no text, so only the shape and the statement order remain."""
import ast, json, sys

SKIP = (ast.Load, ast.Store, ast.Del)

def shape(src):
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return None
    out = []
    def walk(n):
        if isinstance(n, SKIP):
            return
        out.append(type(n).__name__)
        body = getattr(n, 'body', None)
        kids = list(ast.iter_child_nodes(n))
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and isinstance(body, list) and body \
                and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], 'value', None), ast.Constant) and isinstance(body[0].value.value, str):
            kids = [k for k in kids if k is not body[0]]
        for k in kids:
            walk(k)
    walk(tree)
    return out

json.dump([shape(s) for s in json.load(sys.stdin)], sys.stdout)
