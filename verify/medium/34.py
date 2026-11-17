"""Verify 1.34.medium: if every state is reachable from 0 in time T, then the control steering 0 to z = x_f - e^{AT}x0 steers x0 to x_f in time T."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.34.medium")
rng = np.random.default_rng(3434)


def gramian(A, B, T, N=4001):
    """Reachability Gramian W_T = int_0^T e^{As} B B^T e^{A^T s} ds via composite Simpson."""
    s = np.linspace(0, T, N)
    h = s[1] - s[0]
    vals = []
    for si in s:
        E = expm(A * si) @ B
        vals.append(E @ E.T)
    vals = np.array(vals)
    w = np.ones(N)
    w[1:-1:2] = 4
    w[2:-1:2] = 2
    return h / 3 * np.tensordot(w, vals, axes=1)


def simulate(A, B, x0, ufun, T):
    """Integrate x' = Ax + B u(t) directly (independent of the variation-of-constants formula)."""
    sol = solve_ivp(lambda t, x: A @ x + B @ ufun(t), (0, T), x0, method="DOP853", rtol=1e-11, atol=1e-12)
    return sol.y[:, -1]


def is_controllable(A, B):
    n = A.shape[0]
    Ctrb = np.hstack([np.linalg.matrix_power(A, k) @ B for k in range(n)])
    return np.linalg.matrix_rank(Ctrb) == n


# ---- Check 1: variation-of-constants formula itself vs direct ODE integration
vc_err = 0.0
for trial in range(10):
    n, m = int(rng.integers(1, 4)), int(rng.integers(1, 3))
    A = rng.standard_normal((n, n))
    B = rng.standard_normal((n, m))
    x0 = rng.standard_normal(n)
    T = rng.uniform(0.5, 2.0)
    ufun = lambda t, m=m: np.array([np.sin(3 * t + i) + 0.5 * t for i in range(m)])
    x_ode = simulate(A, B, x0, ufun, T)
    taus = np.linspace(0, T, 2001)
    integrand = np.array([expm(A * (T - tau)) @ B @ ufun(tau) for tau in taus])
    from scipy.integrate import simpson
    x_vc = expm(A * T) @ x0 + simpson(integrand, x=taus, axis=0)
    vc_err = max(vc_err, np.max(abs(x_vc - x_ode)) / (1 + np.max(abs(x_ode))))
c.check("variation-of-constants formula matches direct ODE integration (10 random systems)",
        vc_err < 1e-7, f"max rel err {vc_err:.2e}")

# ---- Check 2: main claim with Gramian minimum-energy control (steers 0 -> z), applied from x0
main_err = 0.0
zero_err = 0.0
count = 0
for trial in range(30):
    n, m = int(rng.integers(1, 4)), int(rng.integers(1, 3))
    A = rng.standard_normal((n, n)) * rng.choice([0.3, 1.0, 2.0])  # includes unstable A
    B = rng.standard_normal((n, m))
    if trial % 5 == 0:
        m = 1
        B = rng.standard_normal((n, 1))
    if not is_controllable(A, B):
        continue
    T = float(rng.choice([0.3, 1.0, 2.0]))
    W = gramian(A, B, T, N=1201)
    x0 = rng.standard_normal(n) * rng.choice([1.0, 10.0])
    if np.linalg.norm(x0) == 0:
        continue
    xf = rng.standard_normal(n) * rng.choice([1.0, 10.0])
    z = xf - expm(A * T) @ x0
    eta = np.linalg.solve(W, z)
    ustar = lambda t, A=A, B=B, T=T, eta=eta: B.T @ expm(A.T * (T - t)) @ eta
    x_from0 = simulate(A, B, np.zeros(n), ustar, T)
    x_fromx0 = simulate(A, B, x0, ustar, T)
    scale = 1 + np.linalg.norm(xf) + np.linalg.norm(z)
    zero_err = max(zero_err, np.linalg.norm(x_from0 - z) / scale)
    main_err = max(main_err, np.linalg.norm(x_fromx0 - xf) / scale)
    count += 1
