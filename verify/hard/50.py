"""Verification for Hard 50:
Op-amp PI controller transfer function, amplifier dynamics, poles/zeros, and Bode analysis.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.50.hard")

# 1. Part (a): Ideal Op-Amp PI Transfer Function Simplification
s, k, R1, R2, C_val = sp.symbols("s k R1 R2 C", positive=True)

G_a_raw = -(R2 + 1 / (C_val * s)) * (k * C_val * s) / ((k * R1 * C_val + R2 * C_val) * s + 1)
G_a_simp = sp.simplify(G_a_raw)
expected_G_a = -k * (R2 * C_val * s + 1) / ((k * R1 * C_val + R2 * C_val) * s + 1)
c.check("part_a_transfer_function_simplification", bool(sp.simplify(G_a_simp - expected_G_a) == 0), f"G_a = {G_a_simp}")

# DC gain and HF gain
dc_gain_a = sp.limit(sp.Abs(G_a_simp), s, 0)
c.check("part_a_dc_gain_is_k", bool(dc_gain_a == k), f"|G(0)| = {dc_gain_a}")

hf_gain_a = sp.limit(sp.Abs(G_a_simp), s, sp.oo)
expected_hf = k * R2 / (k * R1 + R2)
c.check("part_a_hf_gain_formula", bool(sp.simplify(hf_gain_a - expected_hf) == 0), f"|G(oo)| = {hf_gain_a}")

# 2. Part (b): Amplifier Dynamics H(s) = k / (1 + sT)
T_sym = sp.symbols("T", positive=True)
H_sym = k / (1 + s * T_sym)

G_b_raw = -(R2 + 1 / (C_val * s)) * (H_sym * C_val * s) / ((H_sym * R1 * C_val + R2 * C_val) * s + 1)
G_b_simp = sp.simplify(G_b_raw)
expected_G_b = -k * (R2 * C_val * s + 1) / (
    R2 * C_val * T_sym * s**2 + (k * R1 * C_val + R2 * C_val + T_sym) * s + 1
)
c.check("part_b_transfer_function_with_dynamics", bool(sp.simplify(G_b_simp - expected_G_b) == 0), f"G_b = {G_b_simp}")

# Numerical evaluation with:
# R2/R1 = 100, k = 1e6, R2*C = 1, T = 0.01 => R1*C = 0.01
num_vals = {
    R2 * C_val: sp.Rational(1, 1),
    R1 * C_val: sp.Rational(1, 100),
    k: sp.Integer(1000000),
    T_sym: sp.Rational(1, 100),
}
# Denominator: 0.01 s^2 + (10000 + 1 + 0.01) s + 1 = 0.01 s^2 + 10001.01 s + 1
den_poly_b = sp.Poly(sp.denom(expected_G_b.subs(num_vals)), s)
den_coeffs = [float(cf) for cf in den_poly_b.all_coeffs()]
poles_b = np.roots(den_coeffs)
poles_b_sorted = np.sort(poles_b)

p1_num = float(poles_b_sorted[1])  # slower pole ~ -1e-4
p2_num = float(poles_b_sorted[0])  # faster pole ~ -1e6
c.check("part_b_slow_pole_value", bool(np.isclose(p1_num, -9.99899e-5, rtol=1e-4)), f"p1 = {p1_num:.6e}")
c.check("part_b_fast_pole_value", bool(np.isclose(p2_num, -1.000101e6, rtol=1e-4)), f"p2 = {p2_num:.6e}")

# Zero of G_b(s)
zero_b = -1.0 / float(num_vals[R2 * C_val])
c.check("part_b_zero_value", bool(np.isclose(zero_b, -1.0, atol=1e-12)), f"z = {zero_b}")

# 3. Part (c): Bode Plot Asymptotes vs Exact Response
w_low = 1e-6
w_mid = 10.0
w_high = 1e8

# At w = 1e-6 (<< p1): gain ~ 120 dB (k = 1e6)
num_np = np.array([-1e6 * 1.0, -1e6])
den_np = np.array([0.01, 10001.01, 1.0])
w_grid, mag_grid, _ = signal.bode((num_np, den_np), w=[w_low, 1e-2, w_mid, 1e4, w_high])

c.check("part_c_dc_bode_magnitude_120dB", bool(np.isclose(mag_grid[0], 120.0, atol=0.1)), f"mag(1e-6) = {mag_grid[0]:.2f} dB")
c.check("part_c_midband_bode_magnitude_40dB", bool(np.isclose(mag_grid[2], 40.0, atol=0.1)), f"mag(10) = {mag_grid[2]:.2f} dB")
c.check("part_c_high_freq_rolloff", bool(mag_grid[4] < 0.0), f"mag(1e8) = {mag_grid[4]:.2f} dB")

# 4. Dual ODE Simulation
# Scaled state-space realization of G_b(s) to verify time response
# State-space realization of G_b(s) = num_np / den_np
sys_ss = signal.tf2ss(num_np, den_np)
A_ss, B_ss, C_ss, D_ss = sys_ss

def f_opamp(t_val, x_val):
    u_val = 1.0
    return A_ss @ x_val + B_ss.flatten() * u_val

x0 = np.zeros(2)
t_eval = np.linspace(0.0, 1e-3, 100)

sol_rk = integrate.solve_ivp(f_opamp, (0, 1e-3), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_opamp, (0, 1e-3), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# 5. Negative Control: Ideal Model Neglects High-Frequency Rolloff
# In the ideal model without amplifier pole T, high-frequency gain stays flat at R2/R1 = 100 (40 dB)
G_ideal_hf = float(sp.simplify(expected_hf.subs({R2: 100 * R1, k: 1000000})))
c.check("negative_control_ideal_model_infinite_bandwidth", bool(G_ideal_hf > 90.0), f"ideal HF gain = {G_ideal_hf:.2f} (flat forever)")

# 6. Re-check (2026-11-18): exact-vs-asymptote deviations and midband phase.
# Exact G is evaluated straight from the problem formula with k -> k/(1+sT), using
# C = 1, R2 = 1 (R2 C = 1), R1 = R2/100, k = 1e6, T = 0.01.
def G_exact(w):
    s_c = 1j * np.asarray(w, dtype=float)
    k_v, T_v, R1_v, R2_v, C_v = 1e6, 0.01, 0.01, 1.0, 1.0
    H_v = k_v / (1 + s_c * T_v)
    return -(R2_v + 1 / (C_v * s_c)) * H_v * C_v * s_c / ((H_v * R1_v * C_v + R2_v * C_v) * s_c + 1)


def asym_db(w):
    # straight-line gain: 120 dB, -20 dB/dec from 1e-4 to 1, flat at 40 dB to 1e6, then -20 dB/dec
    lw = np.log10(w)
    return 120.0 - 20.0 * np.clip(lw + 4.0, 0.0, 4.0) - 20.0 * np.clip(lw - 6.0, 0.0, None)


dev = {w: 20 * np.log10(abs(G_exact(w))) - asym_db(w) for w in (1e-4, 1.0, 1e6)}
c.check("recheck_below_asymptote_at_poles", bool(abs(dev[1e-4] + 3.01) < 0.02 and abs(dev[1e6] + 3.01) < 0.02),
        f"exact - asymptote at 1e-4: {dev[1e-4]:.3f} dB, at 1e6: {dev[1e6]:.3f} dB")
c.check("recheck_above_asymptote_at_zero", bool(abs(dev[1.0] - 3.01) < 0.02),
        f"exact - asymptote at 1 rad/s: {dev[1.0]:+.3f} dB (|G| = {20 * np.log10(abs(G_exact(1.0))):.2f} dB)")
ph_break = [np.degrees(np.angle(G_exact(w))) for w in (1e-4, 1.0, 1e6)]  # in (-180, 180]
c.check("recheck_phase_minus225_at_breaks", bool(all(abs(p - 135.0) < 0.05 for p in ph_break)),
        f"principal phases {ph_break} (135 deg == -225 deg)")
w_mid_grid = np.logspace(2, 4, 2001)
ph_mid = np.degrees(np.mod(np.angle(G_exact(w_mid_grid)), 2 * np.pi)) - 360.0
c.check("recheck_phase_within_0p6_on_1e2_1e4", bool(np.max(np.abs(ph_mid + 180.0)) < 0.6),
        f"max |phase + 180| on [1e2, 1e4] = {np.max(np.abs(ph_mid + 180.0)):.3f} deg")
ph10 = float(np.degrees(np.mod(np.angle(G_exact(10.0)), 2 * np.pi)) - 360.0)
c.check("recheck_phase_at_10", bool(abs(ph10 + 185.7) < 0.05), f"phase(10) = {ph10:.3f} deg")
mag_mid = 20 * np.log10(np.abs(G_exact(np.logspace(1, 4, 3001))))
c.check("recheck_midband_mag_within_0p05dB", bool(np.max(np.abs(mag_mid - 40.0)) < 0.05),
        f"midband magnitude range [{mag_mid.min():.3f}, {mag_mid.max():.3f}] dB")

c.finish()
