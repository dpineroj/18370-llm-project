"""Verification for Hard 34:
Matrix exponential of planar underdamped modal block.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.34.hard")

# 1. Symbolic Derivation
zeta, omega0, t = sp.symbols("zeta omega0 t", positive=True)
omega_d = sp.symbols("omega_d", positive=True)

A_sym = sp.Matrix([[-zeta * omega0, omega_d], [-omega_d, -zeta * omega0]])

# Decompose A = (-zeta*omega0)*I + omega_d*J
I2 = sp.eye(2)
J = sp.Matrix([[0, 1], [-1, 0]])
c.check("matrix_decomposition", bool(sp.simplify(A_sym - ((-zeta * omega0) * I2 + omega_d * J)) == sp.zeros(2, 2)), "A = -zeta*omega0*I + omega_d*J")

# Verify J^2 = -I
c.check("J_squared_is_minus_I", bool(J**2 == -I2), "J^2 = -I")

# Analytical formula for e^{At}
exp_At_formula = sp.exp(-zeta * omega0 * t) * sp.Matrix([
    [sp.cos(omega_d * t), sp.sin(omega_d * t)],
    [-sp.sin(omega_d * t), sp.cos(omega_d * t)],
])

# Value at t = 0
exp_0 = exp_At_formula.subs(t, 0)
c.check("initial_value_is_identity", bool(exp_0 == I2), f"exp(0) = {exp_0}")

# Differentiate with respect to t
d_exp_dt = sp.diff(exp_At_formula, t)
A_times_exp = sp.simplify(A_sym @ exp_At_formula)
diff_deriv = sp.simplify(d_exp_dt - A_times_exp)
c.check("time_derivative_matches_A_exp", bool(diff_deriv == sp.zeros(2, 2)), "d/dt exp(At) = A * exp(At)")

# 2. Rotation matrix properties
R_t = sp.Matrix([
    [sp.cos(omega_d * t), sp.sin(omega_d * t)],
    [-sp.sin(omega_d * t), sp.cos(omega_d * t)],
])
det_R = sp.simplify(R_t.det())
c.check("rotation_matrix_det_one", bool(det_R == 1), f"det(R) = {det_R}")

orth_err = sp.simplify(R_t.T @ R_t - I2)
c.check("rotation_matrix_orthogonal", bool(orth_err == sp.zeros(2, 2)), "R^T * R = I")

# 3. Numerical Comparison with scipy.linalg.expm
np.random.seed(42)
test_params = [
    (0.1, 5.0),
    (0.5, 2.0),
    (0.8, 10.0),
    (0.0, 3.0),  # undamped
]

all_expm_matched = True
for z_val, w0_val in test_params:
    wd_val = w0_val * np.sqrt(1.0 - z_val**2)
    A_num = np.array([[-z_val * w0_val, wd_val], [-wd_val, -z_val * w0_val]])
    for t_val in [0.0, 0.2, 0.5, 1.0, 2.5]:
        expm_scipy = linalg.expm(A_num * t_val)
        decay = np.exp(-z_val * w0_val * t_val)
        rot = np.array([
            [np.cos(wd_val * t_val), np.sin(wd_val * t_val)],
            [-np.sin(wd_val * t_val), np.cos(wd_val * t_val)],
        ])
        expm_calc = decay * rot
        if not np.allclose(expm_scipy, expm_calc, atol=1e-12):
            all_expm_matched = False

c.check("numerical_expm_matches_formula", bool(all_expm_matched), "scipy expm matches formula to 1e-12 across parameters")

# 4. Dual ODE Simulation
zeta_sim = 0.3
omega0_sim = 4.0
omega_d_sim = omega0_sim * np.sqrt(1.0 - zeta_sim**2)
A_sim = np.array([[-zeta_sim * omega0_sim, omega_d_sim], [-omega_d_sim, -zeta_sim * omega0_sim]])

def f_ode(time_val, state):
    return A_sim @ state

x0 = np.array([1.0, -0.5])
t_eval = np.linspace(0, 3.0, 150)
sol_rk = integrate.solve_ivp(f_ode, (0, 3.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_ode, (0, 3.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Compare with exact analytical trajectory
x_exact = np.zeros_like(sol_rk.y)
for idx, ti in enumerate(t_eval):
    decay = np.exp(-zeta_sim * omega0_sim * ti)
    rot = np.array([
        [np.cos(omega_d_sim * ti), np.sin(omega_d_sim * ti)],
        [-np.sin(omega_d_sim * ti), np.cos(omega_d_sim * ti)],
    ])
    x_exact[:, idx] = decay * (rot @ x0)

diff_exact = float(np.max(np.abs(sol_rk.y - x_exact)))
c.check("ode_matches_exact_trajectory", bool(diff_exact < 1e-8), f"diff_exact = {diff_exact:.2e}")

# 5. Negative Controls
# Undamped limit: norm of trajectory is constant ||x(t)|| = ||x(0)||
sol_undamped = integrate.solve_ivp(
    lambda t_v, s: np.array([[0.0, 4.0], [-4.0, 0.0]]) @ s,
    (0, 2.0),
    [1.0, 0.0],
    method="RK45",
    rtol=1e-10,
    atol=1e-12,
)
norm_undamped = np.sqrt(sol_undamped.y[0] ** 2 + sol_undamped.y[1] ** 2)
c.check("negative_control_undamped_norm_conserved", bool(np.allclose(norm_undamped, 1.0, atol=1e-10)), "Undamped preserves norm")

# Overdamped case: zeta >= 1 leads to real eigenvalues, no oscillations
zeta_over = 1.5
lam1_over = -zeta_over * omega0_sim + omega0_sim * np.sqrt(zeta_over**2 - 1.0)
lam2_over = -zeta_over * omega0_sim - omega0_sim * np.sqrt(zeta_over**2 - 1.0)
c.check("negative_control_overdamped_real_spectrum", bool(np.isreal(lam1_over) and np.isreal(lam2_over)), "Overdamped eigenvalues are purely real")

c.finish()
