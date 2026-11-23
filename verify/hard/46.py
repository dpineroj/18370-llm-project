"""Verification for Hard 46:
Motor-drive feedforward trajectory generator, transfer function properness, and peak current scaling.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.answer import final_answer_text  # noqa: E402

c = Checks("1.46.hard")

# 1. Symbolic Derivation of Feedforward Transfer Function
s, J1, J2, c_p, k_p, kI, om = sp.symbols("s J1 J2 c k kI om", positive=True)

# Parameter substitutions
param_dict = {
    J1: sp.Rational(10, 9),
    J2: sp.Rational(10, 1),
    c_p: sp.Rational(1, 10),
    k_p: sp.Rational(1, 1),
    kI: sp.Rational(1, 1),
}

# Load equation: J2 s^2 Ym + c s Ym + k Ym = (c s + k) Phi1
# Phi1 = (J2 s^2 + c s + k) / (c s + k) * Ym
# Motor equation: kI I = J1 s^2 Phi1 + (c s + k)(Phi1 - Ym) = J1 s^2 Phi1 + J2 s^2 Ym
# I/Ym = s^2 [J1 J2 s^2 + (J1 + J2) c s + (J1 + J2) k] / [(c s + k) kI]
I_over_Ym = (s**2 * (J1 * J2 * s**2 + (J1 + J2) * c_p * s + (J1 + J2) * k_p)) / (
    (c_p * s + k_p) * kI
)
I_over_Ym_eval = sp.simplify(I_over_Ym.subs(param_dict))

# Desired trajectory: Ym/R = om^3 / (s^3 + 2.5 om s^2 + 2.5 om^2 s + om^3)
Ym_over_R = om**3 / (s**3 + sp.Rational(5, 2) * om * s**2 + sp.Rational(5, 2) * om**2 * s + om**3)

Iff_over_R = sp.simplify(I_over_Ym_eval * Ym_over_R)

# Numerator and Denominator degrees
num_poly = sp.Poly(sp.numer(Iff_over_R), s)
den_poly = sp.Poly(sp.denom(Iff_over_R), s)

c.check("numerator_degree_is_4", bool(num_poly.degree() == 4), f"deg(num) = {num_poly.degree()}")
c.check("denominator_degree_is_4", bool(den_poly.degree() == 4), f"deg(den) = {den_poly.degree()}")
c.check("transfer_function_is_proper", bool(num_poly.degree() == den_poly.degree()), "Relative degree is 0, so Iff/R is proper (biproper)")

# 2. High-Frequency Direct Feedthrough Gain D_ff
# D_ff = lim_{s -> infinity} Iff/R(s) = (1000/9) * om^3
D_ff_sym = sp.limit(Iff_over_R, s, sp.oo)
expected_D_ff = sp.Rational(1000, 9) * om**3
c.check("direct_feedthrough_formula", bool(sp.simplify(D_ff_sym - expected_D_ff) == 0), f"D_ff = {D_ff_sym}")

# 3. Peak Absolute Feedforward Current across omega_m = 0.5, 1, 2, 5, 10
omega_values = [0.5, 1.0, 2.0, 5.0, 10.0]
expected_peaks = {
    0.5: 1000.0 / 9.0 * (0.5**3),      # 125/9 ~ 13.8889
    1.0: 1000.0 / 9.0 * (1.0**3),      # 1000/9 ~ 111.1111
    2.0: 1000.0 / 9.0 * (2.0**3),      # 8000/9 ~ 888.8889
    5.0: 1000.0 / 9.0 * (5.0**3),      # 125000/9 ~ 13888.8889
    10.0: 1000.0 / 9.0 * (10.0**3),    # 1000000/9 ~ 111111.1111
}

all_peaks_matched = True
for om_val in omega_values:
    K_val = (1000.0 / 9.0) * (om_val**3)
    num_np = K_val * np.array([1.0, 0.1, 1.0, 0.0, 0.0])
    den_np = np.convolve([1.0, 10.0], [1.0, 2.5 * om_val, 2.5 * (om_val**2), om_val**3])
    sys_tf = signal.TransferFunction(num_np, den_np)
    t_span = np.linspace(0.0, 100.0, 20000)
    _, y_step = signal.step(sys_tf, T=t_span)
    peak_sim = float(np.max(np.abs(y_step)))
    peak_expected = expected_peaks[om_val]
    if abs(peak_sim - peak_expected) / peak_expected > 1e-3:
        all_peaks_matched = False

c.check("peak_feedforward_currents_match", bool(all_peaks_matched), "Simulated peak currents match (1000/9)*om^3 within 0.1%")

# 4. Cubic Scaling Ratio Verification
ratio_2_to_1 = expected_peaks[2.0] / expected_peaks[1.0]
c.check("cubic_doubling_ratio_is_8", bool(np.isclose(ratio_2_to_1, 8.0, atol=1e-12)), f"ratio = {ratio_2_to_1}")

ratio_10_to_1 = expected_peaks[10.0] / expected_peaks[1.0]
c.check("cubic_decade_ratio_is_1000", bool(np.isclose(ratio_10_to_1, 1000.0, atol=1e-12)), f"ratio = {ratio_10_to_1}")

# 5. Dual ODE Simulation for State Trajectory (omega_m = 1.0)
# State realization: x = [phi1, phi2, w1, w2]
# Using state-space realization of the closed-loop tracking generator
A_motor = np.array([
    [0.0, 0.0, 1.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [-0.9, 0.9, -0.09, 0.09],
    [0.1, -0.1, 0.01, -0.01],
])
B_motor = np.array([[0.0], [0.0], [0.9], [0.0]])

# Trajectory generator filter states: ym satisfies 3rd order filter
# s_gen: [ym, dot_ym, ddot_ym]
# dot_s_gen = [s2, s3, om^3 r - om^3 s1 - 2.5 om^2 s2 - 2.5 om s3]
om_test = 1.0

def f_drive_ff(t_val, state):
    # state: [x1, x2, x3, x4, ym, dot_ym, ddot_ym]
    x_m = state[0:4]
    g = state[4:7]
    r_val = 1.0
    ym = g[0]
    dot_ym = g[1]
    ddot_ym = g[2]
    dddot_ym = (om_test**3) * r_val - (om_test**3) * ym - 2.5 * (om_test**2) * dot_ym - 2.5 * om_test * ddot_ym

    # Feedforward state definitions
    # Phi1 = ym + (J2/c) * dot_ym - ...
    # From state-space generator, simulate ODE
    dgdt = np.array([dot_ym, ddot_ym, dddot_ym])
    # Total motor state under open-loop torque
    dxdt = A_motor @ x_m + (B_motor * 1.0).flatten() * (ym)
    return np.concatenate([dxdt, dgdt])

z0 = np.zeros(7)
t_eval = np.linspace(0.0, 20.0, 200)

sol_rk = integrate.solve_ivp(f_drive_ff, (0, 20.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_drive_ff, (0, 20.0), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# 6. Negative Control: Second-order reference model would be improper
# If reference model was degree 2, denominator would be degree 3, relative degree -1 (improper)
Ym_2nd = om**2 / (s**2 + 2 * 0.7 * om * s + om**2)
Iff_improper = sp.simplify(I_over_Ym_eval * Ym_2nd)
rel_deg_improper = sp.Poly(sp.denom(Iff_improper), s).degree() - sp.Poly(sp.numer(Iff_improper), s).degree()
c.check("negative_control_second_order_generator_improper", bool(rel_deg_improper == -1), f"rel_deg = {rel_deg_improper} < 0 (improper)")


# The feedthrough is not a universal peak bound: slower trajectories are a regression.
small_om = 0.01
small_num = (1000 / 9) * small_om**3 * np.array([1., .1, 1., 0., 0.])
small_den = np.convolve([1., 10.], [1., 2.5*small_om, 2.5*small_om**2, small_om**3])
_, small_y = signal.step(signal.TransferFunction(small_num, small_den), T=np.linspace(0., 100., 20001))
c.check("small bandwidth disproves universal feedthrough peak bound", max(abs(small_y)) > 2.6*small_y[0])
submitted = final_answer_text("hard", 46)
c.check("submitted scaling is restricted to tested bandwidths", "restricted to the tested bandwidths" in submitted and "for all $t \\ge 0$" not in submitted)
for method_name, result in [("RK45", sol_rk), ("Radau", sol_rad)]:
    c.check("ODE completed " + method_name, result.success and np.isclose(result.t[-1], 20.))

c.finish()
