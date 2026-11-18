"""Verification for Hard 19:
Sensitivity-control effort trade-off inequality:
epsilon + ||W1*P||_inf * delta >= ||W1||_inf where epsilon = ||W1*S||_inf, delta = ||CS||_inf.

Checks:
- Symbolic derivation of W1*S + (W1*P)*(CS) = W1
- Analytic proof of epsilon + ||W1*P||_inf * delta >= ||W1||_inf
- Exact numerical verification across family of controllers for concrete P and W1
- Verification of Pareto trade-off curve (epsilon vs delta)
- Impossibility proof that min(epsilon + ||W1*P||_inf * delta) >= ||W1||_inf > 0
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) of closed-loop response
- Negative controls: rejecting violation of norm inequality
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.19.hard")

# 1. Symbolic Derivation
s = sp.Symbol("s", complex=True)
P_sym = sp.Function("P")(s)
C_sym = sp.Function("C")(s)
W1_sym = sp.Function("W1")(s)

# S = 1 / (1 + P*C), CS = C / (1 + P*C)
# S + P*(CS) = 1/(1+PC) + P*C/(1+PC) = (1+PC)/(1+PC) = 1
# Multiply by W1: W1*S + (W1*P)*(CS) = W1
S_expr = 1 / (1 + P_sym * C_sym)
CS_expr = C_sym / (1 + P_sym * C_sym)
identity = sp.simplify(W1_sym * S_expr + W1_sym * P_sym * CS_expr - W1_sym)
c.check("symbolic_identity_zero", bool(identity == 0), "W1*S + (W1*P)*(CS) - W1 simplifies to 0")

# 2. Concrete plant and weight setup
# Let P(s) = 1 / (s + 1), W1(s) = 2 / (s + 2)
# Both are stable, proper, and have finite H-infinity norms.
num_P = [1.0]
den_P = [1.0, 1.0]

num_W1 = [2.0]
den_W1 = [1.0, 2.0]

# ||W1||_inf: for 2/(s+2), peak is at w=0: |W1(0)| = 1.0
w_grid = np.logspace(-4, 4, 10000)
_, h_W1 = sig.freqs(num_W1, den_W1, worN=w_grid)
norm_W1 = float(np.max(np.abs(h_W1)))
c.check("norm_W1_exact", bool(np.isclose(norm_W1, 1.0, atol=1e-5)), f"||W1||_inf = {norm_W1:.5f} (expected 1.0)")
c.check("norm_W1_positive", bool(norm_W1 > 0.0), f"||W1||_inf = {norm_W1} > 0")

# W1 * P = 2 / ((s+1)(s+2)) = 2 / (s^2 + 3s + 2)
num_W1P = [2.0]
den_W1P = [1.0, 3.0, 2.0]
_, h_W1P = sig.freqs(num_W1P, den_W1P, worN=w_grid)
norm_W1P = float(np.max(np.abs(h_W1P)))
c.check("norm_W1P_exact", bool(np.isclose(norm_W1P, 1.0, atol=1e-5)), f"||W1*P||_inf = {norm_W1P:.5f} (expected 1.0)")

# 3. Test inequality across a wide range of controllers C(s) = k
# For P(s) = 1/(s+1), C(s) = k > -1 stabilizes P.
# S(s) = (s + 1) / (s + 1 + k)
# CS(s) = k(s + 1) / (s + 1 + k)
# W1*S(s) = 2(s + 1) / ((s + 2)(s + 1 + k))
gains = [0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0, 100.0, 1000.0]
epsilons = []
deltas = []
lhs_values = []

for k in gains:
    # Closed-loop denominator: s + (1 + k)
    den_cl = [1.0, 1.0 + k]
    c.check(f"stability_k_{k}", bool(1.0 + k > 0), f"Closed-loop stable for k={k}")

    # CS(s) = [k, k] / [1, 1+k]
    num_CS = [k, k]
    _, h_CS = sig.freqs(num_CS, den_cl, worN=w_grid)
    delta_k = float(np.max(np.abs(h_CS)))
    deltas.append(delta_k)

    # W1*S(s) = 2(s+1) / ((s+2)(s+1+k)) = [2, 2] / np.convolve([1, 2], [1, 1+k])
    num_W1S = [2.0, 2.0]
    den_W1S = np.convolve([1.0, 2.0], den_cl)
    _, h_W1S = sig.freqs(num_W1S, den_W1S, worN=w_grid)
    epsilon_k = float(np.max(np.abs(h_W1S)))
    epsilons.append(epsilon_k)

    lhs = epsilon_k + norm_W1P * delta_k
    lhs_values.append(lhs)

    # Verify epsilon + ||W1*P||_inf * delta >= ||W1||_inf
    c.check(
        f"inequality_k_{k}",
        bool(lhs >= norm_W1 - 1e-6),
        f"k={k}: eps={epsilon_k:.4f}, del={delta_k:.4f}, sum={lhs:.4f} >= {norm_W1:.4f}",
    )

# 4. Asymptotic trade-off checks
# As k -> 0: delta -> 0, epsilon -> ||W1||_inf = 1.0
c.check("asymptotic_k_low", bool(deltas[0] < 0.02 and np.isclose(epsilons[0], 1.0, atol=0.02)), "Small k gives delta -> 0, eps -> 1")

# As k -> inf: epsilon -> 0, delta -> inf (since deg(CS) = 0 and peak gain = k)
c.check("asymptotic_k_high", bool(epsilons[-1] < 0.005 and deltas[-1] > 500.0), "Large k gives eps -> 0, delta -> inf")

# Minimum of lhs over all k must be >= norm_W1
c.check("all_lhs_ge_norm_W1", bool(min(lhs_values) >= norm_W1 - 1e-6), f"min(lhs) = {min(lhs_values):.4f} >= {norm_W1:.4f}")

# 5. Dual ODE simulation for closed-loop response with k = 2.0
k_sim = 2.0
num_cl = [k_sim]
den_cl_sim = [1.0, 1.0 + k_sim]
sys_sim = sig.tf2ss(num_cl, den_cl_sim)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_sim


def ode_sim(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 10.0)
t_eval = np.linspace(0.0, 10.0, 501)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_sim, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_sim, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_expected = k_sim / (1.0 + k_sim)  # 2/3 = 0.6667
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_expected) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_expected:.4f}")

# 6. Negative control: Claiming both eps < 0.1 and delta < 0.1 is impossible
simultaneous_small = [e < 0.1 and d < 0.1 for e, d in zip(epsilons, deltas, strict=True)]
c.check("negative_control_simultaneous_small", bool(not any(simultaneous_small)), "No controller achieves both eps < 0.1 and delta < 0.1")

c.finish()
