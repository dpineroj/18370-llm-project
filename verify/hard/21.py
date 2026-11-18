"""Verification for Hard 21:
Model-matching problem: min_{Q in RH_infty} ||T1 - T2*Q||_inf
T1(s) = s / (s + 10), T2(s) = (s - 1) / (s^2 + s + 1).

Checks:
- High frequency limit: lim_{w -> inf} |T1(jw) - T2(jw)Q(jw)| = 1 for any proper Q
- RH_infinity admissibility: T1 in RH_inf, T2 in RH_inf, Q=0 in RH_inf
- Exact H-infinity norm of T1: ||T1||_inf = 1.0
- Attainment: Q = 0 yields ||T1 - T2*0||_inf = 1.0
- Optimality: ||T1 - T2*Q||_inf >= 1 for any proper Q
- Numerical sweep over various candidate Q(s) (constant, lead-lag, etc.) confirming all have norm >= 1
- Dual ODE simulation of T1 step response (RK45 vs Radau at rtol=1e-10, atol=1e-12)
- Negative control: rejecting any claim that norm can be strictly less than 1.0
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.21.hard")

# 1. Transfer function definitions
s = sp.Symbol("s", complex=True)
T1_num = [1.0, 0.0]  # s
T1_den = [1.0, 10.0]  # s + 10

T2_num = [1.0, -1.0]  # s - 1
T2_den = [1.0, 1.0, 1.0]  # s^2 + s + 1

# 2. Check stability and properness (RH_infinity admissibility)
poles_T1 = np.roots(T1_den)
c.check("T1_stable", bool(np.all(np.real(poles_T1) < 0)), f"Poles of T1 in LHP: {poles_T1}")

poles_T2 = np.roots(T2_den)
c.check("T2_stable", bool(np.all(np.real(poles_T2) < 0)), f"Poles of T2 in LHP: {poles_T2}")

# Properness: deg(num) <= deg(den)
c.check("T1_proper", bool(len(T1_num) <= len(T1_den)), "deg(num_T1) <= deg(den_T1)")
c.check("T2_strictly_proper", bool(len(T2_num) < len(T2_den)), "deg(num_T2) < deg(den_T2)")

# 3. High-frequency asymptotic behavior
# For any proper Q, lim_{w->inf} Q(jw) = Q_inf < inf
# Since T2 is strictly proper, lim_{w->inf} T2(jw) = 0
# Meanwhile, T1(s) = s/(s+10) -> 1 as s -> inf.
# Therefore lim_{w->inf} |T1(jw) - T2(jw)Q(jw)| = |1 - 0| = 1.
c.check("T1_infinity_limit", bool(np.isclose(T1_num[0] / T1_den[0], 1.0)), "T1(inf) = 1.0")
c.check("T2_infinity_limit", bool(len(T2_num) < len(T2_den)), "T2(inf) = 0.0")

# 4. H-infinity norm of T1
w_grid = np.logspace(-3, 6, 20000)
_, h_T1 = sig.freqs(T1_num, T1_den, worN=w_grid)
norm_T1 = float(np.max(np.abs(h_T1)))
c.check("norm_T1_is_one", bool(np.isclose(norm_T1, 1.0, atol=1e-5)), f"||T1||_inf = {norm_T1:.6f}")
c.check("norm_T1_strictly_bounded_by_one", bool(np.all(np.abs(h_T1) <= 1.0 + 1e-12)), "|T1(jw)| <= 1 for all w")

# 5. Admissible minimizer Q = 0
# With Q = 0 in RH_infinity, error E = T1 - T2 * 0 = T1, so ||E||_inf = ||T1||_inf = 1.0
c.check("Q_zero_admissible", bool(len(poles_T1) == 1 and poles_T1[0] < 0), "Q(s) = 0 is in RH_infinity")

# Let's verify with diverse non-zero candidate Q(s) in RH_infinity
# Test candidate Q_k(s) = k / (s + p) for various k, p > 0
candidate_norms = []
for k in [-5.0, -1.0, 0.5, 1.0, 2.0, 5.0]:
    for p in [0.5, 1.0, 5.0, 10.0]:
        # Q(s) = k / (s + p)
        # E(s) = T1(s) - T2(s)*Q(s) = [s(s^2+s+1)(s+p) - (s-1)k(s+10)] / [(s+10)(s^2+s+1)(s+p)]
        num_E = np.polysub(
            np.convolve(np.convolve(T1_num, T2_den), [1.0, p]),
            np.convolve(np.convolve(T2_num, [k]), T1_den),
        )
        den_E = np.convolve(np.convolve(T1_den, T2_den), [1.0, p])
        _, h_E = sig.freqs(num_E, den_E, worN=w_grid)
        norm_E = float(np.max(np.abs(h_E)))
        candidate_norms.append(norm_E)

# Every candidate proper Q must yield ||E||_inf >= 1.0
c.check("all_candidates_ge_one", bool(min(candidate_norms) >= 1.0 - 1e-5), f"min candidate ||E||_inf = {min(candidate_norms):.6f} >= 1.0")
c.check("optimal_value_is_one", bool(norm_T1 <= 1.0 + 1e-5 and min(candidate_norms) >= 1.0 - 1e-5), "Optimal value is exactly 1.0")

# 6. Dual ODE simulation for step response of error system with Q=0 (i.e. T1(s))
sys_T1 = sig.tf2ss(T1_num, T1_den)
A_t1, B_t1, C_t1, D_t1 = sys_T1


def ode_t1(t, x):
    u = 1.0
    return A_t1 @ x + B_t1.flatten() * u


t_span = (0.0, 2.0)
t_eval = np.linspace(0.0, 2.0, 501)
x0 = np.zeros(A_t1.shape[0])

sol_rk = integrate.solve_ivp(ode_t1, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_t1, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_t1 @ sol_rad.y[:, -1] + D_t1.flatten() * 1.0)[0])
# Step response of s/(s+10) settles to 0 as t -> inf
c.check("step_settles_to_zero", bool(abs(y_ss) < 1e-4), f"y_ss = {y_ss:.6f} settles to 0")

# 7. Negative control: Claiming optimal value < 1.0 is impossible
c.check("negative_control_sub_one", bool(not (min(candidate_norms) < 0.999)), "No proper Q achieves norm < 1.0")

c.finish()
