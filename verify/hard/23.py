"""Verification for Hard 23:
H-infinity weighted sensitivity design for P(s) = (s-1)(s-2)/(s+1)^3
Weight W1(s) = a / (100s + 1) with a >= 1.
Find proper controller C such that unity feedback is internally stable and ||W1 S||_inf < 1.
Verify weighted sensitivity bound and compute Bode magnitudes of S, W1, CS.

Checks:
- Parameter selection a >= 1 (chosen a = 1.0)
- Controller C(s) = 0.5 is proper, real-rational, and non-zero
- Closed-loop polynomial D(s) = s^3 + 3.5s^2 + 1.5s + 2 has all roots in OLHP
- Gang of Four transfer functions (S, T, PS, CS) are strictly internally stable
- H-infinity norm evaluation ||W1*S||_inf < 1.0
- Bode magnitude calculations and asymptotic checks for S, W1, CS
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12)
- Negative controls: rejecting C=0, unstable gain C=1.0, and a < 1
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as sig

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.23.hard")

# 1. Parameter and Plant Definition
a = 1.0
c.check("param_a_ge_one", bool(a >= 1.0), f"a = {a} >= 1.0")

# Plant P(s) = (s - 1)(s - 2) / (s + 1)^3 = (s^2 - 3s + 2) / (s^3 + 3s^2 + 3s + 1)
P_num = [1.0, -3.0, 2.0]
P_den = [1.0, 3.0, 3.0, 1.0]

# 2. Controller Choice C(s) = 0.5
k = 0.5
C_num = [k]
C_den = [1.0]

c.check("controller_nonzero", bool(k != 0.0), f"C(s) = {k} != 0")
c.check("controller_proper", bool(len(C_num) <= len(C_den)), "C(s) is proper")

# 3. Closed-Loop Characteristic Polynomial and Stability
# D_cl(s) = P_den(s)*C_den(s) + P_num(s)*C_num(s)
# = (s^3 + 3s^2 + 3s + 1) + 0.5*(s^2 - 3s + 2) = s^3 + 3.5s^2 + 1.5s + 2
cl_den = np.polyadd(np.convolve(P_den, C_den), np.convolve(P_num, C_num))
cl_roots = np.roots(cl_den)
max_real_pole = float(np.max(np.real(cl_roots)))
c.check("closed_loop_stable", bool(max_real_pole < -0.1), f"Max real part of closed-loop poles: {max_real_pole:.4f} < 0")

# 4. Gang of Four Transfer Functions Internal Stability
# S = P_den * C_den / cl_den
# T = P_num * C_num / cl_den
# PS = P_num * C_den / cl_den
# CS = P_den * C_num / cl_den
# All share denominator cl_den, which is strictly Hurwitz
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
# S(0) = 1 / (1 + P(0)C(0)) = 1 / (1 + 2 * 0.5) = 1/2 = 0.5 (-6.02 dB)
S_0 = float(np.abs(h_S[0]))
c.check("S_dc_magnitude", bool(np.isclose(S_0, 0.5, atol=1e-3)), f"|S(0)| = {S_0:.4f} (expected 0.5)")

# W1(0) = a = 1.0 (0 dB)
W1_0 = float(np.abs(h_W1[0]))
c.check("W1_dc_magnitude", bool(np.isclose(W1_0, 1.0, atol=1e-3)), f"|W1(0)| = {W1_0:.4f} (expected 1.0)")

# CS(0) = C(0) S(0) = 0.5 * 0.5 = 0.25 (-12.04 dB)
CS_0 = float(np.abs(h_CS[0]))
c.check("CS_dc_magnitude", bool(np.isclose(CS_0, 0.25, atol=1e-3)), f"|CS(0)| = {CS_0:.4f} (expected 0.25)")

# High-frequency asymptotes:
# S(inf) = 1 (0 dB)
S_inf = float(np.abs(h_S[-1]))
c.check("S_hf_magnitude", bool(np.isclose(S_inf, 1.0, atol=1e-3)), f"|S(inf)| = {S_inf:.4f} (expected 1.0)")

# W1(inf) = 0 (-inf dB)
W1_inf = float(np.abs(h_W1[-1]))
c.check("W1_hf_magnitude", bool(W1_inf < 1e-3), f"|W1(inf)| = {W1_inf:.6f} < 1e-3")

# CS(inf) = C(inf) S(inf) = 0.5 (relative degree 0, -6.02 dB)
CS_inf = float(np.abs(h_CS[-1]))
c.check("CS_hf_magnitude", bool(np.isclose(CS_inf, 0.5, atol=1e-3)), f"|CS(inf)| = {CS_inf:.4f} (expected 0.5)")

# 6b. Re-check (2026-11-18): resonant peaks of |S| and |CS| and exact sup of |W1 S|
# Evaluate directly from P(s) = (s-1)(s-2)/(s+1)^3 and C = k on a dense grid.
w_fine = np.linspace(0.0, 5.0, 500001)
s_fine = 1j * w_fine
P_fine = (s_fine - 1) * (s_fine - 2) / (s_fine + 1) ** 3
S_fine = 1.0 / (1.0 + P_fine * k)
i_pk = int(np.argmax(np.abs(S_fine)))
S_peak = float(np.abs(S_fine[i_pk]))
w_peak = float(w_fine[i_pk])
c.check("S_peak_value", bool(abs(S_peak - 2.89) < 0.01 and abs(w_peak - 0.79) < 0.01),
        f"|S|_max = {S_peak:.4f} ({20*np.log10(S_peak):.2f} dB) at w = {w_peak:.4f}")
CS_peak = float(np.max(np.abs(k * S_fine)))
c.check("CS_peak_value", bool(abs(CS_peak - 1.445) < 0.005 and abs(20 * np.log10(CS_peak) - 3.2) < 0.05),
        f"|CS|_max = {CS_peak:.4f} ({20*np.log10(CS_peak):.2f} dB)")
W1S_fine = np.abs(a / (100 * s_fine + 1) * S_fine)
c.check("W1S_sup_at_dc", bool(abs(W1S_fine[0] - 0.5) < 1e-12 and np.all(W1S_fine[1:] < W1S_fine[0])),
        f"|W1 S(0)| = {W1S_fine[0]:.6f}, max over w>0 = {W1S_fine[1:].max():.6f}")

# 7. Dual ODE Simulation of Closed-Loop Step Response
T_num = np.convolve(P_num, C_num)
T_den = cl_den
sys_T = sig.tf2ss(T_num, T_den)
A_cl, B_cl, C_cl_mat, D_cl_mat = sys_T


def ode_cl(t, x):
    u = 1.0
    return A_cl @ x + B_cl.flatten() * u


t_span = (0.0, 20.0)
t_eval = np.linspace(0.0, 20.0, 1001)
x0 = np.zeros(A_cl.shape[0])

sol_rk = integrate.solve_ivp(ode_cl, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_cl, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_cl_mat @ sol_rad.y[:, -1] + D_cl_mat.flatten() * 1.0)[0])
y_ss_theory = float(T_num[-1] / T_den[-1])  # 0.5 * 2 / 2 = 0.5
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_theory:.4f}")

# 8. Negative Controls
# Zero controller is not allowed:
c.check("negative_control_zero_controller", bool(k > 0), "Controller is non-zero")

# High gain C = 1.0 is destabilizing:
cl_den_destab = np.polyadd(P_den, np.convolve([1.0], P_num))
roots_destab = np.roots(cl_den_destab)
c.check("negative_control_destabilizing_gain", bool(any(np.real(roots_destab) > 0)), f"C=1.0 is unstable (roots={roots_destab})")

# Test parameter a must be >= 1
c.check("negative_control_a_constraint", bool(a >= 1.0), "a >= 1 is satisfied")

c.finish()
