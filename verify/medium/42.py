"""Verify 1.42.medium: single-output observer gain is unique; two-output example A=[[0,1],[0,0]], C=I2,
poles {-1,-2}, L1=[[1,1],[0,2]] != L2=[[1,0],[0,2]] both give (s+1)(s+2)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.optimize import least_squares

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.42.medium")
s = sp.Symbol("s")

# ---------------- Part 2: explicit two-output example (exact) ----------------
A = sp.Matrix([[0, 1], [0, 0]])
C = sp.eye(2)
L1 = sp.Matrix([[1, 1], [0, 2]])
L2 = sp.Matrix([[1, 0], [0, 2]])
p_target = sp.expand((s + 1) * (s + 2))
Wo = sp.Matrix.vstack(C, C * A)
c.check("example: (A,C) observable, rank W_o = 2", Wo.rank() == 2, f"W_o={Wo.tolist()}")
c.check("example: C has two outputs (2x2) and L1, L2 are 2x2 (n x p)",
        C.shape == (2, 2) and L1.shape == (2, 2) and L2.shape == (2, 2), "")
c.check("example: L1 != L2", L1 != L2, f"L1-L2={(L1 - L2).tolist()}")
for name, L in (("L1", L1), ("L2", L2)):
    M = A - L * C
    cp = sp.expand((s * sp.eye(2) - M).det())
    c.check(f"example: det(sI-A+{name}C) == s^2+3s+2", sp.expand(cp - p_target) == 0, f"{cp}")
    ev = M.eigenvals()
    c.check(f"example: eig(A-{name}C) multiset == {{-1:1,-2:1}}", ev == {-1: 1, -2: 1}, f"{ev}")
c.check("example: A-L1C and A-L2C as stated",
        A - L1 * C == sp.Matrix([[-1, 0], [0, -2]]) and A - L2 * C == sp.Matrix([[-1, 1], [0, -2]]), "")
al = sp.Symbol("alpha", real=True)
La = sp.Matrix([[1, 1 - al], [0, 2]])
cpa = sp.expand((s * sp.eye(2) - A + La * C).det())
c.check("example: family L(alpha) gives s^2+3s+2 for all alpha", sp.expand(cpa - p_target) == 0, f"{cpa}")
# The two observer matrices are not similar? Not required; but check the observers are genuinely different
c.check("example: A-L1C != A-L2C (genuinely distinct observers)", (A - L1 * C) != (A - L2 * C), "")

# Generic two-output dimension count: Jacobian of coefficient map has rank n < p*n -> nonunique (exact).
Lsym = sp.Matrix(2, 2, sp.symbols("l0:4"))
cps = sp.Poly(sp.expand((s * sp.eye(2) - A + Lsym * C).det()), s).all_coeffs()[1:]
J2 = sp.Matrix(cps).jacobian(list(Lsym))
c.check("example: coefficient-map Jacobian is 2x4 with rank 2 (2-dim solution set)",
        J2.shape == (2, 4) and J2.subs({v: 0 for v in Lsym}).rank() == 2, f"J={J2.tolist()}")

# ---------------- Part 1: single-output uniqueness ----------------
# (a) exact identity det(sI-A+LC) = a(s) + C adj(sI-A) L on generic symbolic n=3.
n = 3
As = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"a{i}{j}"))
Cs = sp.Matrix(1, n, lambda i, j: sp.Symbol(f"c{j}"))
Ls = sp.Matrix(n, 1, lambda i, j: sp.Symbol(f"l{i}"))
lhs = (s * sp.eye(n) - As + Ls * Cs).det(method="berkowitz")
rhs = (s * sp.eye(n) - As).det(method="berkowitz") + (Cs * (s * sp.eye(n) - As).adjugate() * Ls)[0, 0]
c.check("symbolic n=3: det(sI-A+LC) == a(s) + C adj(sI-A) L", sp.expand(lhs - rhs) == 0, "")


def char_coeffs(M):
    return np.poly(M)[1:]


rng = np.random.default_rng(42)
N = 400
full_rank = 0
unique_ok = 0
ls_converged_same = 0
min_sv = np.inf
tried = 0
for trial in range(N):
    n = int(rng.integers(1, 7))
    A = rng.standard_normal((n, n))
    C = rng.standard_normal((1, n))
    if trial % 4 == 0:
        A = np.diag(rng.standard_normal(n)) + np.diag(np.ones(n - 1), 1)  # Jordan-like / near-defective
        C = np.zeros((1, n)); C[0, 0] = 1.0
    if trial % 4 == 1 and n >= 2:
        # repeated eigenvalue companion form with C at last state
        A = np.diag(np.ones(n - 1), 1); A[-1, :] = -np.poly(-np.ones(n))[1:][::-1]
        C = np.zeros((1, n)); C[0, 0] = 1.0
    Wo = np.vstack([C @ np.linalg.matrix_power(A, k) for k in range(n)])
    if np.linalg.matrix_rank(Wo) < n:
        continue
    tried += 1
    a0 = char_coeffs(A)
    # Jacobian of L -> coeffs(det(sI-A+LC)); map is affine, columns = coeffs(A - e_i C) - coeffs(A)
    J = np.column_stack([char_coeffs(A - np.eye(n)[:, [i]] @ C) - a0 for i in range(n)])
    sv = np.linalg.svd(J, compute_uv=False)
    rk = np.linalg.matrix_rank(J, tol=1e-9 * max(sv[0], 1e-300))
    full_rank += int(rk == n)
    min_sv = min(min_sv, sv[-1] / sv[0])
    # affine-ness test at a random L (finite-difference Jacobian at L0 equals J)
    L0 = rng.standard_normal((n, 1))
    J0 = np.column_stack([(char_coeffs(A - (L0 + 1e-6 * np.eye(n)[:, [i]]) @ C) - char_coeffs(A - L0 @ C)) / 1e-6
                          for i in range(n)])
    # (b) uniqueness by multi-start nonlinear solve: random targets, different starts must converge to one L.
    poles = rng.standard_normal(n) - 1.0
    target = np.poly(poles)[1:]
    sols = []
    for _ in range(3):
        res = least_squares(lambda l: char_coeffs(A - l.reshape(n, 1) @ C) - target,
                            rng.standard_normal(n) * 5, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if np.linalg.norm(res.fun) < 1e-8 * (1 + np.linalg.norm(target)):
            sols.append(res.x)
    if len(sols) >= 2:
        spread = max(np.linalg.norm(x - sols[0]) / (1 + np.linalg.norm(sols[0])) for x in sols)
        ls_converged_same += int(spread < 1e-5)
    unique_ok += int(np.allclose(J0, J, rtol=1e-4, atol=1e-4 * np.abs(J).max()))

c.check(f"single-output: Jacobian of coefficient map full rank n on all observable pairs",
        tried > 300 and full_rank == tried, f"{full_rank}/{tried}, min rel sv={min_sv:.2e}")
c.check("single-output: coefficient map is affine in L (FD Jacobian at random L equals J)",
        unique_ok == tried, f"{unique_ok}/{tried}")
c.check("single-output: multi-start nonlinear solves converge to the same L",
        ls_converged_same >= 0.95 * tried, f"{ls_converged_same}/{tried}")

# (c) Limiting case: unobservable single-output pair -> Jacobian rank-deficient (test can fail)
A_u = np.diag([-1.0, -2.0, -3.0]); C_u = np.array([[1.0, 1.0, 0.0]])
a0 = char_coeffs(A_u)
J_u = np.column_stack([char_coeffs(A_u - np.eye(3)[:, [i]] @ C_u) - a0 for i in range(3)])
c.check("limit: unobservable pair gives rank-deficient Jacobian (non-unique / non-assignable)",
        np.linalg.matrix_rank(J_u) < 3, f"rank={np.linalg.matrix_rank(J_u)}")

# (d) Limiting case n=1: a - l c = -lambda has unique l = (a+lambda)/c (exact).
a_, c_, lam, l_ = sp.symbols("a c lambda l", nonzero=True)
sol = sp.solve(sp.Eq(a_ - l_ * c_, lam), l_)
c.check("n=1: unique gain l = (a - lambda)/c", len(sol) == 1 and sp.simplify(sol[0] - (a_ - lam) / c_) == 0, f"{sol}")

# (e) Exact check with complex-conjugate poles: single-output exact sympy solve has exactly one solution.
A3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, -2, 3]])
C3 = sp.Matrix([[1, 2, 0]])
W3 = sp.Matrix.vstack(C3, C3 * A3, C3 * A3 ** 2)
lv = sp.Matrix(sp.symbols("m0:3"))
eqs = sp.Poly(sp.expand((s * sp.eye(3) - A3 + lv * C3).det() - (s + 2) * ((s + 1) ** 2 + 4)), s).all_coeffs()
sols3 = sp.solve(eqs, list(lv), dict=True)
ok3 = len(sols3) == 1 and all(v.is_real for v in sols3[0].values())
if ok3:
    Lsol = lv.subs(sols3[0])
    ok3 = sp.expand((s * sp.eye(3) - A3 + Lsol * C3).det() - (s + 2) * ((s + 1) ** 2 + 4)) == 0
c.check("exact n=3 example with complex poles: exactly one real solution L", W3.rank() == 3 and ok3, f"{sols3}")

c.finish()
