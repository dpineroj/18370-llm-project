"""Verify 1.40.medium: T = Wtilde_o^{-1} W_o gives T A T^{-1} = A_o, C T^{-1} = C_o; B_o = T B, D_o = D; T unique."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import null_space

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.40.medium")
rng = np.random.default_rng(1240)


def obs_form(a):
    """Build A_o, C_o from coefficient list a = [a1..an] per the PROBLEM statement (not the answer)."""
    n = len(a)
    Ao = np.zeros((n, n))
    Ao[:, 0] = -np.asarray(a, dtype=float)
    for i in range(n - 1):
        Ao[i, i + 1] = 1.0
    Co = np.zeros((1, n))
    Co[0, 0] = 1.0
    return Ao, Co


def obsv(A, C):
    n = A.shape[0]
    rows = [C]
    for _ in range(n - 1):
        rows.append(rows[-1] @ A)
    return np.vstack(rows)


def claimed_T(A, C):
    a = np.poly(A)[1:]
    Ao, Co = obs_form(a)
    return np.linalg.solve(obsv(Ao, Co), obsv(A, C)), Ao, Co


def solve_T_kron(A, C, Ao, Co):
    """Independent: solve the linear equations T A - A_o T = 0, C_o T = C directly (vec form)."""
    n = A.shape[0]
    I = np.eye(n)
    # vec(T A) = (A^T kron I) vec T ; vec(A_o T) = (I kron A_o) vec T ; vec(C_o T) = (I kron C_o) vec T
    M1 = np.kron(A.T, I) - np.kron(I, Ao)
    M2 = np.kron(I, Co)
    M = np.vstack([M1, M2])
    rhs = np.concatenate([np.zeros(n * n), C.reshape(-1, order="F")])
    sol, *_ = np.linalg.lstsq(M, rhs, rcond=None)
    resid = np.linalg.norm(M @ sol - rhs)
    nulldim = null_space(M).shape[1]
    return sol.reshape((n, n), order="F"), resid, nulldim


# ---------------------------------------------------------------- 1. symbolic: det(sI-A_o) and Wtilde structure
s = sp.symbols("s")
ok_char, ok_tri = True, True
for n in range(1, 7):
    a = sp.symbols(f"a1:{n + 1}")
    Ao = sp.zeros(n, n)
    for i in range(n):
        Ao[i, 0] = -a[i]
        if i < n - 1:
            Ao[i, i + 1] = 1
    Co = sp.zeros(1, n)
    Co[0, 0] = 1
    lam = s**n + sum(a[k] * s ** (n - 1 - k) for k in range(n))
    if sp.expand((s * sp.eye(n) - Ao).det(method="berkowitz") - lam) != 0:
        ok_char = False
    W = Co
    row = Co
    for _ in range(n - 1):
        row = row * Ao
        W = W.col_join(row)
    W = W.applyfunc(sp.expand)
    lower_unit = all(W[i, i] == 1 for i in range(n)) and all(W[i, j] == 0 for i in range(n) for j in range(i + 1, n))
    if not (lower_unit and sp.expand(W.det()) == 1):
        ok_tri = False
c.check("symbolic n=1..6: det(sI-A_o) == s^n+a1 s^(n-1)+...+an exactly", ok_char, "sympy berkowitz")
c.check("symbolic n=1..6: Wtilde_o unit lower triangular, det = 1 for all a", ok_tri, "generic symbolic a_k")

# ---------------------------------------------------------------- 2. random numeric instances
worst_sim, worst_C, worst_kron, worst_unique, worst_tf = 0.0, 0.0, 0.0, 0, 0.0
count = 0
for trial in range(300):
    n = int(rng.integers(1, 8))
    m = int(rng.integers(1, 4))
    kind = trial % 4
    if kind == 0:
        A = rng.standard_normal((n, n))
    elif kind == 1:  # repeated eigenvalues, defective (Jordan) -- still observable possible with single output
        A = np.diag(np.full(n, rng.standard_normal())) + np.diag(np.ones(n - 1), 1)
        Q = rng.standard_normal((n, n))
        A = Q @ A @ np.linalg.inv(Q)
    elif kind == 2:  # integer matrices with possibly zero coefficients
        A = rng.integers(-3, 4, (n, n)).astype(float)
    else:  # badly scaled
        A = rng.standard_normal((n, n)) * 10.0 ** rng.uniform(-1, 1)
    C = rng.standard_normal((1, n))
    B = rng.standard_normal((n, m))
    D = rng.standard_normal((1, m))
    Wo = obsv(A, C)
    if np.linalg.cond(Wo) > 1e7:
        continue
    count += 1
    T, Ao, Co = claimed_T(A, C)
    Ti = np.linalg.inv(T)
    sc = 1 + np.linalg.norm(A)
    worst_sim = max(worst_sim, np.linalg.norm(T @ A @ Ti - Ao) / (sc * np.linalg.cond(T)))
    worst_C = max(worst_C, np.linalg.norm(C @ Ti - Co) / np.linalg.cond(T))
    Tk, resid, nd = solve_T_kron(A, C, Ao, Co)
    worst_kron = max(worst_kron, np.linalg.norm(Tk - T) / np.linalg.norm(T))
    worst_unique = max(worst_unique, nd)
    # transfer function invariance at random complex points: C(sI-A)^{-1}B + D vs C_o(sI-A_o)^{-1}(TB) + D
    for sv in rng.standard_normal(5) + 1j * rng.standard_normal(5) * 3:
        G1 = C @ np.linalg.solve(sv * np.eye(n) - A, B) + D
        G2 = Co @ np.linalg.solve(sv * np.eye(n) - Ao, T @ B) + D
        worst_tf = max(worst_tf, np.linalg.norm(G1 - G2) / (1 + np.linalg.norm(G1)))
c.check("random instances used", count >= 200, f"{count} well-conditioned instances")
c.check("T A T^{-1} == A_o (random, incl. defective/integer/scaled A)", worst_sim < 1e-9, f"worst scaled err {worst_sim:.2e}")
c.check("C T^{-1} == C_o (random)", worst_C < 1e-9, f"worst scaled err {worst_C:.2e}")
c.check("independent Kronecker solve of {TA=A_oT, C_oT=C} equals claimed T", worst_kron < 1e-6, f"worst rel diff {worst_kron:.2e}")
c.check("uniqueness: homogeneous system TA=A_oT, C_oT=0 has only T=0", worst_unique == 0, f"max null dim {worst_unique}")
c.check("transfer function with (A_o, TB, C_o, D) equals original (D unchanged)", worst_tf < 1e-8, f"worst rel err {worst_tf:.2e}")

# ---------------------------------------------------------------- 3. exact sympy instance
As = sp.Matrix([[1, 2, 0, -1], [0, -3, 1, 2], [4, 0, 1, 0], [1, 1, -2, 0]])
Cs = sp.Matrix([[1, -1, 2, 3]])
Bs = sp.Matrix([[1, 0], [2, 1], [0, -1], [3, 2]])
n = 4
p = sp.Poly((s * sp.eye(n) - As).det(), s).all_coeffs()[1:]
Aos = sp.zeros(n, n)
for i in range(n):
    Aos[i, 0] = -p[i]
    if i < n - 1:
        Aos[i, i + 1] = 1
Cos = sp.Matrix([[1, 0, 0, 0]])


def obsv_s(A, C):
    W = C
    r = C
    for _ in range(A.shape[0] - 1):
        r = r * A
        W = W.col_join(r)
    return W


Ts = obsv_s(Aos, Cos).inv() * obsv_s(As, Cs)
c.check("exact rational instance: T A T^{-1} - A_o == 0", (Ts * As * Ts.inv() - Aos).applyfunc(sp.simplify) == sp.zeros(n, n), f"char coeffs {p}")
c.check("exact rational instance: C T^{-1} - C_o == 0", (Cs * Ts.inv() - Cos).applyfunc(sp.simplify) == sp.zeros(1, n), f"det T = {Ts.det()}")
Gs1 = (Cs * (s * sp.eye(n) - As).inv() * Bs).applyfunc(sp.cancel)
Gs2 = (Cos * (s * sp.eye(n) - Aos).inv() * (Ts * Bs)).applyfunc(sp.cancel)
c.check("exact instance: transfer matrices identical with B_o = T B", (Gs1 - Gs2).applyfunc(sp.simplify) == sp.zeros(1, 2), str(Gs1[0]))

# ---------------------------------------------------------------- 4. time simulation
n, m = 5, 2
A = rng.standard_normal((n, n)) - 1.5 * np.eye(n)
B = rng.standard_normal((n, m))
C = rng.standard_normal((1, n))
D = rng.standard_normal((1, m))
x0 = rng.standard_normal(n)
T, Ao, Co = claimed_T(A, C)
Bo = T @ B
u = lambda t: np.array([np.sin(2 * t), np.sign(np.cos(t)) * 0.5 + t * 0.1])  # noqa: E731
tt = np.linspace(0, 8, 2001)
sx = solve_ivp(lambda t, x: A @ x + B @ u(t), (0, 8), x0, t_eval=tt, rtol=1e-11, atol=1e-12, max_step=0.01)
sz = solve_ivp(lambda t, z: Ao @ z + Bo @ u(t), (0, 8), T @ x0, t_eval=tt, rtol=1e-11, atol=1e-12, max_step=0.01)
U = np.array([u(t) for t in tt]).T
y1 = (C @ sx.y + D @ U).ravel()
y2 = (Co @ sz.y + D @ U).ravel()
c.check("time simulation: y(t) identical in x and z=Tx coordinates (z0=Tx0, B_o=TB, D_o=D)", np.max(np.abs(y1 - y2)) < 1e-6 * (1 + np.max(np.abs(y1))), f"max |dy| {np.max(np.abs(y1 - y2)):.2e}")
c.check("time simulation: z(t) = T x(t) along trajectory", np.max(np.abs(T @ sx.y - sz.y)) < 1e-5 * (1 + np.max(np.abs(sz.y))), f"max |dz| {np.max(np.abs(T @ sx.y - sz.y)):.2e}")

# ---------------------------------------------------------------- 5. limiting / special cases
# n = 1: A = [alpha], C = [c]; A_o = [alpha], T must be c
alpha, cc = -2.7, 3.1
T1, Ao1, _ = claimed_T(np.array([[alpha]]), np.array([[cc]]))
c.check("limit n=1: T = C (scalar), A_o = A", abs(T1[0, 0] - cc) < 1e-12 and abs(Ao1[0, 0] - alpha) < 1e-12, f"T={T1[0, 0]}, Ao={Ao1[0, 0]}")
# A already in observable form: T must be identity
a = rng.standard_normal(4)
Ao4, Co4 = obs_form(a)
T4, _, _ = claimed_T(Ao4, Co4)
c.check("limit: system already in observable canonical form gives T = I", np.allclose(T4, np.eye(4), atol=1e-10), f"|T-I|={np.linalg.norm(T4 - np.eye(4)):.1e}")
# unobservable: no invertible T can exist; check Kronecker system admits no invertible solution
Au = np.diag([1.0, 2.0, 3.0])
Cu = np.array([[1.0, 1.0, 0.0]])
Aou, Cou = obs_form(np.poly(Au)[1:])
n3 = 3
I3 = np.eye(n3)
M = np.vstack([np.kron(Au.T, I3) - np.kron(I3, Aou), np.kron(I3, Cou)])
rhs = np.concatenate([np.zeros(9), Cu.reshape(-1, order="F")])
sol, *_ = np.linalg.lstsq(M, rhs, rcond=None)
Tsol = sol.reshape((3, 3), order="F")
consistent = np.linalg.norm(M @ sol - rhs) < 1e-9
# any solution satisfies Wtilde T = W_o (singular), so T singular
c.check("unobservable (A,C): rank W_o < n and any solution T of the equations is singular",
        np.linalg.matrix_rank(obsv(Au, Cu)) < 3 and (not consistent or abs(np.linalg.det(Tsol)) < 1e-9),
        f"rank Wo={np.linalg.matrix_rank(obsv(Au, Cu))}, consistent={consistent}, det={np.linalg.det(Tsol):.1e}")
# Phi intertwining W_o A = Phi W_o (step 3), independent numeric check
A = rng.standard_normal((5, 5)); C = rng.standard_normal((1, 5))  # noqa: E702
aa = np.poly(A)[1:]
Phi = np.zeros((5, 5)); Phi[:-1, 1:] = np.eye(4); Phi[-1, :] = -aa[::-1]  # noqa: E702
Wo = obsv(A, C)
c.check("step 3: W_o A = Phi W_o", np.linalg.norm(Wo @ A - Phi @ Wo) < 1e-8 * np.linalg.norm(Wo @ A), f"err {np.linalg.norm(Wo @ A - Phi @ Wo):.1e}")

# ---------------------------------------------------------------- 6. units / dimensions
# Scaling the state x -> S x (units change) must leave A_o, C_o unchanged, and T must absorb S: T' = T S^{-1}
S = np.diag(10.0 ** rng.uniform(-2, 2, 5))
A = rng.standard_normal((5, 5)); C = rng.standard_normal((1, 5)); B = rng.standard_normal((5, 2))  # noqa: E702
T, Ao, _ = claimed_T(A, C)
T2, Ao2, _ = claimed_T(S @ A @ np.linalg.inv(S), C @ np.linalg.inv(S))
c.check("units: rescaled state units leave A_o and B_o = TB invariant (z carries output units)",
        np.allclose(Ao, Ao2, rtol=1e-8, atol=1e-8) and np.allclose(T @ B, T2 @ (S @ B), rtol=1e-6, atol=1e-8),
        f"|dBo|={np.linalg.norm(T @ B - T2 @ S @ B):.1e}")
c.check("dimensions: B_o is n x m, D_o is p x m", (T @ B).shape == (5, 2) and D.shape == (1, 2), f"{(T @ B).shape}")

c.finish()
