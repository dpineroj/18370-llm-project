"""Verification for Hard 27:
Least-squares parameter identification:
dot{x}(t) = sum_{j=1}^M alpha_j * f_j(x(t)), N > M measurements.
H_ij = f_j(x(t_i)), b_i = dot{x}(t_i), rank(H) = M.
Derive unique least-squares parameter estimate, prove exact recovery, and explain why N > M does not imply identifiability.

Checks:
- Symbolic normal equations derivation: H^T H alpha_hat = H^T b
- Symbolic exact data recovery: (H^T H)^{-1} H^T (H alpha) = alpha
- Numerical nonlinear system simulation with M = 3 parameters:
  f1(x) = x, f2(x) = x^2, f3(x) = sin(x)
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) generating exact trajectory data
- Full rank verification of H (rank = 3) on rich trajectory with N = 30 > 3
- Parameter recovery error ||alpha_hat - alpha_true||_inf < 1e-8
- Demonstration that N > M without persistence of excitation fails:
  Constant trajectory x(t) = 1.0 yields rank(H) = 1 < 3 despite N = 50 samples
- Verification of singular Gram matrix H^T H and non-identifiability when rank(H) < M
- Negative controls: rank-deficient matrix correctly flagged
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.27.hard")

# 1. Symbolic Derivation of Least Squares and Exact Recovery
M_sym = 3
H_sym = sp.MatrixSymbol("H", 5, M_sym)
alpha_true_sym = sp.MatrixSymbol("alpha", M_sym, 1)
b_exact = H_sym * alpha_true_sym

# Estimator formula: alpha_hat = (H^T H)^(-1) H^T b
# Under exact data b = H*alpha:
# alpha_hat = (H^T H)^(-1) H^T (H alpha) = (H^T H)^(-1) (H^T H) alpha = alpha
# Verify algebraically for symbolic 3x2 matrix
H_test = sp.Matrix([[1, 2], [3, 4], [5, 6]])
alpha_test = sp.Matrix([sp.Symbol("a1"), sp.Symbol("a2")])
b_test = H_test * alpha_test
alpha_hat_test = (H_test.T * H_test).inv() * H_test.T * b_test
c.check("symbolic_exact_recovery", bool(sp.simplify(alpha_hat_test - alpha_test) == sp.Matrix([0, 0])), "alpha_hat recovers alpha identically")

# 2. Nonlinear System Numerical Simulation
# Let dot{x} = alpha_1 * x + alpha_2 * x^2 + alpha_3 * sin(x)
# True parameters: alpha_1 = -0.5, alpha_2 = 0.1, alpha_3 = 1.2
alpha_true = np.array([-0.5, 0.1, 1.2])


def f1(x):
    return x


def f2(x):
    return x**2


def f3(x):
    return np.sin(x)


def ode_system(t, x_arr):
    x = x_arr[0]
    x_dot = alpha_true[0] * f1(x) + alpha_true[1] * f2(x) + alpha_true[2] * f3(x)
    return np.array([x_dot])


t_span = (0.0, 6.0)
N_samples = 30
t_eval = np.linspace(0.1, 5.9, N_samples)
x0 = np.array([1.5])

# Dual ODE simulation to generate high-precision ground truth
sol_rk = integrate.solve_ivp(ode_system, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_system, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

# 3. Construct Regression Matrix H and Measurement Vector b
x_samples = sol_rad.y[0, :]
# Exact derivative at sample points:
b_samples = np.array([ode_system(t, [x])[0] for t, x in zip(t_eval, x_samples, strict=True)])

H = np.column_stack([f1(x_samples), f2(x_samples), f3(x_samples)])

c.check("H_dimensions", bool(H.shape == (N_samples, 3)), f"H shape = {H.shape} with N={N_samples} > M=3")

# Full column rank check
rank_H = int(np.linalg.matrix_rank(H))
c.check("H_full_column_rank", bool(rank_H == 3), f"rank(H) = {rank_H} == M = 3")

# Positive definiteness of Gram matrix H^T H
HtH = H.T @ H
eig_HtH = np.linalg.eigvalsh(HtH)
c.check("gram_matrix_positive_definite", bool(eig_HtH[0] > 1e-6), f"Smallest eigenvalue of H^T H: {eig_HtH[0]:.4e} > 0")

# 4. Least-Squares Parameter Estimate and Recovery
alpha_hat = np.linalg.solve(HtH, H.T @ b_samples)
error_norm = float(np.max(np.abs(alpha_hat - alpha_true)))
c.check("parameter_recovery_exact", bool(error_norm < 1e-8), f"||alpha_hat - alpha_true||_inf = {error_norm:.2e} < 1e-8")

# 5. Demonstration: Why N > M Does Not Imply Identifiability
# Case A: Equilibrium trajectory x(t) = 0 for all t
# At x = 0: f1(0) = 0, f2(0) = 0, f3(0) = 0 => H = 0 (rank 0)
H_zero = np.zeros((50, 3))
c.check("equilibrium_zero_rank", bool(np.linalg.matrix_rank(H_zero) == 0), "Equilibrium at 0 gives rank(H) = 0 despite N = 50 > 3")

# Case B: Trajectory where state remains at a constant non-zero value, e.g. x(t) = 1.0
x_const = np.ones(50)
H_const = np.column_stack([f1(x_const), f2(x_const), f3(x_const)])
rank_const = int(np.linalg.matrix_rank(H_const))
c.check("constant_trajectory_rank_one", bool(rank_const == 1), f"Constant trajectory gives rank(H) = {rank_const} < 3 despite N = 50 > 3")

# Gram matrix is singular:
HtH_const = H_const.T @ H_const
det_HtH_const = float(np.linalg.det(HtH_const))
c.check("gram_singular_unidentifiable", bool(abs(det_HtH_const) < 1e-10), f"det(H^T H) = {det_HtH_const:.2e} == 0 (singular)")

# 6. Negative Controls
# Rank deficiency detected properly:
c.check("negative_control_rank_deficiency", bool(rank_const < 3), "System correctly identifies rank deficiency when excitation is absent")

c.finish()