c.check("Gramian control u* indeed steers 0 -> z = x_f - e^{AT}x0 (ODE sim)", zero_err < 1e-6 and count >= 15,
        f"max rel err {zero_err:.2e} over {count} controllable systems")
c.check("same u* steers x0 -> x_f in time T (ODE sim, incl. unstable A, single input)", main_err < 1e-6,
        f"max rel err {main_err:.2e}")

# ---- Check 3: different control family: piecewise-constant u with N >= n pieces
pw_err = 0.0
pw_count = 0
for trial in range(25):
    n, m = int(rng.integers(2, 5)), 1
    A = rng.standard_normal((n, n))
    B = rng.standard_normal((n, m))
    if not is_controllable(A, B):
        continue
    T = float(rng.uniform(0.5, 1.5))
    N = n + 2
    edges = np.linspace(0, T, N + 1)
    # column j = response at T from 0 to unit pulse on piece j, obtained by ODE simulation
    cols = []
    for j in range(N):
        uj = lambda t, j=j: np.array([1.0 if edges[j] <= t < edges[j + 1] else 0.0])
        # integrate piecewise to respect discontinuities
        x = np.zeros(n)
        for q in range(N):
            val = 1.0 if q == j else 0.0
            sol = solve_ivp(lambda t, x, val=val: A @ x + B[:, 0] * val, (edges[q], edges[q + 1]), x,
                            method="DOP853", rtol=1e-12, atol=1e-13)
            x = sol.y[:, -1]
        cols.append(x)
    Phi = np.column_stack(cols)
    if np.linalg.matrix_rank(Phi) < n:
        continue
    x0 = rng.standard_normal(n) * 3
    xf = rng.standard_normal(n) * 3
    z = xf - expm(A * T) @ x0
    useq, *_ = np.linalg.lstsq(Phi, z, rcond=None)
    x = x0.copy()
    for q in range(N):
        sol = solve_ivp(lambda t, x, val=useq[q]: A @ x + B[:, 0] * val, (edges[q], edges[q + 1]), x,
                        method="DOP853", rtol=1e-12, atol=1e-13)
        x = sol.y[:, -1]
    pw_err = max(pw_err, np.linalg.norm(x - xf) / (1 + np.linalg.norm(xf)))
    pw_count += 1
c.check("piecewise-constant control (different family) built for 0->z also steers x0->x_f",
        pw_err < 1e-8 and pw_count >= 10, f"max rel err {pw_err:.2e} over {pw_count} systems")

# ---- Check 4: exact symbolic verification for a double integrator
t, tau, Ts = sp.symbols("t tau T", positive=True)
a0, a1, f0, f1 = sp.symbols("a0 a1 f0 f1", real=True)
As = sp.Matrix([[0, 1], [0, 0]])
Bs = sp.Matrix([0, 1])
eAT = sp.exp(As * Ts)
x0s = sp.Matrix([a0, a1])
xfs = sp.Matrix([f0, f1])
zs = xfs - eAT * x0s
Ws = sp.integrate(sp.exp(As * tau) * Bs * Bs.T * sp.exp(As.T * tau), (tau, 0, Ts))
us = (Bs.T * sp.exp(As.T * (Ts - t)) * Ws.inv() * zs)[0]
xT = eAT * x0s + sp.integrate(sp.exp(As * (Ts - t)) * Bs * us, (t, 0, Ts))
diff = sp.simplify(xT - xfs)
c.check("exact (sympy) double integrator: u* for 0->z yields x(T)=x_f for symbolic x0, x_f, T",
        diff == sp.zeros(2, 1), str(diff))

# ---- Check 5 (limit): x_f = e^{AT}x0 -> z = 0, zero control works
A = rng.standard_normal((3, 3))
B = rng.standard_normal((3, 1))
x0 = np.array([1.0, -2.0, 0.5])
T = 1.3
xf = expm(A * T) @ x0
x_end = simulate(A, B, x0, lambda t: np.zeros(1), T)
c.check("limit x_f = e^{AT}x0: z = 0 and u = 0 reaches x_f", np.linalg.norm(x_end - xf) < 1e-8,
        f"err {np.linalg.norm(x_end - xf):.2e}")

