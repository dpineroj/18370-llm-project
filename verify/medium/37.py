"""Verify 1.37.medium: W_r^{-1} is upper-triangular Toeplitz with T_ij = a_{j-i} (a_0=1)."""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.37.medium")


def canon(avec):
    n = len(avec)
    A = sp.zeros(n, n)
    for j in range(n):
        A[0, j] = -avec[j]
    for i in range(1, n):
        A[i, i - 1] = 1
    B = sp.zeros(n, 1)
    B[0] = 1
    return A, B


def reach(A, B):
    n = A.shape[0]
    cols = [B]
    for _ in range(n - 1):
        cols.append(A * cols[-1])
    return sp.Matrix.hstack(*cols)


def claimed_T(avec):
    n = len(avec)
    al = [1] + list(avec)
    return sp.Matrix(n, n, lambda i, j: al[j - i] if j >= i else 0)


# Exact symbolic inversion (independent: sympy .inv()) for n=1..6
for n in range(1, 7):
    a = sp.symbols(f"a1:{n + 1}")
    A, B = canon(a)
    W = reach(A, B)
    Winv = sp.simplify(W.inv())
    diff = sp.simplify(Winv - claimed_T(a))
    c.check(f"n={n}: sympy W_r^-1 equals claimed Toeplitz T", diff == sp.zeros(n, n), f"det W={sp.simplify(W.det())}")
    # structural properties read directly from the computed inverse
    upper = all(Winv[i, j] == 0 for i in range(n) for j in range(i))
    diag1 = all(Winv[i, i] == 1 for i in range(n))
    toe = all(sp.simplify(Winv[i, i + k] - a[k - 1]) == 0 for k in range(1, n) for i in range(n - k))
    c.check(f"n={n}: computed inverse has zeros below diag, ones on diag, a_j on jth superdiag",
            upper and diag1 and toe, "")

# Explicit n=4 matrix as written in the answer
a1, a2, a3, a4 = sp.symbols("a1:5")
A4, B4 = canon((a1, a2, a3, a4))
W4 = reach(A4, B4)
T4_written = sp.Matrix([[1, a1, a2, a3], [0, 1, a1, a2], [0, 0, 1, a1], [0, 0, 0, 1]])
c.check("n=4 written matrix: W_r * T = I and T * W_r = I",
        sp.simplify(W4 * T4_written - sp.eye(4)) == sp.zeros(4, 4) and sp.simplify(T4_written * W4 - sp.eye(4)) == sp.zeros(4, 4),
        f"W_r(n=4)={W4.tolist()}")
c.check("n=4: a4 does not appear in W_r^-1 (only a1..a3)", a4 not in sp.simplify(W4.inv()).free_symbols,
        f"free symbols={sp.simplify(W4.inv()).free_symbols}")

# Proof lemmas: A e_j = -a_j e1 + e_{j+1} and v_{j+1} = A v_j + a_j B
n = 5
a = sp.symbols("a1:6")
A, B = canon(a)
E = sp.eye(n)
lem = all(sp.simplify(A * E[:, j] - (-a[j] * E[:, 0] + E[:, j + 1])) == sp.zeros(n, 1) for j in range(n - 1))
c.check("lemma A e_j = -a_j e_1 + e_{j+1} (n=5, j<n)", lem, "")
W = reach(A, B)
T = claimed_T(a)
V = W * T
rec = all(sp.simplify(V[:, j + 1] - (A * V[:, j] + a[j] * B)) == sp.zeros(n, 1) for j in range(n - 1))
c.check("recursion v_{j+1} = A v_j + a_j B (n=5)", rec, "")

# Random numeric instances (independent numpy inversion), including edge cases
rng = np.random.default_rng(37)
worst = 0.0
count = 0
for trial in range(400):
    n = int(rng.integers(1, 9))
    kind = trial % 4
    if kind == 0:
        av = rng.normal(0, 1, n)
    elif kind == 1:
        av = rng.normal(0, 1e3, n)
    elif kind == 2:
        av = np.zeros(n); av[rng.integers(0, n)] = rng.normal()
    else:
        av = rng.integers(-3, 4, n).astype(float)
    An = np.zeros((n, n)); An[0, :] = -av
    for i in range(1, n):
        An[i, i - 1] = 1
    Bn = np.zeros(n); Bn[0] = 1
    cols = [Bn]
    for _ in range(n - 1):
        cols.append(An @ cols[-1])
    Wn = np.column_stack(cols)
    al = np.concatenate([[1.0], av])
    Tn = np.array([[al[j - i] if j >= i else 0.0 for j in range(n)] for i in range(n)])
    # residual of W*T - I relative to scale
    res = np.max(np.abs(Wn @ Tn - np.eye(n))) / max(1.0, np.max(np.abs(Wn)) * np.max(np.abs(Tn)))
    worst = max(worst, res)
    count += 1
c.check("400 random numeric instances (n=1..8, incl. large/zero/integer a): W_r T = I", worst < 1e-12,
        f"worst scaled residual={worst:.2e} over {count}")

# Counter-test: a wrong candidate (lower-triangular / sign-flipped) must fail
av = (2, -1, 3, 5)
A, B = canon(av)
W = reach(A, B)
wrong = claimed_T([-x for x in av])
c.check("sanity: sign-flipped Toeplitz is NOT the inverse (check is discriminating)",
        W * wrong != sp.eye(4), "")

# Limiting cases
A, B = canon((0, 0, 0, 0))
c.check("limit a=0: A is pure shift, W_r = I and T = I", reach(A, B) == sp.eye(4) and claimed_T((0, 0, 0, 0)) == sp.eye(4), "")
c.check("limit n=1: W_r=[1], T=[1]", reach(*canon((7,))) == sp.Matrix([[1]]) and claimed_T((7,)) == sp.Matrix([[1]]), "")
# W_r is unit lower triangular, det=1 always (reachability holds for any a)
a = sp.symbols("a1:7")
Wg = reach(*canon(a))
c.check("det W_r = 1 for generic a (n=6) -> always reachable", sp.simplify(Wg.det()) == 1, "")

c.finish()
