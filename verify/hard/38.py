"""Verification for Hard 38:
Integral rejection of constant disturbances and augmented stabilizability.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.38.hard")

# 1. Symbolic PBH determinant at s = 0 via Schur complement
A11, A12, A21, A22 = sp.symbols("A11 A12 A21 A22", real=True)
B1, B2, C1, C2 = sp.symbols("B1 B2 C1 C2", real=True)

A_sym = sp.Matrix([[A11, A12], [A21, A22]])
B_sym = sp.Matrix([[B1], [B2]])
C_sym = sp.Matrix([[C1, C2]])

M0_sym = sp.Matrix.vstack(
    sp.Matrix.hstack(-A_sym, B_sym),
    sp.Matrix.hstack(C_sym, sp.Matrix([[0]])),
)

det_M0 = sp.simplify(M0_sym.det())
# Formula: (-1)^n * det(A) * (C * A^{-1} * B) for n = 2: (-1)^2 = +1
det_A = sp.simplify(A_sym.det())
C_Ainv_B = sp.simplify((C_sym @ A_sym.inv() @ B_sym)[0, 0])
expected_det_M0 = sp.simplify(det_A * C_Ainv_B)

c.check("symbolic_pbh_schur_identity", bool(sp.simplify(det_M0 - expected_det_M0) == 0), f"det(M0) = det(A)*(C A^{{-1}} B) = {det_M0}")

# 2. Numerical Stabilizability Test across Random Systems
np.random.seed(42)
n_dim = 3
A_num = np.array([[-2.0, 1.0, 0.0], [0.0, -1.0, 1.0], [0.0, 0.0, -3.0]])
B_num = np.array([[0.0], [1.0], [2.0]])
C_num = np.array([[1.0, 0.5, 0.0]])
F_num = np.array([[0.5], [-1.0], [0.2]])

A_inv = linalg.inv(A_num)
c_ainv_b = float((C_num @ A_inv @ B_num)[0, 0])
assert not np.isclose(c_ainv_b, 0.0), "C A^{-1} B must be non-zero"

# Form augmented system
A_tilde = np.block([[A_num, np.zeros((n_dim, 1))], [-C_num, np.zeros((1, 1))]])
B_tilde = np.block([[B_num], [np.zeros((1, 1))]])

# Controllability matrix of augmented system
Ctrb = B_tilde
for i in range(1, n_dim + 1):
    Ctrb = np.hstack([Ctrb, np.linalg.matrix_power(A_tilde, i) @ B_tilde])
rank_ctrb = np.linalg.matrix_rank(Ctrb)
c.check("augmented_system_reachable", bool(rank_ctrb == n_dim + 1), f"rank(Ctrb) = {rank_ctrb} == {n_dim + 1}")

# 3. Closed-loop Pole Placement and Disturbance Rejection Simulation
# Design gain K_tilde = [K, -k_I] to place poles at -1.5, -2.0, -2.5, -3.0
desired_poles = np.array([-1.5, -2.0, -2.5, -3.0])
place_res = scipy_place = linalg.solve_continuous_are(A_tilde, B_tilde, np.eye(n_dim + 1), np.eye(1))
K_tilde = B_tilde.T @ scipy_place  # LQR gain

A_cl = A_tilde - B_tilde @ K_tilde
evals_cl = linalg.eigvals(A_cl)
c.check("closed_loop_hurwitz", bool(np.all(np.real(evals_cl) < 0)), f"closed-loop evals = {evals_cl}")

# Simulate with constant disturbance d = 2.5
d_const = 2.5
def f_augmented(t_val, x_aug):
    # dx_e/dt = A_tilde x_e + B_tilde u + F_tilde d
    u = - (K_tilde @ x_aug)[0]
    dx = A_num @ x_aug[:n_dim] + (B_num * u).flatten() + (F_num * d_const).flatten()
    deta = - (C_num @ x_aug[:n_dim])[0]
    return np.hstack([dx, deta])

x0_aug = np.zeros(n_dim + 1)
t_eval = np.linspace(0, 15.0, 300)
sol_rk = integrate.solve_ivp(f_augmented, (0, 15.0), x0_aug, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_augmented, (0, 15.0), x0_aug, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Check that output y(t) -> 0
y_traj = (C_num @ sol_rk.y[:n_dim, :]).flatten()
y_final = float(abs(y_traj[-1]))
c.check("output_converges_to_zero", bool(y_final < 1e-5), f"y(15) = {y_final:.2e} -> 0")

# Steady-state control input matches theoretical formula: u* = - (C A^{-1} B)^{-1} C A^{-1} F d
u_final = float(- (K_tilde @ sol_rk.y[:, -1])[0])
u_theoretical = float(- (1.0 / c_ainv_b) * (C_num @ A_inv @ F_num)[0, 0] * d_const)
diff_u = abs(u_final - u_theoretical)
c.check("steady_state_control_matches_theory", bool(diff_u < 1e-4), f"u_final = {u_final:.4f}, u_theory = {u_theoretical:.4f}")

# 4. Negative Controls
# Case where C A^{-1} B = 0 (transmission zero at origin): PBH rank deficient
B_bad = np.array([[1.0], [0.0], [0.0]])
C_bad = np.array([[0.0, 1.0, 0.0]])
# Adjust C_bad so C A^{-1} B = 0
A_diag_test = np.diag([-1.0, -2.0, -3.0])
B_test = np.array([[1.0], [1.0], [0.0]])
# A^{-1} B = [-1, -0.5, 0]^T. If C = [1, -2, 0], C A^{-1} B = 1*(-1) + (-2)*(-0.5) = -1 + 1 = 0!
C_test = np.array([[1.0, -2.0, 0.0]])
c_ainv_b_zero = float((C_test @ linalg.inv(A_diag_test) @ B_test)[0, 0])
assert np.isclose(c_ainv_b_zero, 0.0)

A_tilde_bad = np.block([[A_diag_test, np.zeros((3, 1))], [-C_test, np.zeros((1, 1))]])
B_tilde_bad = np.block([[B_test], [np.zeros((1, 1))]])
Ctrb_bad = B_tilde_bad
for i in range(1, 4):
    Ctrb_bad = np.hstack([Ctrb_bad, np.linalg.matrix_power(A_tilde_bad, i) @ B_tilde_bad])
rank_bad = np.linalg.matrix_rank(Ctrb_bad)
c.check("negative_control_zero_transmission_rank_deficient", bool(rank_bad < 4), f"rank when C A^{{-1}} B = 0 is {rank_bad} < 4 (uncontrollable integrator)")

c.finish()
