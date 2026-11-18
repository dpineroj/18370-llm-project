"""Verification for Hard 51:
Kalman decomposition transfer function invariance to unobservable and unreachable modes.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.51.hard")

# 1. Symbolic Block Matrix Derivation
s = sp.symbols("s")
A_ro, A_ru, A_uo, A_uu = sp.symbols("A_ro A_ru A_uo A_uu")
A_13, A_21, A_23, A_24, A_43 = sp.symbols("A_13 A_21 A_23 A_24 A_43")
B_ro, B_ru = sp.symbols("B_ro B_ru")
C_ro, C_uo = sp.symbols("C_ro C_uo")

# Full 4-block system matrices
A_sym = sp.Matrix([
    [A_ro, 0, A_13, 0],
    [A_21, A_ru, A_23, A_24],
    [0, 0, A_uo, 0],
    [0, 0, A_43, A_uu],
])
B_sym = sp.Matrix([[B_ro], [B_ru], [0], [0]])
C_sym = sp.Matrix([[C_ro, 0, C_uo, 0]])

# Resolvent (sI - A)^{-1}
sI_minus_A = s * sp.eye(4) - A_sym
resolvent = sI_minus_A.inv()

G_full_sym = sp.simplify((C_sym @ resolvent @ B_sym)[0, 0])
expected_G = sp.simplify(C_ro * (s - A_ro)**(-1) * B_ro)

c.check("symbolic_transfer_function_cancellation", bool(sp.simplify(G_full_sym - expected_G) == 0), f"G_full = {G_full_sym}")

# 2. Invariance to Asterisk Coupling Blocks
# The transfer function has zero partial derivative with respect to all coupling terms:
c.check("invariant_to_A13", bool(sp.diff(G_full_sym, A_13) == 0), "dG/dA13 = 0")
c.check("invariant_to_A21", bool(sp.diff(G_full_sym, A_21) == 0), "dG/dA21 = 0")
c.check("invariant_to_A23", bool(sp.diff(G_full_sym, A_23) == 0), "dG/dA23 = 0")
c.check("invariant_to_A24", bool(sp.diff(G_full_sym, A_24) == 0), "dG/dA24 = 0")
c.check("invariant_to_A43", bool(sp.diff(G_full_sym, A_43) == 0), "dG/dA43 = 0")
c.check("invariant_to_Bru", bool(sp.diff(G_full_sym, B_ru) == 0), "dG/dBru = 0")
c.check("invariant_to_Cuo", bool(sp.diff(G_full_sym, C_uo) == 0), "dG/dCuo = 0")

# 3. Numerical Verification across Random Systems
np.random.seed(42)
all_numeric_matched = True
for _ in range(5):
    # Construct random stable blocks
    a_ro = -1.0 - np.random.rand()
    a_ru = -2.0 - np.random.rand()
    a_uo = -3.0 - np.random.rand()
    a_uu = -4.0 - np.random.rand()

    a_13, a_21, a_23, a_24, a_43 = np.random.randn(5)
    b_ro, b_ru = np.random.randn(2)
    c_ro, c_uo = np.random.randn(2)

    A_n = np.array([
        [a_ro, 0.0, a_13, 0.0],
        [a_21, a_ru, a_23, a_24],
        [0.0, 0.0, a_uo, 0.0],
        [0.0, 0.0, a_43, a_uu],
    ])
    B_n = np.array([[b_ro], [b_ru], [0.0], [0.0]])
    C_n = np.array([[c_ro, 0.0, c_uo, 0.0]])

    w_vals = np.logspace(-1, 2, 20)
    for w in w_vals:
        s_val = 1j * w
        G_full_n = (C_n @ linalg.inv(s_val * np.eye(4) - A_n) @ B_n)[0, 0]
        G_ro_n = c_ro * (1.0 / (s_val - a_ro)) * b_ro
        if abs(G_full_n - G_ro_n) > 1e-12:
            all_numeric_matched = False

c.check("numerical_frequency_response_match", all_numeric_matched, "Frequency response matches G_ro across random parameter sets")

# 4. Dual ODE Simulation
# Compare full 4-state output y_full(t) with 1-state output y_ro(t)
a_ro, a_ru, a_uo, a_uu = -1.5, -2.5, -3.5, -4.5
a_13, a_21, a_23, a_24, a_43 = 0.5, 0.7, -0.3, 0.8, -0.4
b_ro, b_ru = 1.2, 0.9
c_ro, c_uo = 2.0, 1.5

A_sim = np.array([
    [a_ro, 0.0, a_13, 0.0],
    [a_21, a_ru, a_23, a_24],
    [0.0, 0.0, a_uo, 0.0],
    [0.0, 0.0, a_43, a_uu],
])
B_sim = np.array([[b_ro], [b_ru], [0.0], [0.0]])
C_sim = np.array([[c_ro, 0.0, c_uo, 0.0]])

def f_kalman(t_val, state):
    # state: [x1, x2, x3, x4, x_ro]
    x_full = state[0:4]
    x_ro = state[4:5]
    u_val = float(np.sin(3.0 * t_val) + np.cos(t_val))

    dx_full = A_sim @ x_full + (B_sim * u_val).flatten()
    dx_ro = np.array([a_ro * x_ro[0] + b_ro * u_val])
    return np.concatenate([dx_full, dx_ro])

z0 = np.zeros(5)
t_eval = np.linspace(0.0, 5.0, 100)

sol_rk = integrate.solve_ivp(f_kalman, (0, 5.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_kalman, (0, 5.0), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Compare output y_full(t) = C_sim x_full(t) with y_ro(t) = c_ro * x_ro(t)
y_full_traj = (C_sim @ sol_rk.y[0:4, :]).flatten()
y_ro_traj = c_ro * sol_rk.y[4, :]
diff_y = float(np.max(np.abs(y_full_traj - y_ro_traj)))
c.check("ode_output_identically_matches_ro", bool(diff_y < 1e-11), f"diff_y = {diff_y:.2e}")

# 5. Negative Control: If B enters unreachable subspace (B_uo != 0), output deviates
B_corrupt = B_sim.copy()
B_corrupt[2, 0] = 1.0  # excite unreachable/observable state
sol_corrupt = integrate.solve_ivp(
    lambda t_v, s: A_sim @ s + (B_corrupt * float(np.sin(3.0 * t_v) + np.cos(t_v))).flatten(),
    (0, 5.0),
    np.zeros(4),
    t_eval=t_eval,
    method="RK45",
    rtol=1e-10,
    atol=1e-12,
)
y_corrupt = (C_sim @ sol_corrupt.y).flatten()
diff_corrupt = float(np.max(np.abs(y_corrupt - y_ro_traj)))
c.check("negative_control_unreachable_excitation_deviates", bool(diff_corrupt > 0.1), f"diff_corrupt = {diff_corrupt:.2f} > 0.1")

c.finish()
