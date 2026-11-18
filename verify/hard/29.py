"""Verification for Hard 29:
Lyapunov equation A^T P + P A = -Q for Hurwitz A and symmetric positive-definite Q.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.29.hard")

# 1. Eigenbasis derivation for distinct eigenvalues
np.random.seed(42)
dim = 3
A = np.array([[-1.0, 2.0, 0.0], [0.0, -3.0, 1.0], [0.0, 0.0, -5.0]])
Q = np.array([[2.0, 0.5, 0.0], [0.5, 3.0, 0.2], [0.0, 0.2, 4.0]])

lambdas, T = linalg.eig(A)
T_inv = linalg.inv(T)
Q_tilde = T.T @ Q @ T

P_tilde = np.zeros((dim, dim), dtype=complex)
for j in range(dim):
    for k in range(dim):
        denom = lambdas[j] + lambdas[k]
        P_tilde[j, k] = -Q_tilde[j, k] / denom

P_calc = np.real(linalg.inv(T.T) @ P_tilde @ T_inv)
P_scipy = linalg.solve_continuous_lyapunov(A.T, -Q)

diff_P = float(np.max(np.abs(P_calc - P_scipy)))
c.check("eigenbasis_uncoupled_solution", bool(diff_P < 1e-8), f"diff = {diff_P:.2e}")

residual = float(np.max(np.abs(A.T @ P_calc + P_calc @ A + Q)))
c.check("lyapunov_residual_zero", bool(residual < 1e-10), f"residual = {residual:.2e}")

# 2. Kronecker operator invertibility
s1, s2 = sp.symbols("s1 s2", negative=True)
A_diag = sp.Matrix([[s1, 0], [0, s2]])
I2 = sp.eye(2)
kron_sum = sp.kronecker_product(I2, A_diag.T) + sp.kronecker_product(A_diag.T, I2)
det_kron = kron_sum.det()
expected_det = 4 * s1 * s2 * (s1 + s2) ** 2
c.check(
    "symbolic_kronecker_det",
    bool(sp.simplify(det_kron - expected_det) == 0),
    f"det(kron) = {det_kron}",
)

# 3. Integral representation and positive definiteness
def integrand(t):
    eAt = linalg.expm(A * t)
    return eAt.T @ Q @ eAt

P_quad = np.zeros((dim, dim))
for i in range(dim):
    for j in range(dim):
        val, _ = integrate.quad(lambda t, r=i, col=j: integrand(t)[r, col], 0, 25.0, epsabs=1e-12)
        P_quad[i, j] = val

diff_integral = float(np.max(np.abs(P_quad - P_scipy)))
c.check("integral_formula_convergence", bool(diff_integral < 1e-5), f"diff_integral = {diff_integral:.2e}")

# Symmetry
sym_err = float(np.max(np.abs(P_scipy - P_scipy.T)))
c.check("solution_symmetry", bool(sym_err < 1e-14), f"sym_err = {sym_err:.2e}")

# Positive definiteness
evals_P = linalg.eigvalsh(P_scipy)
c.check("solution_positive_definite", bool(np.all(evals_P > 0)), f"min_eval = {np.min(evals_P):.4f}")

# 4. Dual ODE Simulation
def f_ode(t, x):
    return A @ x

x0 = np.array([2.5, -1.8, 1.0])
t_eval = np.linspace(0, 5.0, 100)

sol_rk = integrate.solve_ivp(f_ode, (0, 5.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_radau = integrate.solve_ivp(f_ode, (0, 5.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_radau.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Lyapunov derivative check along trajectory
max_deriv_err = 0.0
for k in range(len(t_eval)):
    xk = sol_rk.y[:, k]
    dx_dt = A @ xk
    dV_dt_analytical = -xk.T @ Q @ xk
    dV_dt_chain = dx_dt.T @ P_scipy @ xk + xk.T @ P_scipy @ dx_dt
    max_deriv_err = max(max_deriv_err, abs(dV_dt_chain - dV_dt_analytical))

c.check("lyapunov_time_derivative_identity", bool(max_deriv_err < 1e-10), f"max_err = {max_deriv_err:.2e}")

# 5. Negative controls: imaginary eigenvalues and singularity
A_osc = np.array([[0.0, 1.0], [-1.0, 0.0]])
I2_num = np.eye(2)
kron_osc = np.kron(I2_num, A_osc.T) + np.kron(A_osc.T, I2_num)
det_osc = float(linalg.det(kron_osc))
c.check("negative_control_imaginary_singular", bool(np.isclose(det_osc, 0.0, atol=1e-12)), f"det_osc = {det_osc:.2e}")

# Unstable A gives non-positive definite P
A_unstable = np.array([[1.0, 0.0], [0.0, -2.0]])
P_unstable = linalg.solve_continuous_lyapunov(A_unstable.T, -np.eye(2))
c.check("negative_control_unstable_not_posdef", bool(P_unstable[0, 0] < 0), f"P_unstable[0,0] = {P_unstable[0,0]}")

c.finish()
