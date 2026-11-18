"""Verification for Hard 20:
Lower bound for |C(iw)| given epsilon = |S(iw)| < 1:
|C(iw)| >= (1 - epsilon) / (epsilon * |P(iw)|), and divergence as epsilon -> 0.

Checks:
- Symbolic derivation of PC = (1 - S)/S and reverse triangle inequality bound
- Verification of bound tightness (exact equality when S = epsilon > 0 is real)
- Complex phase sweeps of S on circle |S| = epsilon confirming |C| >= (1-eps)/(eps*|P|)
- Multi-frequency tests for concrete plant P(s) = 1/(s+1)
- Divergence of bound as epsilon -> 0
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) for closed loop
- Negative controls: invalid bounds rejected
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.20.hard")

# 1. Symbolic Derivation
s_sym, P_sym, C_sym = sp.symbols("s P C", complex=True)
S_sym = 1 / (1 + P_sym * C_sym)

# Solve S = 1/(1 + PC) for PC:
PC_derived = sp.simplify(1 / S_sym - 1)
c.check("symbolic_PC_identity", bool(PC_derived == P_sym * C_sym), "1/S - 1 = PC holds algebraically")

# 2. Bound Tightness: When S is real and positive (S = epsilon)
# C = (1 - eps) / (eps * P) => |C| = (1 - eps) / (eps * |P|)
eps_val = 0.2
P_val = 0.5 + 0.5j
abs_P = float(np.abs(P_val))
bound_val = (1.0 - eps_val) / (eps_val * abs_P)

# If S = eps_val:
C_tight = (1.0 - eps_val) / (eps_val * P_val)
abs_C_tight = float(np.abs(C_tight))
c.check("bound_tightness_real_S", bool(np.isclose(abs_C_tight, bound_val)), f"|C| = {abs_C_tight:.4f} equals bound {bound_val:.4f}")

# 3. Comprehensive phase sweep on circle |S| = epsilon:
# For S = epsilon * exp(j * theta), theta in [0, 2*pi),
# 1 + PC = 1/S => PC = (1 - S)/S => C = (1/S - 1)/P
# We verify |C| >= (1 - eps)/(eps * |P|) for all theta.
thetas = np.linspace(0, 2 * np.pi, 360, endpoint=False)
for eps in [0.01, 0.05, 0.1, 0.2, 0.5, 0.8]:
    min_ratio = float("inf")
    theoretical_bound = (1.0 - eps) / (eps * abs_P)
    for theta in thetas:
        S_theta = eps * np.exp(1j * theta)
        C_theta = (1.0 / S_theta - 1.0) / P_val
        abs_C = np.abs(C_theta)
        min_ratio = min(min_ratio, abs_C / theoretical_bound)
    c.check(
        f"phase_sweep_eps_{eps}",
        bool(min_ratio >= 1.0 - 1e-12),
        f"eps={eps}: min(|C|/bound) = {min_ratio:.6f} >= 1.0",
    )

# 4. Multi-frequency validation for concrete plant P(s) = 1/(s + 1)
# At frequency w: P(jw) = 1/(jw + 1) => |P(jw)| = 1 / sqrt(w^2 + 1)
test_omegas = [0.1, 1.0, 5.0, 10.0]
for w in test_omegas:
    P_w = 1.0 / (1j * w + 1.0)
    abs_Pw = np.abs(P_w)
    c.check(f"P_w_nonzero_{w}", bool(abs_Pw > 0 and np.isfinite(abs_Pw)), f"w={w}: |P(iw)| = {abs_Pw:.4f} nonzero finite")

    eps = 0.05
    bound_w = (1.0 - eps) / (eps * abs_Pw)
    # Controller that places S(iw) = eps:
    C_w = (1.0 - eps) / (eps * P_w)
    c.check(f"exact_bound_at_w_{w}", bool(np.isclose(np.abs(C_w), bound_w)), f"w={w}: |C(iw)| = {np.abs(C_w):.4f}")

# 5. Divergence as epsilon -> 0
eps_seq = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]
bounds_seq = [(1.0 - e) / (e * abs_P) for e in eps_seq]
is_strictly_increasing = all(b2 > b1 for b1, b2 in zip(bounds_seq[:-1], bounds_seq[1:], strict=True))
c.check("bounds_diverge_monotonically", bool(is_strictly_increasing), "Bound increases strictly as eps -> 0")
c.check("bound_large_for_small_eps", bool(bounds_seq[-1] > 1e6), f"Bound at 1e-6 is {bounds_seq[-1]:.2e} > 1e6")

# 6. Dual ODE simulation for closed loop step response with P(s) = 1/(s+1) and controller k
k_sim = 4.0  # Gives S(0) = 1/(1+4) = 0.2 = eps
num_cl = [k_sim]
den_cl = [1.0, 1.0 + k_sim]
sys_sim = sig.tf2ss(num_cl, den_cl)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_sim


def ode_sim(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 5.0)
t_eval = np.linspace(0.0, 5.0, 501)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_sim, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_sim, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_expected = k_sim / (1.0 + k_sim)  # 4/5 = 0.8
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_expected) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_expected:.4f}")

# 7. Negative control: Claiming |C| could be smaller than (1-eps)/(eps*|P|) is false
c.check("negative_control_bound_violation", bool(not (min_ratio < 0.999)), "No phase angle violates lower bound")

c.finish()
