"""Verification for Hard 35:
Integral Lyapunov function for linear systems with Hurwitz matrix.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.35.hard")

# 1. Symbolic Derivation of d/dtau (e^{A^T tau} Q e^{A tau})
tau = sp.symbols("tau", positive=True)
s1, s2 = sp.symbols("s1 s2", negative=True)
A_sym = sp.Matrix([[s1, 0], [0, s2]])
Q_sym = sp.Matrix([[2, 1], [1, 3]])
exp_A_tau = sp.Matrix([[sp.exp(s1 * tau), 0], [0, sp.exp(s2 * tau)]])
integrand_sym = exp_A_tau.T @ Q_sym @ exp_A_tau
d_integrand_dtau = sp.diff(integrand_sym, tau)
expected_deriv = A_sym.T @ integrand_sym + integrand_sym @ A_sym
c.check("symbolic_integrand_derivative", bool(sp.simplify(d_integrand_dtau - expected_deriv) == sp.zeros(2, 2)), "d/dtau(e^{A^T tau} Q e^{Atau}) = A^T Integrand + Integrand A")

# Evaluate integral of exact derivative from 0 to infty: [integrand]_0^infty = 0 - Q = -Q
val_at_0 = integrand_sym.subs(tau, 0)
c.check("integrand_at_zero_is_Q", bool(val_at_0 == Q_sym), "Integrand at tau=0 equals Q")

# 2. Numerical Integration vs Continuous Lyapunov Equation
np.random.seed(42)
for dim in [2, 3]:
    # Hurwitz matrix
    M = np.random.randn(dim, dim)
    A = M - (np.max(np.real(linalg.eigvals(M))) + 1.5) * np.eye(dim)
    # Positive definite Q
    W = np.random.randn(dim, dim)
    Q = W.T @ W + np.eye(dim)

    # Scipy solution to A^T P + P A = -Q
    P_scipy = linalg.solve_continuous_lyapunov(A.T, -Q)

    # Numerical quadrature of integral
    def mat_integrand(t_val):
        eAt = linalg.expm(A * t_val)
        return eAt.T @ Q @ eAt

    P_quad = np.zeros((dim, dim))
    for i in range(dim):
        for j in range(dim):
            val, _ = integrate.quad(lambda t_v, r=i, col=j: mat_integrand(t_v)[r, col], 0, 30.0, epsabs=1e-12)
            P_quad[i, j] = val

    diff_quad = float(np.max(np.abs(P_quad - P_scipy)))
    c.check(f"dim_{dim}_quadrature_matches_P", bool(diff_quad < 1e-5), f"diff = {diff_quad:.2e}")

    # Symmetry
    sym_err = float(np.max(np.abs(P_scipy - P_scipy.T)))
    c.check(f"dim_{dim}_symmetry", bool(sym_err < 1e-14), f"sym_err = {sym_err:.2e}")

    # Positive definiteness
    evals_P = linalg.eigvalsh(P_scipy)
    c.check(f"dim_{dim}_positive_definite", bool(np.all(evals_P > 0)), f"min_eval = {np.min(evals_P):.4f}")

    # Lyapunov residual
    resid = float(np.max(np.abs(A.T @ P_scipy + P_scipy @ A + Q)))
    c.check(f"dim_{dim}_lyapunov_residual", bool(resid < 1e-10), f"resid = {resid:.2e}")

# 3. Dual ODE Simulation and Strict Decay Along Trajectories
A_test = np.array([[-2.0, 1.0], [-1.0, -3.0]])
Q_test = np.array([[3.0, 0.5], [0.5, 2.0]])
P_test = linalg.solve_continuous_lyapunov(A_test.T, -Q_test)

def f_ode(t_val, x_val):
    return A_test @ x_val

x0 = np.array([2.0, -3.0])
t_eval = np.linspace(0, 4.0, 100)
sol_rk = integrate.solve_ivp(f_ode, (0, 4.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_ode, (0, 4.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

all_decaying = True
for k in range(len(t_eval)):
    xk = sol_rk.y[:, k]
    dx = A_test @ xk
    # Analytical dV/dt = -x^T Q x
    dV_dt_analytical = -xk.T @ Q_test @ xk
    dV_dt_chain = dx.T @ P_test @ xk + xk.T @ P_test @ dx
    if np.linalg.norm(xk) > 1e-4:
        if dV_dt_analytical >= 0:
            all_decaying = False
    if not np.isclose(dV_dt_chain, dV_dt_analytical, atol=1e-10):
        all_decaying = False

c.check("strict_decay_along_trajectory", bool(all_decaying), "dV/dt = -x^T Q x < 0 along trajectory")

# 4. Negative Controls
# A with zero real part (oscillator): integral does not decay, expm has constant norm
A_osc = np.array([[0.0, 2.0], [-2.0, 0.0]])
norm_at_10 = float(linalg.norm(linalg.expm(A_osc * 10.0)))
c.check("negative_control_imaginary_no_decay", bool(np.isclose(norm_at_10, np.sqrt(2), atol=1e-10)), f"norm = {norm_at_10:.4f}")

# Indefinite Q produces non-positive-definite P
Q_indef = np.array([[1.0, 0.0], [0.0, -2.0]])
P_indef = linalg.solve_continuous_lyapunov(A_test.T, -Q_indef)
evals_indef = linalg.eigvalsh(P_indef)
c.check("negative_control_indefinite_Q", bool(np.min(evals_indef) < 0), f"min_eval = {np.min(evals_indef):.4f} < 0")

c.finish()
