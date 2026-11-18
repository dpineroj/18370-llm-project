"""Verification for Hard 48:
Kalman decomposition via diagonalization, modal reachability/observability, and zero transfer function.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.48.hard")

# 1. System Matrices
A_sym = sp.Matrix([
    [-2, 1, -1, 2],
    [1, -3, 0, 2],
    [1, 1, -4, 2],
    [0, 1, -1, -1],
])
B_sym = sp.Matrix([[2], [2], [2], [1]])
C_sym = sp.Matrix([[0, 1, -1, 0]])
D_sym = sp.Matrix([[0]])

# 2. Diagonalization and Eigenbasis
# Compute eigenvalues and eigenvectors
P_sym, D_diag = A_sym.diagonalize()

expected_eigenvalues = {-4: 1, -3: 1, -2: 1, -1: 1}
actual_eigenvalues = A_sym.eigenvals()
c.check("eigenvalues_distinct_integers", bool(actual_eigenvalues == expected_eigenvalues), f"eigenvals = {actual_eigenvalues}")

# Modal input and output vectors:
# With z = T^{-1} x: dot{z} = D_diag z + B_modal u, y = C_modal z
B_modal = sp.simplify(P_sym.inv() @ B_sym)
C_modal = sp.simplify(C_sym @ P_sym)

# Identify which diagonal entry corresponds to which eigenvalue
diag_entries = [D_diag[i, i] for i in range(4)]
eval_to_idx = {D_diag[i, i]: i for i in range(4)}

# For lambda = -1: reachable (non-zero B entry), unobservable (zero C entry)
idx_m1 = eval_to_idx[-1]
c.check("lambda_minus_1_reachable", bool(B_modal[idx_m1, 0] != 0), f"B_modal[-1] = {B_modal[idx_m1, 0]}")
c.check("lambda_minus_1_unobservable", bool(C_modal[0, idx_m1] == 0), f"C_modal[-1] = {C_modal[0, idx_m1]}")

# For lambda = -4: unreachable (zero B entry), observable (non-zero C entry)
idx_m4 = eval_to_idx[-4]
c.check("lambda_minus_4_unreachable", bool(B_modal[idx_m4, 0] == 0), f"B_modal[-4] = {B_modal[idx_m4, 0]}")
c.check("lambda_minus_4_observable", bool(C_modal[0, idx_m4] != 0), f"C_modal[-4] = {C_modal[0, idx_m4]}")

# For lambda = -3 and -2: unreachable and unobservable
idx_m3 = eval_to_idx[-3]
idx_m2 = eval_to_idx[-2]
c.check("lambda_minus_3_unreachable_unobservable", bool(B_modal[idx_m3, 0] == 0 and C_modal[0, idx_m3] == 0), "lambda=-3 is unreachable and unobservable")
c.check("lambda_minus_2_unreachable_unobservable", bool(B_modal[idx_m2, 0] == 0 and C_modal[0, idx_m2] == 0), "lambda=-2 is unreachable and unobservable")

# 3. Kalman Decomposition Subspace Dimensions:
dim_ro = sum(1 for i in range(4) if B_modal[i, 0] != 0 and C_modal[0, i] != 0)
dim_r_unobs = sum(1 for i in range(4) if B_modal[i, 0] != 0 and C_modal[0, i] == 0)
dim_unreach_obs = sum(1 for i in range(4) if B_modal[i, 0] == 0 and C_modal[0, i] != 0)
dim_unreach_unobs = sum(1 for i in range(4) if B_modal[i, 0] == 0 and C_modal[0, i] == 0)

c.check("kalman_dim_ro_zero", bool(dim_ro == 0), f"dim(x_ro) = {dim_ro}")
c.check("kalman_dim_r_unobs_one", bool(dim_r_unobs == 1), f"dim(x_r_unobs) = {dim_r_unobs}")
c.check("kalman_dim_unreach_obs_one", bool(dim_unreach_obs == 1), f"dim(x_unreach_obs) = {dim_unreach_obs}")
c.check("kalman_dim_unreach_unobs_two", bool(dim_unreach_unobs == 2), f"dim(x_unreach_unobs) = {dim_unreach_unobs}")

# 4. Transfer Function is Identically Zero
s = sp.symbols("s")
G_sym = sp.simplify((C_sym @ (s * sp.eye(4) - A_sym).inv() @ B_sym)[0, 0])
c.check("transfer_function_identically_zero", bool(G_sym == 0), f"G(s) = {G_sym}")

# 5. Dual ODE Simulation
A_num = np.array(A_sym).astype(float)
B_num = np.array(B_sym).astype(float)
C_num = np.array(C_sym).astype(float)

# Simulate driven system from zero initial state under u(t) = sin(2t) + 1.0
def f_sys(t_val, x_val):
    u_val = float(np.sin(2.0 * t_val) + 1.0)
    return A_num @ x_val + (B_num * u_val).flatten()

x0 = np.zeros(4)
t_eval = np.linspace(0.0, 5.0, 100)

sol_rk = integrate.solve_ivp(f_sys, (0, 5.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_sys, (0, 5.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Output y(t) = C x(t) must be identically zero for all t because input reaches only unobservable mode
y_traj = (C_num @ sol_rk.y).flatten()
max_y_response = float(np.max(np.abs(y_traj)))
c.check("driven_output_identically_zero", bool(max_y_response < 1e-12), f"max|y(t)| = {max_y_response:.2e}")

# 6. Negative Control: Initial condition in observable subspace (v1) produces non-zero output
v1_num = np.array(P_sym[:, idx_m4]).astype(float).flatten()
sol_free = integrate.solve_ivp(lambda t_v, x_v: A_num @ x_v, (0, 5.0), v1_num, method="RK45", rtol=1e-10, atol=1e-12)
y_free = (C_num @ sol_free.y).flatten()
max_y_free = float(np.max(np.abs(y_free)))
c.check("negative_control_observable_mode_produces_output", bool(max_y_free > 1.0), f"max|y_free(t)| = {max_y_free:.2f} > 1.0")

# Re-check (2026-11-18): the printed modal matrix T and its printed inverse.
# Each column of T must be an eigenvector of the problem's A (eigenvalues -4, -3, -2, -1 in order),
# and the printed T^{-1} must satisfy T^{-1} T = I and T^{-1} A T = diag(-4, -3, -2, -1).
R = sp.Rational
T_printed = sp.Matrix([[1, 0, 1, 2], [-5, 1, 1, 2], [1, 1, 1, 2], [2, 0, 0, 1]])
Tinv_printed = sp.Matrix([
    [0, R(-1, 6), R(1, 6), 0],
    [-1, 0, 1, 0],
    [1, R(-1, 2), R(1, 2), -2],
    [0, R(1, 3), R(-1, 3), 1],
])
cols_are_eigvecs = all(
    (A_sym - lam * sp.eye(4)) * T_printed[:, j] == sp.zeros(4, 1) for j, lam in enumerate([-4, -3, -2, -1])
)
c.check("recheck_T_columns_eigenvectors", bool(cols_are_eigvecs), "A v_j = lambda_j v_j for printed T")
c.check("recheck_printed_Tinv", bool(Tinv_printed * T_printed == sp.eye(4)), f"Tinv*T = {Tinv_printed * T_printed}")
c.check("recheck_printed_Tinv_diagonalizes",
        bool(Tinv_printed * A_sym * T_printed == sp.diag(-4, -3, -2, -1)
             and Tinv_printed * B_sym == sp.Matrix([0, 0, 0, 1])),
        f"Tinv A T = {Tinv_printed * A_sym * T_printed}, Tinv B = {(Tinv_printed * B_sym).T}")

c.finish()