# ---- Check 6 (limit): x0 = 0 reduces to the hypothesis (z = x_f)
A = rng.standard_normal((2, 2))
B = rng.standard_normal((2, 1))
T = 1.0
W = gramian(A, B, T)
xf = np.array([3.0, -1.0])
eta = np.linalg.solve(W, xf)
x_end = simulate(A, B, np.zeros(2), lambda t: B.T @ expm(A.T * (T - t)) @ eta, T)
c.check("limit x0 = 0: z = x_f and the construction reduces to the hypothesis",
        np.linalg.norm(x_end - xf) < 1e-6, f"err {np.linalg.norm(x_end - xf):.2e}")

# ---- Check 7: hypothesis matters: uncontrollable system, some x_f unreachable from x0
A = np.diag([-1.0, -2.0])
B = np.array([[1.0], [0.0]])
T = 1.0
x0 = np.array([0.0, 1.0])
# second component evolves autonomously: x2(T) = e^{-2T} regardless of u
x2_ends = [simulate(A, B, x0, lambda t, amp=amp: np.array([amp * np.cos(7 * t)]), T)[1]
           for amp in [0.0, 5.0, -50.0]]
c.check("hypothesis is needed: uncontrollable x2 always ends at e^{-2T} (target x2=0 unreachable)",
        max(abs(v - np.exp(-2 * T)) for v in x2_ends) < 1e-9 and np.exp(-2 * T) > 0.1,
        f"x2(T)={x2_ends}, e^-2T={np.exp(-2 * T):.6f}")

# ---- Check 8: reachable set from x0 is exactly e^{AT}x0 + range(W): rank sweep over random T
rank_ok = True
for trial in range(20):
    n = 3
    A = rng.standard_normal((n, n))
    B = rng.standard_normal((n, 1))
    T = float(rng.uniform(0.05, 3.0))
    W = gramian(A, B, T, N=801)
    ctrl = is_controllable(A, B)
    sv = np.linalg.svd(W, compute_uv=False)
    if ctrl != (sv[-1] / sv[0] > 1e-12):
        rank_ok = False
c.check("for every T>0, reachable-from-0 <=> Gramian nonsingular <=> Kalman rank n (20 random T)", rank_ok,
        "consistency of hypothesis with T-independence")

# ---- Check 9: units/dimension: z has the state dimension, Phi_T(u) maps into R^n
n, m = 4, 2
A = rng.standard_normal((n, n))
B = rng.standard_normal((n, m))
z = rng.standard_normal(n) - expm(A * 1.0) @ rng.standard_normal(n)
c.check("dimension sanity: z = x_f - e^{AT}x0 in R^n and Phi_T(u) in R^n", z.shape == (n,) and
        (expm(A) @ B).shape == (n, m), f"z {z.shape}, e^AT B {(expm(A) @ B).shape}")

# ---- Check 10 (discriminating): the naive control steering 0 -> x_f does NOT steer x0 -> x_f
A = np.array([[0.0, 1.0], [-2.0, -0.5]])
B = np.array([[0.0], [1.0]])
T = 1.0
W = gramian(A, B, T)
x0 = np.array([2.0, 1.0])
xf = np.array([1.0, 0.0])
eta = np.linalg.solve(W, xf)
x_end = simulate(A, B, x0, lambda t: B.T @ expm(A.T * (T - t)) @ eta, T)
c.check("discriminating: using target x_f instead of z misses by e^{AT}x0 (test has power)",
        np.linalg.norm(x_end - xf) > 0.1 and np.linalg.norm(x_end - xf - expm(A * T) @ x0) < 1e-6,
        f"miss {np.linalg.norm(x_end - xf):.3f}")

c.finish()
