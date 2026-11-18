"""Verification for Hard 26:
Proof that || |W1 S| + |W2 T| ||_inf < 1 implies || |W1 S|^2 + |W2 T|^2 ||_inf < 1.

Checks:
- Symbolic proof that for any non-negative u, v >= 0:
  u^2 + v^2 = (u + v)^2 - 2uv <= (u + v)^2
- Norm inequality: sup(u^2 + v^2) <= (sup(u + v))^2 = M^2 < 1 when M < 1
- Verification on concrete system: P(s) = 1/(s+1), C(s) = 2, W1 = 0.4, W2 = 0.4
- Numerical computation of M = || |W1 S| + |W2 T| ||_inf and M_sq = || |W1 S|^2 + |W2 T|^2 ||_inf
- Verification that M_sq <= M^2 < 1 across 10000 frequency points
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) of closed-loop response
- Negative controls:
  * Non-negativity requirement: if u or v can be negative, u^2 + v^2 <= (u+v)^2 fails
  * Non-equivalence of converse: u^2 + v^2 < 1 does not imply u + v < 1 (e.g., u=0.6, v=0.6)
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.26.hard")

# 1. Symbolic Pointwise Inequality
u, v = sp.symbols("u v", nonnegative=True)
diff = sp.simplify((u + v) ** 2 - (u**2 + v**2))
c.check("symbolic_cross_term", bool(diff == 2 * u * v), "(u+v)^2 - (u^2 + v^2) = 2*u*v")

# Since u >= 0 and v >= 0, 2*u*v >= 0, so u^2 + v^2 <= (u+v)^2
c.check("symbolic_inequality_holds", bool(diff.is_nonnegative is not False), "2*u*v >= 0 for all u, v >= 0")

# 2. Strict inequality when M < 1
# Let M = sup(u + v) < 1. Since u, v >= 0, u^2 + v^2 <= (u+v)^2 <= M^2 < 1.
M_test = 0.8
c.check("M_squared_less_than_one", bool(M_test**2 < 1.0 and M_test**2 <= M_test), f"M = {M_test} => M^2 = {M_test**2} < 1")

# 3. Concrete Physical Feedback Example
# P(s) = 1 / (s + 1), C(s) = 2.0
# S(s) = (s + 1) / (s + 3), T(s) = 2 / (s + 3)
# Weights: W1(s) = 0.4, W2(s) = 0.4
w_grid = np.logspace(-3, 3, 10000)

S_num = [1.0, 1.0]
S_den = [1.0, 3.0]
_, h_S = sig.freqs(S_num, S_den, worN=w_grid)

T_num = [2.0]
T_den = [1.0, 3.0]
_, h_T = sig.freqs(T_num, T_den, worN=w_grid)

W1 = 0.4
W2 = 0.4

u_vals = W1 * np.abs(h_S)
v_vals = W2 * np.abs(h_T)

sum_vals = u_vals + v_vals
sum_sq_vals = u_vals**2 + v_vals**2

norm_sum = float(np.max(sum_vals))
norm_sum_sq = float(np.max(sum_sq_vals))

c.check("concrete_norm_sum_lt_one", bool(norm_sum < 1.0), f"|| |W1 S| + |W2 T| ||_inf = {norm_sum:.4f} < 1.0")
c.check("concrete_norm_sum_sq_lt_one", bool(norm_sum_sq < 1.0), f"|| |W1 S|^2 + |W2 T|^2 ||_inf = {norm_sum_sq:.4f} < 1.0")
c.check("concrete_bound_holds", bool(norm_sum_sq <= norm_sum**2 + 1e-12), f"{norm_sum_sq:.4f} <= {norm_sum**2:.4f}")

# 4. Randomized Verification Across Random Weights & Plant Gains
rng = np.random.default_rng(42)
all_random_passed = True
for _ in range(50):
    k_gain = rng.uniform(0.5, 5.0)
    w1_rand = rng.uniform(0.1, 0.45)
    w2_rand = rng.uniform(0.1, 0.45)

    S_den_rand = [1.0, 1.0 + k_gain]
    T_num_rand = [k_gain]

    _, h_S_r = sig.freqs(S_num, S_den_rand, worN=w_grid)
    _, h_T_r = sig.freqs(T_num_rand, S_den_rand, worN=w_grid)

    u_r = w1_rand * np.abs(h_S_r)
    v_r = w2_rand * np.abs(h_T_r)

    M_r = np.max(u_r + v_r)
    M_sq_r = np.max(u_r**2 + v_r**2)

    if M_r < 1.0:
        if not (M_sq_r <= M_r**2 + 1e-12 and M_sq_r < 1.0):
            all_random_passed = False
            break

c.check("randomized_verification_all_passed", bool(all_random_passed), "Passed all 50 randomized parameter sets")

# 5. Dual ODE Simulation of Step Response for the Concrete System
sys_cl = sig.tf2ss(T_num, T_den)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_cl


def ode_cl(t, x):
    u_in = 1.0
    return A_cl @ x + B_cl.flatten() * u_in


t_span = (0.0, 5.0)
t_eval = np.linspace(0.0, 5.0, 501)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_theory = 2.0 / 3.0  # T(0) = 2/3
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_theory:.4f}")

# 6. Negative Controls
# Negative control 1: Sign matters: if u, v could be negative (not magnitudes), inequality fails
u_neg, v_neg = 1.0, -1.0
c.check("negative_control_sign_essential", bool(u_neg**2 + v_neg**2 > (u_neg + v_neg) ** 2), "For signed numbers, u^2+v^2 can exceed (u+v)^2")

# Negative control 2: The converse is false: u^2 + v^2 < 1 does NOT imply u + v < 1
u_conv, v_conv = 0.6, 0.6
c.check("negative_control_converse_false", bool(u_conv**2 + v_conv**2 < 1.0 and (u_conv + v_conv) > 1.0), "Converse is false: 0.6^2 + 0.6^2 = 0.72 < 1 but 0.6 + 0.6 = 1.2 > 1")

c.finish()
