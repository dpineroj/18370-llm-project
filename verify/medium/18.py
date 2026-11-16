"""Verify 1.18.medium: chain-of-integrators form A (superdiag ones, last row [-an..-a1]), B=e_n, C=e_1, D=0."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.18.medium")
s, t = sp.symbols("s t")


def claimed(a):
    """Build A, B, C exactly from the claim's ENTRYWISE description (a = [a1..an])."""
    n = len(a)
    A = sp.zeros(n, n)
    for i in range(1, n):  # A_{i,i+1} = 1 (1-based)
        A[i - 1, i] = 1
    for j in range(1, n + 1):  # A_{n,j} = -a_{n+1-j}
        A[n - 1, j - 1] = -a[n + 1 - j - 1]
    B = sp.zeros(n, 1)
    B[n - 1, 0] = 1
    C = sp.zeros(1, n)
    C[0, 0] = 1
    return A, B, C


# ---- 1. Exact trajectory check: pick arbitrary smooth y(t), define u from the ODE,
#         and verify xdot == A x + B u identically (independent of any TF formula).
for n in range(1, 7):
    a = list(sp.symbols(f"a1:{n + 1}"))
    A, B, C = claimed(a)
    y = sp.exp(-t / 3) * sp.sin(2 * t) + t**3 * sp.cos(t) + sp.Rational(5, 7) * t ** (n + 1)
    x = sp.Matrix([sp.diff(y, t, k) for k in range(n)])
    u = sp.diff(y, t, n) + sum(a[k - 1] * sp.diff(y, t, n - k) for k in range(1, n + 1))
    resid = sp.simplify(sp.expand(x.diff(t) - (A * x + B * u)))
    yres = sp.simplify((C * x)[0] - y)
    c.check(f"n={n}: xdot - (Ax+Bu) == 0 symbolically for generic a and arbitrary y(t)",
            resid == sp.zeros(n, 1) and yres == 0, f"resid={list(resid)}, y-Cx={yres}")

# ---- 2. Exact transfer function C(sI-A)^{-1}B vs 1/(s^n + a1 s^{n-1} + ... + an), symbolic a
for n in range(1, 6):
    a = list(sp.symbols(f"a1:{n + 1}"))
    A, B, C = claimed(a)
    G = sp.simplify((C * (s * sp.eye(n) - A).LUsolve(B))[0])
    den = s**n + sum(a[k - 1] * s ** (n - k) for k in range(1, n + 1))
    diff = sp.simplify(G - 1 / den)
    charp = sp.expand((s * sp.eye(n) - A).det())
    c.check(f"n={n}: C(sI-A)^-1 B == 1/(s^n+a1 s^(n-1)+...+an) and det(sI-A) == den",
            diff == 0 and sp.expand(charp - den) == 0, f"G={G}, det={charp}")

# ---- 3. Mutation tests: reversed last row or B=e_1 must NOT reproduce the ODE (checks are discriminating)
n = 3
a = list(sp.symbols("a1:4"))
A, B, C = claimed(a)
Arev = A.copy()
Arev[n - 1, :] = sp.Matrix([[-a[0], -a[1], -a[2]]])
Grev = sp.simplify((C * (s * sp.eye(n) - Arev).LUsolve(B))[0])
den3 = s**3 + a[0] * s**2 + a[1] * s + a[2]
c.check("mutation: reversed last row [-a1,-a2,-a3] gives a DIFFERENT TF (test is discriminating)",
        sp.simplify(Grev - 1 / den3) != 0, f"Grev={Grev}")

# ---- 4. Numerical: random coefficients, simulate ODE in a different coordinate (reverse-ordered
#         states, built independently) and compare to the claimed realization.
rng = np.random.default_rng(1810)
max_err = 0.0
for trial in range(40):
    n = int(rng.integers(1, 7))
    av = rng.uniform(0.2, 3.0, n)
    # ensure stability-ish via roots: build from random stable roots instead half the time
    if trial % 2 == 0:
        roots = -rng.uniform(0.3, 2.0, n)
        av = np.poly(roots)[1:]
    A, B, C = claimed([sp.Float(v) for v in av])
    An = np.array(A.tolist(), dtype=float)
    Bn = np.array(B.tolist(), dtype=float).ravel()
    Cn = np.array(C.tolist(), dtype=float).ravel()

    def uf(tt):
        return np.sin(1.3 * tt) + 0.5 * np.cos(0.4 * tt)

    y0 = rng.normal(size=n)  # initial y, y', ..., y^(n-1)

    # independent: state w = [y^(n-1), ..., y] (reverse), coded directly from the ODE
    def f_indep(tt, w):
        ders = w[::-1]  # y, y', ..., y^(n-1)
        yn = uf(tt) - sum(av[k - 1] * ders[n - k] for k in range(1, n + 1))
        dw = np.empty(n)
        dw[0] = yn
        for i in range(1, n):
            dw[i] = w[i - 1]
        return dw

    T = np.linspace(0, 6, 400)
    s1 = solve_ivp(lambda tt, x: An @ x + Bn * uf(tt), (0, 6), y0, t_eval=T, rtol=1e-10, atol=1e-12)
    s2 = solve_ivp(f_indep, (0, 6), y0[::-1], t_eval=T, rtol=1e-10, atol=1e-12)
    yc = Cn @ s1.y
    yi = s2.y[-1]
    max_err = max(max_err, np.max(np.abs(yc - yi)) / (1 + np.max(np.abs(yi))))
c.check("40 random (n,a,IC) instances: claimed realization output matches independent ODE simulation",
        max_err < 1e-6, f"max rel err={max_err:.2e}")

# ---- 5. Limiting cases
A1, B1, C1 = claimed([sp.Symbol("a1")])
c.check("n=1 limiting case: A=[-a1], B=[1], C=[1]",
        A1 == sp.Matrix([[-sp.Symbol("a1")]]) and B1 == sp.Matrix([[1]]) and C1 == sp.Matrix([[1]]),
        f"A={A1}, B={B1}, C={C1}")
n = 5
A0, B0, C0 = claimed([0] * n)
c.check("all a_i=0: pure chain of integrators, A nilpotent of index exactly n, TF = 1/s^n",
        (A0**n) == sp.zeros(n, n) and (A0 ** (n - 1)) != sp.zeros(n, n)
        and sp.simplify((C0 * (s * sp.eye(n) - A0).LUsolve(B0))[0] - 1 / s**n) == 0,
        f"A0^(n-1)[0,n-1]={(A0**(n-1))[0, n-1]}")

# ---- 6. Structure / dimensions: shapes, controllability (companion form is always controllable),
#         markov parameters CA^kB = 0 for k<n-1 and 1 for k=n-1 (relative degree n, consistent with D=0)
n = 4
a = list(sp.symbols("a1:5"))
A, B, C = claimed(a)
Ctrb = sp.Matrix.hstack(*[A**k * B for k in range(n)])
markov = [sp.expand((C * A**k * B)[0]) for k in range(n)]
c.check("dimensions A nxn, B nx1, C 1xn; controllability det = +/-1 for any a; Markov params [0,..,0,1]",
        A.shape == (n, n) and B.shape == (n, 1) and C.shape == (1, n)
        and abs(sp.simplify(Ctrb.det())) == 1 and markov == [0, 0, 0, 1],
        f"det ctrb={sp.simplify(Ctrb.det())}, markov={markov}")

c.finish()
