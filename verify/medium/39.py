"""Verify 1.39.medium: with z = Tx, W~_o = W_o T^{-1}, so rank (hence observability) is coordinate-independent."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.39.medium")


def obsv_sym(A, C):
    n = A.shape[0]
    blocks = [C]
    M = C
    for _ in range(n - 1):
        M = M * A
        blocks.append(M)
    return sp.Matrix.vstack(*blocks)


def obsv_np(A, C):
    n = A.shape[0]
    rows = [C]
    for _ in range(n - 1):
        rows.append(rows[-1] @ A)
    return np.vstack(rows)


# 1. Fully symbolic identity, n = 2, p = 1 and p = 2 (generic entries).
for p in (1, 2):
    n = 2
    A = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"a{i}{j}"))
    C = sp.Matrix(p, n, lambda i, j: sp.Symbol(f"c{i}{j}"))
    T = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"t{i}{j}"))
    Ti = T.inv()
    At, Ct = T * A * Ti, C * Ti
    diff = (obsv_sym(At, Ct) - obsv_sym(A, C) * Ti).applyfunc(sp.simplify)
    c.check(f"symbolic n=2,p={p}: W~_o - W_o T^-1 == 0 identically",
            diff == sp.zeros(n * p, n), f"nonzero entries={sum(1 for e in diff if e != 0)}")

# 2. Exact rational random instances n=3..5, p=1..3, including rank-deficient (unobservable) ones.
rng = np.random.default_rng(39)
exact_ok = 0
rank_ok = 0
wrong_formula_distinguished = 0
n_exact = 0
for trial in range(60):
    n = int(rng.integers(1, 6))
    p = int(rng.integers(1, 4))
    A = sp.Matrix(rng.integers(-3, 4, (n, n)).tolist())
    C = sp.Matrix(rng.integers(-2, 3, (p, n)).tolist())
    if trial % 3 == 0 and n >= 2:
        # force an unobservable pair: block-diagonal A, C blind to the second block
        k = n // 2
        A[:k, k:] = sp.zeros(k, n - k)
        A[k:, :k] = sp.zeros(n - k, k)
        C[:, k:] = sp.zeros(p, n - k)
    while True:
        T = sp.Matrix(rng.integers(-3, 4, (n, n)).tolist())
        if T.det() != 0:
            break
    Ti = T.inv()
    Wo = obsv_sym(A, C)
    Wt = obsv_sym(T * A * Ti, C * Ti)
    n_exact += 1
    exact_ok += int(Wt == Wo * Ti)
    rank_ok += int(Wt.rank() == Wo.rank())
    # the plausible mistake W_o T should generally differ (sanity that the test discriminates)
    if Wo * T != Wo * Ti:
        wrong_formula_distinguished += int(Wt != Wo * T)
c.check("exact rational instances (n=1..5, p=1..3): W~_o == W_o T^-1",
        exact_ok == n_exact, f"{exact_ok}/{n_exact}")
c.check("exact rational instances: rank W~_o == rank W_o (incl. forced unobservable pairs)",
        rank_ok == n_exact, f"{rank_ok}/{n_exact}")
c.check("discriminating power: W~_o != W_o T whenever W_o T != W_o T^-1",
        wrong_formula_distinguished > 0, f"distinguished in {wrong_formula_distinguished} cases")

# 3. Kernel transport: ker W~_o = T ker W_o (exact, on unobservable instances).
kern_ok = 0
kern_n = 0
for trial in range(30):
    n = int(rng.integers(2, 6))
    p = int(rng.integers(1, 3))
    k = int(rng.integers(1, n))
    A = sp.zeros(n, n)
    A[:k, :k] = sp.Matrix(rng.integers(-3, 4, (k, k)).tolist())
    A[k:, k:] = sp.Matrix(rng.integers(-3, 4, (n - k, n - k)).tolist())
    A[k:, :k] = sp.Matrix(rng.integers(-3, 4, (n - k, k)).tolist())  # lower-left coupling keeps second block unobservable
    C = sp.zeros(p, n)
    C[:, :k] = sp.Matrix(rng.integers(-2, 3, (p, k)).tolist())
    while True:
        T = sp.Matrix(rng.integers(-3, 4, (n, n)).tolist())
        if T.det() != 0:
            break
    Ti = T.inv()
    Wo = obsv_sym(A, C)
    Wt = obsv_sym(T * A * Ti, C * Ti)
    K = Wo.nullspace()
    Kt = Wt.nullspace()
    if not K:
        continue
    kern_n += 1
    TK = sp.Matrix.hstack(*[T * v for v in K])
    Ktm = sp.Matrix.hstack(*Kt) if Kt else sp.zeros(n, 0)
    same_span = (len(K) == len(Kt) and sp.Matrix.hstack(TK, Ktm).rank() == len(K)
                 and all((Wt * (T * v)).is_zero_matrix for v in K))
    kern_ok += int(same_span)
c.check("exact: ker W~_o == T ker W_o on unobservable pairs", kern_n > 0 and kern_ok == kern_n,
        f"{kern_ok}/{kern_n}")

# 4. Floating-point stress: 500 random instances with ill-conditioned T, rank equality via SVD.
fp_rank_ok = 0
max_rel = 0.0
N = 500
for trial in range(N):
    n = int(rng.integers(1, 7))
    p = int(rng.integers(1, 4))
    A = rng.standard_normal((n, n))
    C = rng.standard_normal((p, n))
    if trial % 2 == 0 and n >= 2:
        k = int(rng.integers(1, n))
        A[:k, k:] = 0.0
        C[:, k:] = 0.0
    U, _, Vt = np.linalg.svd(rng.standard_normal((n, n)))
    s = np.logspace(0, -rng.uniform(0, 3), n)
    T = U @ np.diag(s) @ Vt
    Ti = np.linalg.inv(T)
    Wo = obsv_np(A, C)
    Wt = obsv_np(T @ A @ Ti, C @ Ti)
    rel = np.linalg.norm(Wt - Wo @ Ti) / max(np.linalg.norm(Wo @ Ti), 1e-300)
    max_rel = max(max_rel, rel)
    tol = 1e-7
    r1 = np.linalg.matrix_rank(Wo, tol=tol * np.linalg.norm(Wo))
    r2 = np.linalg.matrix_rank(Wt, tol=tol * np.linalg.norm(Wt))
    fp_rank_ok += int(r1 == r2)
c.check("500 float instances (cond(T) up to 1e3): ||W~_o - W_o T^-1||/||W_o T^-1|| small",
        max_rel < 1e-8, f"max rel err={max_rel:.2e}")
c.check("500 float instances: numerical rank W~_o == rank W_o", fp_rank_ok == N, f"{fp_rank_ok}/{N}")

# 5. Independent physical check: output trajectories coincide, y(t) = C e^{At} x0 = C~ e^{A~t} (T x0),
#    and an unobservable initial state remains invisible after transformation.
n, p = 4, 2
A = rng.standard_normal((n, n)) * 0.5
A[:2, 2:] = 0.0
C = np.zeros((p, n))
C[:, :2] = rng.standard_normal((p, 2))
T = rng.standard_normal((n, n))
Ti = np.linalg.inv(T)
At, Ct = T @ A @ Ti, C @ Ti
x0 = rng.standard_normal(n)
ts = np.linspace(0, 3, 301)
err = max(np.linalg.norm(C @ expm(A * t) @ x0 - Ct @ expm(At * t) @ (T @ x0)) for t in ts)
c.check("simulation: y(t) identical in x and z coordinates", err < 1e-9, f"max err={err:.2e}")
xu = np.array([0, 0, 1.0, -2.0])  # unobservable direction in x-coords
yu = max(np.linalg.norm(Ct @ expm(At * t) @ (T @ xu)) for t in ts)
Wt = obsv_np(At, Ct)
c.check("simulation: T*(unobservable x0) produces zero output and lies in ker W~_o",
        yu < 1e-9 and np.linalg.norm(Wt @ (T @ xu)) < 1e-9, f"max|y|={yu:.2e}")

# 6. Limiting cases: T = I and T = alpha I (exact); n = 1 scalar case.
A = sp.Matrix([[0, 1, 0], [0, 0, 1], [-6, -11, -6]])
C = sp.Matrix([[1, 0, 0]])
Wo = obsv_sym(A, C)
I3 = sp.eye(3)
c.check("limit T=I: W~_o == W_o", obsv_sym(I3 * A * I3, C * I3) == Wo, "")
al = sp.Rational(7, 3)
c.check("limit T=alpha*I: W~_o == W_o/alpha (A unchanged, C scaled)",
        obsv_sym(A, C / al) == Wo / al and obsv_sym(A, C / al).rank() == 3, "")
a1, c1, t1 = sp.symbols("a c t", nonzero=True)
W1 = obsv_sym(sp.Matrix([[t1 * a1 / t1]]), sp.Matrix([[c1 / t1]]))
c.check("n=1: W~_o = c/t = W_o t^-1", sp.simplify(W1[0, 0] - c1 / t1) == 0, f"{W1}")

c.finish()
