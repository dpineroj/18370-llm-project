"""Verify 1.36.medium: reachable canonical form has det(sI-A) = s^n + a1 s^(n-1) + ... + an and z_k^(n) + a1 z_k^(n-1) + ... + an z_k = u^(n-k)."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.36.medium")
s, t, lam = sp.symbols("s t lambda")


def reach_A(a):
    """Reachable canonical form A: first row -a, ones on the subdiagonal."""
    n = len(a)
    A = sp.zeros(n, n)
    for j in range(n):
        A[0, j] = -a[j]
    for i in range(1, n):
        A[i, i - 1] = 1
    return A


def reach_A_num(a):
    n = len(a)
    A = np.zeros((n, n))
    A[0, :] = -np.asarray(a)
    for i in range(1, n):
        A[i, i - 1] = 1.0
    return A


def B_vec(n):
    B = sp.zeros(n, 1)
    B[0, 0] = 1
    return B


# ---- 1. Exact symbolic determinant (sympy Berkowitz, not cofactor expansion) for n = 1..7
ok_det = True
bad = ""
for n in range(1, 8):
    a = sp.symbols(f"a1:{n + 1}")
    A = reach_A(a)
    p = (s * sp.eye(n) - A).det(method="berkowitz")
    claim = s**n + sum(a[j] * s ** (n - 1 - j) for j in range(n))
    if sp.expand(p - claim) != 0:
        ok_det = False
        bad += f"n={n}: diff={sp.expand(p - claim)}; "
c.check("det(sI-A) == s^n + a1 s^(n-1)+...+an symbolically, n=1..7", ok_det, bad or "exact match for all n")

# ---- 2. Random numeric instances: np.poly (eigenvalue-based) vs claimed coefficients
rng = np.random.default_rng(36)
max_err = 0.0
for trial in range(400):
    n = int(rng.integers(1, 9))
    scale = 10.0 ** rng.uniform(-1, 1)
    a = rng.normal(size=n) * scale
    if trial % 7 == 0:
        a[rng.integers(0, n)] = 0.0  # edge case: zero coefficients
    coeffs = np.poly(reach_A_num(a))
    claim = np.concatenate(([1.0], a))
    err = np.max(np.abs(coeffs - claim)) / (1 + np.max(np.abs(claim)))
    max_err = max(max_err, err)
c.check("400 random A: eigenvalue-based char poly coeffs equal [1, a1..an]", max_err < 1e-7, f"max rel err={max_err:.2e}")

# ---- 3. Transfer functions Z_k/U = e_k^T (sI-A)^{-1} B == s^(n-k)/a(s), exact, n=1..5
ok_tf = True
bad = ""
for n in range(1, 6):
    a = sp.symbols(f"a1:{n + 1}")
    A = reach_A(a)
    a_s = s**n + sum(a[j] * s ** (n - 1 - j) for j in range(n))
    X = (s * sp.eye(n) - A).LUsolve(B_vec(n))
    for k in range(1, n + 1):
        if sp.simplify(X[k - 1] * a_s - s ** (n - k)) != 0:
            ok_tf = False
            bad += f"n={n},k={k}; "
c.check("Z_k(s)/U(s) == s^(n-k)/a(s) exactly for n=1..5, all k", ok_tf, bad or "all match")

# ---- 4. Exact time-domain: n=3, a(s)=(s+1)(s+2)(s+3), u=t^4 (zero IC), inverse Laplace of state,
#         then substitute into the claimed ODE and check residual is identically zero.
n = 3
a_num = [6, 11, 6]
A = reach_A(a_num)
U = sp.Rational(24) / s**5  # L{t^4}
Zs = (s * sp.eye(n) - A).LUsolve(B_vec(n)) * U
z = [sp.simplify(sp.inverse_laplace_transform(sp.apart(sp.simplify(Zs[i]), s), s, t).subs(sp.Heaviside(t), 1)) for i in range(n)]
u = t**4
# sanity: z satisfies the state equation and zero IC
zvec = sp.Matrix(z)
state_res = sp.simplify(zvec.diff(t) - A * zvec - B_vec(n) * u)
ic_res = [sp.simplify(zi.subs(t, 0)) for zi in z]
c.check("inverse-Laplace trajectory satisfies z'=Az+Bu with z(0)=0", all(e == 0 for e in state_res) and all(e == 0 for e in ic_res), f"state_res={list(state_res)}, z(0)={ic_res}")
ok_ode = True
details = []
coeff = [1] + a_num
for k in range(1, n + 1):
    lhs = sum(coeff[j] * sp.diff(z[k - 1], t, n - j) for j in range(n + 1))
    res = sp.simplify(lhs - sp.diff(u, t, n - k))
    details.append(f"k={k}: res={res}")
    ok_ode = ok_ode and res == 0
c.check("exact: z_k^(3)+6 z_k''+11 z_k'+6 z_k == u^(3-k), u=t^4, k=1..3", ok_ode, "; ".join(details))

# discriminating test: the 'wrong' RHS u^(k-1) must NOT satisfy it for k=1 (would be u vs u'')
lhs1 = sum(coeff[j] * sp.diff(z[0], t, n - j) for j in range(n + 1))
wrong = sp.simplify(lhs1 - u)
c.check("discrimination: k=1 RHS is NOT u (alternative indexing u^(k-1) rejected)", wrong != 0, f"lhs-u = {wrong}")

# ---- 5. Numerical simulation, random stable a (n=4), smooth u, residual along trajectory.
#         Derivatives of z obtained from state eq: z^(m) = A^m z + sum_i A^(m-1-i) B u^(i).
n = 4
roots = -rng.uniform(0.5, 3.0, size=n)
a_n = np.real(np.poly(roots))[1:]
An = reach_A_num(a_n)
Bn = np.zeros(n)
Bn[0] = 1.0
w = 1.3
ut = sp.sin(w * t) * sp.exp(-0.2 * t) + t**2 / 10
uders = [sp.lambdify(t, sp.diff(ut, t, i), "numpy") for i in range(2 * n + 1)]
sol = solve_ivp(lambda tt, zz: An @ zz + Bn * uders[0](tt), (0, 8), np.zeros(n), rtol=1e-11, atol=1e-13, dense_output=True)
ts = np.linspace(0.0, 8.0, 801)
Z = sol.sol(ts)
maxres = 0.0
Apow = [np.linalg.matrix_power(An, m) for m in range(n + 1)]


def zder(m, zz, tt):
    out = Apow[m] @ zz
    for i in range(m):
        out = out + Apow[m - 1 - i] @ Bn * uders[i](tt)
    return out


coeffn = np.concatenate(([1.0], a_n))
for idx, tt in enumerate(ts):
    zz = Z[:, idx]
    ders = [zder(m, zz, tt) for m in range(n + 1)]
    for k in range(1, n + 1):
        lhs = sum(coeffn[j] * ders[n - j][k - 1] for j in range(n + 1))
        maxres = max(maxres, abs(lhs - uders[n - k](tt)))
c.check("simulation n=4 random stable a: ODE residual small for all k along 801 samples", maxres < 1e-7, f"max residual={maxres:.2e}")

# finite-difference cross-check of z_k' = z_{k-1} and z_n'''' from data (independent of derivative formula)
h = ts[1] - ts[0]
fd = np.gradient(Z[3], h, edge_order=2)
fd_err = np.max(np.abs(fd[5:-5] - Z[2][5:-5]))
c.check("finite difference: dz_4/dt == z_3 on simulated data", fd_err < 1e-3, f"max err={fd_err:.2e}")

# ---- 6. Limiting cases
# n=1: z1' + a1 z1 = u
a1 = sp.symbols("a1")
f = sp.Function("f")
sol1 = sp.dsolve(sp.Eq(f(t).diff(t), -a1 * f(t) + sp.sin(t)), f(t), ics={f(0): 0}).rhs
res1 = sp.simplify(sol1.diff(t) + a1 * sol1 - sp.sin(t))
c.check("limit n=1: det = s+a1 and z1'+a1 z1 = u (u^(0))", sp.expand((s * sp.eye(1) - reach_A([a1])).det() - (s + a1)) == 0 and res1 == 0, f"res={res1}")
# all a = 0: chain of integrators, det = s^n, z_k = (n-k+1)-fold integral of u so z_k^(n) = u^(n-k)
n = 4
A0 = reach_A([0] * n)
det0 = sp.expand((s * sp.eye(n) - A0).det())
u0 = sp.exp(2 * t) - 1 - 2 * t  # arbitrary smooth
zk = [None] * n
zk[0] = sp.integrate(u0.subs(t, sp.Symbol("x")), (sp.Symbol("x"), 0, t))
for i in range(1, n):
    zk[i] = sp.integrate(zk[i - 1].subs(t, sp.Symbol("x")), (sp.Symbol("x"), 0, t))
ok0 = det0 == s**n and all(sp.simplify(sp.diff(zk[k - 1], t, n) - sp.diff(u0, t, n - k)) == 0 for k in range(1, n + 1))
c.check("limit a=0: det = s^4 and z_k^(4) = u^(4-k) for integrator chain", ok0, f"det={det0}")

# ---- 7. Units / time-scaling: a_j has units 1/time^j. With a_j -> lam^j a_j, det must be lam^n * p(s/lam).
n = 5
a = sp.symbols(f"a1:{n + 1}")
p = (s * sp.eye(n) - reach_A(a)).det(method="berkowitz")
ps = (s * sp.eye(n) - reach_A([lam ** (j + 1) * a[j] for j in range(n)])).det(method="berkowitz")
c.check("dimensional homogeneity: det with a_j*lam^j == lam^n det(s/lam)", sp.expand(ps - lam**n * p.subs(s, s / lam)) == 0, "n=5")

c.finish()
