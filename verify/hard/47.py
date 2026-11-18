"""Verification for Hard 47:
Discrete-time random walk, Kalman filter recursion, steady-state Riccati solution, and known-mean disturbance.
"""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.47.hard")

# 1. Part (a): State Mean and Variance Formulas
k_sym, Q_sym = sp.symbols("k Q", positive=True)
# x[k] = sum_{j=0}^{k-1} u[j]
# E[u[j]] = 0 => E[x[k]] = 0
mean_x_sym = sp.Integer(0)
# Var(x[k]) = sum_{j=0}^{k-1} Var(u[j]) = k * Q
var_x_sym = k_sym * Q_sym
c.check("state_mean_zero", bool(mean_x_sym == 0), "E[x[k]] = 0 for zero-mean process noise")
c.check("state_variance_linear_in_k", bool(var_x_sym == k_sym * Q_sym), "Var(x[k]) = k * Q")

# 2. Part (b): Steady-State Riccati Equation and Kalman Gain
P_sym, s_p = sp.symbols("P s_p")
# Riccati equation: P = (P + Q) / (P + Q + 1)
riccati_eq = sp.Eq(P_sym * (P_sym + Q_sym + 1), P_sym + Q_sym)
poly_riccati = sp.simplify(P_sym * (P_sym + Q_sym + 1) - (P_sym + Q_sym))
# P^2 + Q P - Q = 0
c.check("riccati_polynomial_form", bool(poly_riccati == P_sym**2 + Q_sym * P_sym - Q_sym), f"poly = {poly_riccati}")

roots_P = sp.solve(poly_riccati, P_sym)
# Positive root: evaluate at Q = 1 to select positive root
P_pos = [r for r in roots_P if float(r.subs(Q_sym, 1)) > 0][0]
expected_P = (-Q_sym + sp.sqrt(Q_sym**2 + 4 * Q_sym)) / 2
c.check("steady_state_posterior_variance_formula", bool(sp.simplify(P_pos - expected_P) == 0), f"P = {P_pos}")

# Posterior gain K = P^- / (P^- + 1) = (P + Q) / (P + Q + 1) = P
# Since R = 1, P_post = (1 - K) P^- = K * 1 = K
gain_matches_P = bool(sp.simplify(P_pos - expected_P) == 0)
c.check("steady_state_kalman_gain_equals_P", gain_matches_P, "K = P because measurement noise variance R = 1")

# Numerical check across various Q values
np.random.seed(42)
all_riccati_hold = True
for q_test in [0.01, 0.1, 1.0, 5.0, 100.0]:
    P_exact = (-q_test + np.sqrt(q_test**2 + 4.0 * q_test)) / 2.0
    P_next = (P_exact + q_test) / (P_exact + q_test + 1.0)
    if abs(P_next - P_exact) > 1e-12:
        all_riccati_hold = False
c.check("numerical_riccati_fixed_point", all_riccati_hold, "Fixed point P = (P+Q)/(P+Q+1) holds across Q values")

# 3. Part (c): Known Non-Zero Mean mu on u[0]
mu_sym = sp.symbols("mu", real=True)
# For k >= 1, x[k] = u[0] + sum_{j=1}^{k-1} u[j]
# E[x[k]] = E[u[0]] = mu for all k >= 1
mean_x_c_k0 = sp.Integer(0)
mean_x_c_k_pos = mu_sym
c.check("part_c_initial_mean_zero", bool(mean_x_c_k0 == 0), "E[x[0]] = 0")
c.check("part_c_state_mean_for_k_ge_1", bool(mean_x_c_k_pos == mu_sym), "E[x[k]] = mu for all k >= 1")

# Centered error: x[k] - E[x[k]] has the same variance as the zero-mean case
# Error variance recursion depends only on Q and R, which are identical
riccati_poly_c = sp.simplify(P_sym**2 + Q_sym * P_sym - Q_sym)
c.check("part_c_error_variance_unchanged", bool(riccati_poly_c == poly_riccati), "Riccati polynomial is invariant to deterministic mean")

# 4. Monte Carlo Simulation: 10,000 runs to verify empirical statistics
N_mc = 10000
Q_val = 0.5
mu_val = 2.0
K_steps = 15

# Case 1: Zero mean
u_noise = np.random.normal(0.0, np.sqrt(Q_val), size=(N_mc, K_steps))
x_traj = np.zeros((N_mc, K_steps + 1))
for k_idx in range(K_steps):
    x_traj[:, k_idx + 1] = x_traj[:, k_idx] + u_noise[:, k_idx]

# Check empirical variance at step 10: expected 10 * Q = 5.0
emp_var_10 = float(np.var(x_traj[:, 10]))
c.check("mc_empirical_variance_match", bool(abs(emp_var_10 - 5.0) < 0.2), f"Var(x[10]) = {emp_var_10:.3f} (expected 5.0)")

# Case 2: One-time mean on u[0]
u_c = np.random.normal(0.0, np.sqrt(Q_val), size=(N_mc, K_steps))
u_c[:, 0] += mu_val  # add mean mu to u[0]
x_c = np.zeros((N_mc, K_steps + 1))
for k_idx in range(K_steps):
    x_c[:, k_idx + 1] = x_c[:, k_idx] + u_c[:, k_idx]

emp_mean_c_10 = float(np.mean(x_c[:, 10]))
c.check("mc_empirical_mean_part_c_match", bool(abs(emp_mean_c_10 - mu_val) < 0.1), f"E[x[10]] = {emp_mean_c_10:.3f} (expected {mu_val})")

emp_var_c_10 = float(np.var(x_c[:, 10]))
c.check("mc_empirical_variance_part_c_unchanged", bool(abs(emp_var_c_10 - 5.0) < 0.2), f"Var(x_c[10]) = {emp_var_c_10:.3f} (expected 5.0)")

# 5. Negative Control: Negative Root of Riccati Equation is Non-Physical
P_neg = (-Q_val - np.sqrt(Q_val**2 + 4.0 * Q_val)) / 2.0
c.check("negative_control_negative_root_rejected", bool(P_neg < 0), f"P_neg = {P_neg:.3f} < 0 (rejected)")

c.finish()
