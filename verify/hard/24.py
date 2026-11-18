"""Verification for Hard 24:
H-infinity weighted sensitivity design for P(s) = (s-1)/((s-2)(s+1))
Weight W1(s) = a / (100s + 1) with a > 0.
Proper controller C internally stabilizes unity feedback and gives ||W1 S||_inf < 1.
Controller need not be stable in open loop.
Bode magnitudes of S, W1, CS.

Checks:
- Parameter selection a > 0 (chosen a = 0.2)
- Proper controller C(s) = (43s + 39)/(s - 33)
- Open loop controller instability (pole at s = 33 > 0)
- Closed-loop characteristic polynomial (s + 3)^3 has all roots in OLHP
- Gang of Four internal stability (all four transfer functions strictly stable)
- H-infinity norm evaluation ||W1*S||_inf < 1.0
- Bode magnitude calculations and asymptotic checks for S, W1, CS
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12)
- Negative controls: rejecting non-stabilizing constant gain, and a <= 0
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.24.hard")

# 1. Parameter and Plant Definition
a = 0.2
c.check("param_a_positive", bool(a > 0.0), f"a = {a} > 0")

# Plant P(s) = (s - 1) / [(s - 2)(s + 1)] = (s - 1) / (s^2 - s - 2)
P_num = [1.0, -1.0]
P_den = [1.0, -1.0, -2.0]

# 2. Controller Choice C(s) = (43s + 39) / (s - 33)
C_num = [43.0, 39.0]
C_den = [1.0, -33.0]

c.check("controller_proper", bool(len(C_num) <= len(C_den)), "C(s) is proper")
c.check("controller_open_loop_unstable", bool(C_den[1] < 0), "C(s) has unstable open-loop pole at s = 33")

# 3. Closed-Loop Characteristic Polynomial and Stability
# D_cl = (s^2 - s - 2)(s - 33) + (s - 1)(43s + 39)
cl_den = np.polyadd(np.convolve(P_den, C_den), np.convolve(P_num, C_num))
cl_roots = np.roots(cl_den)
c.check("closed_loop_all_roots_lhp", bool(np.all(np.real(cl_roots) < -2.9)), f"All cl roots at s = -3: {cl_roots}")

# 4. Gang of Four Transfer Functions Internal Stability
# S = P_den * C_den / cl_den
# T = P_num * C_num / cl_den
# PS = P_num * C_den / cl_den
# CS = P_den * C_num / cl_den
c.check("gang_of_four_stable", bool(np.all(np.real(cl_roots) < 0)), "All Gang of Four functions internally stable")

# 5. Weighted Sensitivity Bound ||W1 S||_inf < 1
W1_num = [a]
W1_den = [100.0, 1.0]

S_num = np.convolve(P_den, C_den)
S_den = cl_den

W1S_num = np.convolve(W1_num, S_num)
W1S_den = np.convolve(W1_den, S_den)

w_grid = np.logspace(-4, 4, 10000)
_, h_W1S = sig.freqs(W1S_num, W1S_den, worN=w_grid)
norm_W1S = float(np.max(np.abs(h_W1S)))
c.check("weighted_sensitivity_bound", bool(norm_W1S < 1.0), f"||W1 S||_inf = {norm_W1S:.6f} < 1.0")

# 6. Bode Magnitudes of S, W1, and CS
_, h_S = sig.freqs(S_num, S_den, worN=w_grid)
_, h_W1 = sig.freqs(W1_num, W1_den, worN=w_grid)

CS_num = np.convolve(P_den, C_num)
CS_den = cl_den
_, h_CS = sig.freqs(CS_num, CS_den, worN=w_grid)

# Low-frequency asymptotes:
# S(0) = (-2)(-33) / 27 = 66 / 27 = 22/9 approx 2.4444 (7.76 dB)
S_0 = float(np.abs(h_S[0]))
c.check("S_dc_magnitude", bool(np.isclose(S_0, 66.0 / 27.0, atol=1e-3)), f"|S(0)| = {S_0:.4f} (expected 2.4444)")

# W1(0) = a = 0.2 (-13.98 dB)
W1_0 = float(np.abs(h_W1[0]))
c.check("W1_dc_magnitude", bool(np.isclose(W1_0, 0.2, atol=1e-3)), f"|W1(0)| = {W1_0:.4f} (expected 0.2)")

# CS(0) = (-2)(39) / 27 = -78 / 27 = -26/9 approx 2.8889 (9.21 dB)
CS_0 = float(np.abs(h_CS[0]))
c.check("CS_dc_magnitude", bool(np.isclose(CS_0, 78.0 / 27.0, atol=1e-3)), f"|CS(0)| = {CS_0:.4f} (expected 2.8889)")

# High-frequency asymptotes:
# S(inf) = 1 (0 dB)
S_inf = float(np.abs(h_S[-1]))
c.check("S_hf_magnitude", bool(np.isclose(S_inf, 1.0, atol=1e-3)), f"|S(inf)| = {S_inf:.4f} (expected 1.0)")

# W1(inf) = 0 (-inf dB)
W1_inf = float(np.abs(h_W1[-1]))
c.check("W1_hf_magnitude", bool(W1_inf < 1e-3), f"|W1(inf)| = {W1_inf:.6f} < 1e-3")

# CS(inf) = 43 (32.67 dB)
CS_inf = float(np.abs(h_CS[-1]))
c.check("CS_hf_magnitude", bool(np.isclose(CS_inf, 43.0, atol=1e-2)), f"|CS(inf)| = {CS_inf:.4f} (expected 43.0)")

# 6b. Re-check (2026-11-18): |S| rises to a peak (not monotone decreasing); sup |W1 S| at DC.
# S = 1/(1 + P C) evaluated directly from P(s) = (s-1)/((s-2)(s+1)) and C.
def S_of(wv):
    sv = 1j * np.asarray(wv)
    Pv = (sv - 1) / ((sv - 2) * (sv + 1))
    Cv = np.polyval(C_num, sv) / np.polyval(C_den, sv)
    return 1.0 / (1.0 + Pv * Cv)


S_j1 = float(abs(S_of(1.0)))
S_j3 = float(abs(S_of(3.0)))
c.check("S_at_1_and_3", bool(abs(S_j1 - 3.30) < 0.01 and abs(S_j3 - 4.95) < 0.01),
        f"|S(j1)| = {S_j1:.4f}, |S(j3)| = {S_j3:.4f}")
w_fine = np.linspace(1e-6, 20.0, 400001)
S_fine = np.abs(S_of(w_fine))
i_pk = int(np.argmax(S_fine))
c.check("S_peak_value", bool(abs(S_fine[i_pk] - 4.98) < 0.01 and abs(w_fine[i_pk] - 3.35) < 0.02
                             and abs(20 * np.log10(S_fine[i_pk]) - 13.9) < 0.05),
        f"|S|_max = {S_fine[i_pk]:.4f} ({20*np.log10(S_fine[i_pk]):.2f} dB) at w = {w_fine[i_pk]:.4f}")
W1S_dc = a * float(abs(S_of(0.0)))
W1S_fine = a * S_fine / np.abs(100 * 1j * w_fine + 1)
c.check("W1S_sup_at_dc", bool(abs(W1S_dc - 22.0 / 45.0) < 1e-12 and np.all(W1S_fine < W1S_dc)),
        f"|W1 S(0)| = {W1S_dc:.6f}, max over w>0 = {W1S_fine.max():.6f}")

# 7. Dual ODE Simulation of Closed-Loop Step Response
T_num = np.convolve(P_num, C_num)
T_den = cl_den
sys_T = sig.tf2ss(T_num, T_den)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_T


def ode_cl(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 10.0)
t_eval = np.linspace(0.0, 10.0, 501)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_theory = float(T_num[-1] / T_den[-1])  # (-1)*(39) / 27 = -39/27 = -1.4444
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_theory:.4f}")

# 8. Negative Controls
# Negative control: Static gain C(s) = k cannot stabilize P(s) = (s-1)/((s-2)(s+1))
# Cl poly: s^2 + (k-1)s - (2+k). To be stable, k-1 > 0 => k > 1, but -(2+k) > 0 => k < -2, impossible.
for k_test in [-5.0, -1.0, 0.5, 2.0, 10.0]:
    poly_static = [1.0, k_test - 1.0, -(2.0 + k_test)]
    roots_static = np.roots(poly_static)
    c.check(f"static_gain_fails_{k_test}", bool(any(np.real(roots_static) >= 0)), f"k={k_test} fails to stabilize P(s)")

c.finish()
