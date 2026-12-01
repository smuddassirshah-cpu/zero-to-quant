// Own wrong programs and correct alternatives for every code widget of least-squares levels 1 to 3.
// usage: node progs.mjs <app dir> <pkgs dir>
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const APP = path.resolve(process.argv[2]), PKGS = path.resolve(process.argv[3]);
const { makeRunner } = await import(pathToFileURL(path.join(APP, 'tools/code-runner.mjs')).href);
const C = (f) => JSON.parse(fs.readFileSync(path.join(APP, 'content/courses/least-squares', f), 'utf8'));
const H = 'import numpy as np\n\n';
const W = [
  { name: 'l8 screens[9] ls_qr', spec: C('l8-qr.json').screens[9].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def ls_qr(A, b):\n    return (\n',
    'wrong: Q @ b': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    rhs = Q @ b\n    return np.linalg.solve(R, rhs)\n',
    'wrong: R @ rhs': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    return R @ (Q.T @ b)\n',
    'wrong: divide by diag(R) only': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    return (Q.T @ b) / np.diag(R)\n',
    'wrong: solve(R.T, rhs)': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    return np.linalg.solve(R.T, Q.T @ b)\n',
    'alt: normal equations': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    return np.linalg.solve(A.T @ A, A.T @ b)\n',
    'alt: lstsq': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    return np.linalg.lstsq(A, b, rcond=None)[0]\n',
    'alt: hand back-substitution': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    c = Q.T @ b\n    n = len(c); x = np.zeros(n)\n    for i in range(n - 1, -1, -1):\n        x[i] = (c[i] - R[i, i+1:] @ x[i+1:]) / R[i, i]\n    return x\n',
    'alt: inv(R) @ rhs, returns list': H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n    return list(np.linalg.inv(R) @ Q.T @ b)\n',
  } },
  { name: 'l12 screens[1] design', spec: C('l12-beta-by-hand.json').screens[1].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def design(rm):\n    A = np.column_stack([np.ones(len(rm)), rm]\n    return A\n',
    'wrong: columns swapped': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.column_stack([rm, np.ones(len(rm))])\n',
    'wrong: vstack (2 by n)': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.vstack([np.ones(len(rm)), rm])\n',
    'wrong: no ones column': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return rm.reshape(-1, 1)\n',
    'wrong: ones(3) hard-coded': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.column_stack([np.ones(3), rm])\n',
    'alt: vstack then T': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.vstack([np.ones(len(rm)), rm]).T\n',
    'alt: list comprehension': H + 'def design(rm):\n    return np.array([[1.0, float(r)] for r in rm])\n',
    'alt: ones_like and c_': H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.c_[np.ones_like(rm), rm]\n',
  } },
  { name: 'l12 screens[2] fit', spec: C('l12-beta-by-hand.json').screens[2].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def fit(rm, rs):\n    xhat = np.linalg.solve(A.T @ A, A.T @ y\n    return xhat\n',
    'wrong: no ones column': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = rm.reshape(-1, 1)\n    return np.linalg.solve(A.T @ A, A.T @ y)\n',
    'wrong: returns [beta, alpha]': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), rm])\n    return np.linalg.solve(A.T @ A, A.T @ y)[::-1]\n',
    'wrong: solve(A.T @ A, y)': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), rm])\n    return np.linalg.solve(A.T @ A, y)\n',
    'wrong: regress rm on rs': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), y])\n    return np.linalg.solve(A.T @ A, A.T @ rm)\n',
    'alt: inv': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), rm])\n    return np.linalg.inv(A.T @ A) @ A.T @ y\n',
    'alt: lstsq': H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), rm])\n    return np.linalg.lstsq(A, y, rcond=None)[0]\n',
    'alt: polyfit reversed': H + 'def fit(rm, rs):\n    b, a = np.polyfit(np.array(rm, dtype=float), np.array(rs, dtype=float), 1)\n    return np.array([a, b])\n',
    'alt: centred formula': H + 'def fit(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    dx = x - x.mean(); b = dx @ (y - y.mean()) / (dx @ dx)\n    return [y.mean() - b * x.mean(), b]\n',
  } },
  { name: 'l12 screens[3] beta_cov', spec: C('l12-beta-by-hand.json').screens[3].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def beta_cov(rm, rs):\n    return (dx @ dy / (dx @ dx)\n',
    'wrong: uncentred': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    return (x @ y) / (x @ x)\n',
    'wrong: divide by dy @ dy': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    dx = x - x.mean(); dy = y - y.mean()\n    return (dx @ dy) / (dy @ dy)\n',
    'wrong: np.cov over np.var (ddof mix)': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    return np.cov(y, x)[0, 1] / np.var(x)\n',
    'wrong: only y centred, divided by x @ x': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    dy = y - y.mean()\n    return (x @ dy) / (x @ x)\n',
    'alt: np.cov with matching ddof': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    return np.cov(y, x)[0, 1] / np.var(x, ddof=1)\n',
    'alt: dx @ y (only x centred)': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    dx = x - x.mean()\n    return (dx @ y) / (dx @ dx)\n',
    'alt: np.sum form': H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    dx = x - x.mean(); dy = y - y.mean()\n    return np.sum(dx * dy) / np.sum(dx ** 2)\n',
  } },
  { name: 'l12 screens[5] r_squared', spec: C('l12-beta-by-hand.json').screens[5].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def r_squared(rm, rs):\n    return 1 - (resid @ resid / (dy @ dy)\n',
    'wrong: ratio not subtracted from 1': H + 'def r_squared(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x]); xhat = np.linalg.solve(A.T @ A, A.T @ y)\n    resid = y - A @ xhat; dy = y - y.mean()\n    return (resid @ resid) / (dy @ dy)\n',
    'wrong: resid = A @ xhat': H + 'def r_squared(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x]); xhat = np.linalg.solve(A.T @ A, A.T @ y)\n    resid = A @ xhat; dy = y - y.mean()\n    return 1 - (resid @ resid) / (dy @ dy)\n',
    'wrong: total not centred (y @ y)': H + 'def r_squared(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x]); xhat = np.linalg.solve(A.T @ A, A.T @ y)\n    resid = y - A @ xhat\n    return 1 - (resid @ resid) / (y @ y)\n',
    'wrong: resid = y - xhat[1] * x (alpha left out)': H + 'def r_squared(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x]); xhat = np.linalg.solve(A.T @ A, A.T @ y)\n    resid = y - xhat[1] * x; dy = y - y.mean()\n    return 1 - (resid @ resid) / (dy @ dy)\n',
    'alt: squared correlation': H + 'def r_squared(rm, rs):\n    return np.corrcoef(np.array(rm, dtype=float), np.array(rs, dtype=float))[0, 1] ** 2\n',
    'alt: explained over total': H + 'def r_squared(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x]); xhat = np.linalg.solve(A.T @ A, A.T @ y)\n    f = A @ xhat - y.mean(); dy = y - y.mean()\n    return (f @ f) / (dy @ dy)\n',
  } },
  { name: 'l12 screens[9] two_betas', spec: C('l12-beta-by-hand.json').screens[9].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def two_betas(rm, rs1, rs2):\n    return [1, 2\n',
    'wrong: returns intercepts X[0]': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float); A = np.column_stack([np.ones(len(x)), x])\n    Y = np.column_stack([rs1, rs2])\n    return np.linalg.solve(A.T @ A, A.T @ Y)[0]\n',
    'wrong: returns first column X[:, 1] of wrong axis (alpha2, beta2)': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float); A = np.column_stack([np.ones(len(x)), x])\n    Y = np.column_stack([rs1, rs2])\n    return np.linalg.solve(A.T @ A, A.T @ Y)[:, 1]\n',
    'wrong: stock 2 first': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float); A = np.column_stack([np.ones(len(x)), x])\n    Y = np.column_stack([rs2, rs1])\n    return np.linalg.solve(A.T @ A, A.T @ Y)[1]\n',
    'wrong: no ones column': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float)\n    return [x @ np.array(rs1, dtype=float) / (x @ x), x @ np.array(rs2, dtype=float) / (x @ x)]\n',
    'alt: two separate fits': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float); A = np.column_stack([np.ones(len(x)), x])\n    out = []\n    for r in (rs1, rs2):\n        out.append(np.linalg.solve(A.T @ A, A.T @ np.array(r, dtype=float))[1])\n    return out\n',
    'alt: centred formula, tuple': H + 'def two_betas(rm, rs1, rs2):\n    x = np.array(rm, dtype=float); dx = x - x.mean()\n    return tuple(dx @ np.array(r, dtype=float) / (dx @ dx) for r in (rs1, rs2))\n',
  } },
  { name: 'homework-3 items[3] ols', spec: C('homework-3.json').items[3].widget, progs: {
    'STARTER': null,
    'syntax error (load failure)': H + 'def ols(factors, y):\n    return np.linalg.solve(A.T @ A, A.T @ y\n',
    'wrong: no ones column': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.array(f, dtype=float) for f in factors])\n    return np.linalg.solve(A.T @ A, A.T @ y)\n',
    'wrong: first factor only': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.ones(len(y)), np.array(factors[0], dtype=float)])\n    return np.linalg.solve(A.T @ A, A.T @ y)\n',
    'wrong: one fit per factor, betas joined': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float); out = None\n    for f in factors:\n        A = np.column_stack([np.ones(len(y)), np.array(f, dtype=float)])\n        x = np.linalg.solve(A.T @ A, A.T @ y)\n        out = [x[0], x[1]] if out is None else out + [x[1]]\n    return out\n',
    'wrong: ones column last': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.array(f, dtype=float) for f in factors] + [np.ones(len(y))])\n    return np.linalg.solve(A.T @ A, A.T @ y)\n',
    'wrong: np.array(factors) used as A with ones row (rows not columns)': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.vstack([np.ones(len(y))] + [np.array(f, dtype=float) for f in factors])\n    return np.linalg.solve(A.T @ A, A.T @ y)\n',
    'alt: lstsq': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.ones(len(y))] + [np.array(f, dtype=float) for f in factors])\n    return np.linalg.lstsq(A, y, rcond=None)[0]\n',
    'alt: QR': H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.vstack([np.ones(len(y))] + [np.array(f, dtype=float) for f in factors]).T\n    Q, R = np.linalg.qr(A)\n    return np.linalg.solve(R, Q.T @ y)\n',
  } },
];
const PO = (body) => H + 'def project_out(F, s):\n    F = np.array(F, dtype=float)\n    s = np.array(s, dtype=float)\n' + body;
const RANK = '    if np.linalg.matrix_rank(F) < F.shape[1]:\n        raise ValueError("dependent")\n';
W.push({ name: 'homework-2 items[9] project_out', spec: C('homework-2.json').items[9].widget, progs: {
  'STARTER': null,
  'syntax error (load failure)': H + 'def project_out(F, s):\n    return (P, fitted\n',
  'wrong(test-1 line): neutral = fitted - s': PO(RANK + '    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, fitted - s\n'),
  'wrong(test-2 line): fitted = factor weights': PO(RANK + '    x = np.linalg.solve(F.T @ F, F.T @ s)\n    P = F @ np.linalg.inv(F.T @ F) @ F.T\n    return P, x, s - F @ x\n'),
  'wrong(test-3 line): P = Q.T @ Q': PO(RANK + '    Q, R = np.linalg.qr(F); P = Q.T @ Q\n    x = np.linalg.lstsq(F, s, rcond=None)[0]\n    return P, F @ x, s - F @ x\n'),
  'wrong(test-4 line): only the first two factors used throughout': PO(RANK + '    G = F[:, :2]\n    Q, R = np.linalg.qr(G); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-5 line): fitted from first two factors, neutral from all': PO(RANK + '    Q, R = np.linalg.qr(F); P = Q @ Q.T\n    Q2, R2 = np.linalg.qr(F[:, :2])\n    return P, Q2 @ Q2.T @ s, s - P @ s\n'),
  'wrong(test-6 line?): neutral right to 5e-10 but not exactly': PO(RANK + '    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, (s - fitted) + 5e-10\n'),
  'wrong(test-7 line): P from the first two columns only, fitted and neutral from all': PO(RANK + '    Q, R = np.linalg.qr(F)\n    Q2, R2 = np.linalg.qr(F[:, :2]) if F.shape[1] > 1 else (Q, R)\n    P = Q2 @ Q2.T\n    fitted = Q @ Q.T @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-7?): P = F @ inv(F.T F) (transpose missing; not square)': PO(RANK + '    Q, R = np.linalg.qr(F); fitted = Q @ Q.T @ s\n    P = F @ np.linalg.inv(F.T @ F)\n    return P, fitted, s - fitted\n'),
  'wrong(test-7?): P = F F^T scaled to match sector blocks': PO(RANK + '    Q, R = np.linalg.qr(F); fitted = Q @ Q.T @ s\n    G = F[:, 1:] if F.shape[1] > 1 else F\n    P = Q @ Q.T if F.shape[1] < 3 else Q @ Q.T + 0.01\n    return P, fitted, s - fitted\n'),
  'wrong(test-8 line): P = Q @ Q.T from the complete QR mode missing .T in square case': PO(RANK + '    Q, R = np.linalg.qr(F); fitted = Q @ Q.T @ s\n    P = Q @ Q.T if F.shape[0] != F.shape[1] else Q @ Q\n    return P, fitted, s - fitted\n'),
  'wrong(test-9 line): no rank check at all (QR)': PO('    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-9 line): no rank check, normal equations with inv': PO('    P = F @ np.linalg.inv(F.T @ F) @ F.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-10 line): det(F.T F) == 0 test': PO('    if np.linalg.det(F.T @ F) == 0:\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-11 line): rank compared with min(shape)': PO('    if np.linalg.matrix_rank(F) < min(F.shape):\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-12 line): refuses a single column': PO(RANK + '    if F.shape[1] < 2:\n        raise ValueError("need two factors")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-13 line): refuses when det(F.T F) < 1e-3': PO('    if F.shape[1] > F.shape[0] or abs(np.linalg.det(F.T @ F)) < 1e-3:\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-13/14): refuses when cond(F) > 100': PO(RANK + '    if np.linalg.cond(F) > 100:\n        raise ValueError("ill conditioned")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'wrong(test-14 line): refuses pairwise correlation above 0.99': PO(RANK + '    k = F.shape[1]\n    for i in range(k):\n        for j in range(i + 1, k):\n            if F[:, i].std() > 0 and F[:, j].std() > 0 and abs(np.corrcoef(F[:, i], F[:, j])[0, 1]) > 0.99:\n                raise ValueError("too correlated")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T\n    return P, P @ s, s - P @ s\n'),
  'alt: taught formula P = F inv(F.T F) F.T': PO(RANK + '    P = F @ np.linalg.inv(F.T @ F) @ F.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'alt: taught formula with solve': PO(RANK + '    P = F @ np.linalg.solve(F.T @ F, F.T); fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'alt: pinv': PO(RANK + '    P = F @ np.linalg.pinv(F); fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'alt: lstsq for fitted, QR for P, rank from lstsq': PO('    x, res, rank, sv = np.linalg.lstsq(F, s, rcond=None)\n    if rank < F.shape[1]:\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = F @ x\n    return P, fitted, s - fitted\n'),
  'alt: Gram-Schmidt by hand with a zero-leftover test': PO('    qs = []\n    for a in F.T:\n        e = a.copy()\n        for q in qs:\n            e = e - (a @ q) * q\n        for q in qs:\n            e = e - (e @ q) * q\n        if np.linalg.norm(e) <= 1e-10 * max(1.0, np.linalg.norm(a)):\n            raise ValueError("dependent")\n        qs.append(e / np.linalg.norm(e))\n    Q = np.column_stack(qs); P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'alt: rank by diagonal of R': PO('    if F.shape[1] > F.shape[0]:\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F)\n    d = np.abs(np.diag(R))\n    if d.min() <= 1e-10 * d.max():\n        raise ValueError("dependent")\n    P = Q @ Q.T; fitted = P @ s\n    return P, fitted, s - fitted\n'),
  'alt: returns lists not arrays': PO(RANK + '    Q, R = np.linalg.qr(F); P = Q @ Q.T; fitted = P @ s\n    return P.tolist(), fitted.tolist(), (s - fitted).tolist()\n'),
} });
const runner = makeRunner({ pkgs: PKGS, root: APP, jobs: 1 });
for (const w of W) {
  console.log('## ' + w.name + ' (' + w.spec.tests.length + ' tests)');
  const sol = await runner.grade(w.spec, w.spec.solution, 'tests');
  console.log('  SOLUTION -> ' + (sol.ok ? 'passes all' : sol.key));
  for (const [n, src] of Object.entries(w.progs)) {
    const r = await runner.grade(w.spec, src == null ? w.spec.starter : src, 'tests');
    const first = r.rows.findIndex((x) => !x.ok);
    const why = r.ok ? '' : r.error ? String(r.error).split('\n').slice(-1)[0] : String(r.rows[first].error || ('got ' + r.rows[first].actual)).split('\n').slice(-1)[0];
    console.log('  ' + n + ' -> ' + (r.ok ? 'PASSES ALL' : r.key) + (why ? '  [' + why.slice(0, 110) + ']' : ''));
  }
}
await runner.close();
