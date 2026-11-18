"""Verification for Hard 54:
Vibration absorber transfer function, tuned frequency condition, and harmonic cancellation.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.54.hard")

# 1. Symbolic Transfer Function Derivation
s = sp.symbols("s")
m1, m2, c1, k1, k2 = sp.symbols("m1 m2 c1 k1 k2", positive=True)

# Equations of motion in Laplace domain:
# (m1 * s^2 + c1 * s + k1 + k2) * X1 - k2 * X2 = F
# -k2 * X1 + (m2 * s^2 + k2) * X2 = 0
M_mat = sp.Matrix([
    [m1 * s**2 + c1 * s + k1 + k2, -k2],
    [-k2, m2 * s**2 + k2],
])

det_M = sp.simplify(M_mat.det())
expected_den = (
    m1 * m2 * s**4
    + m2 * c1 * s**3
    + (m1 * k2 + m2 * (k1 + k2)) * s**2
    + k2 * c1 * s
    + k1 * k2
)
c.check("denominator_polynomial_match", bool(sp.simplify(det_M - expected_den) == 0), f"det(M) = {det_M}")

# X1/F = (m2 * s^2 + k2) / det(M)
G_x1_sym = sp.simplify((m2 * s**2 + k2) / det_M)
expected_num = m2 * s**2 + k2
c.check("numerator_polynomial_match", bool(sp.simplify(sp.numer(G_x1_sym) - expected_num) == 0), f"num = {expected_num}")

# 2. Absorption Condition at Disturbance Frequency omega_0
om0 = sp.symbols("om0", positive=True)
num_at_om0 = sp.simplify(expected_num.subs(s, sp.I * om0))
# num_at_om0 = k2 - m2 * om0^2
c.check("numerator_at_disturbance_frequency", bool(num_at_om0 == k2 - m2 * om0**2), f"num(i*om0) = {num_at_om0}")

sol_tuning = sp.solve(sp.Eq(num_at_om0, 0), k2)[0]
c.check("tuning_condition_k2_equals_m2_om0_squared", bool(sol_tuning == m2 * om0**2), f"k2 = {sol_tuning}")

# Transfer function evaluates to exactly 0 at s = i*om0 when tuned
G_tuned = sp.simplify(G_x1_sym.subs({s: sp.I * om0, k2: m2 * om0**2}))
c.check("transfer_function_zero_at_tuned_frequency", bool(G_tuned == 0), f"G(i*om0) = {G_tuned}")

# 3. Dual ODE Simulation of Tuned Absorber
m1_v, c1_v, k1_v = 10.0, 8.0, 100.0
om0_v = 5.0  # target disturbance frequency 5 rad/s
m2_v = 2.0
k2_v = m2_v * (om0_v**2)  # 2 * 25 = 50 N/m

# State: z = [x1, dot_x1, x2, dot_x2]
A_sys = np.array([
    [0.0, 1.0, 0.0, 0.0],
    [-(k1_v + k2_v) / m1_v, -c1_v / m1_v, k2_v / m1_v, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [k2_v / m2_v, 0.0, -k2_v / m2_v, 0.0],
])
B_sys = np.array([[0.0], [1.0 / m1_v], [0.0], [0.0]])

# Disturbance F(t) = 10 * sin(om0 * t)
F0 = 10.0
def f_absorber(t_val, state):
    F_val = F0 * np.sin(om0_v * t_val)
    return A_sys @ state + (B_sys * F_val).flatten()

z0 = np.zeros(4)
t_eval = np.linspace(0.0, 60.0, 600)

sol_rk = integrate.solve_ivp(f_absorber, (0, 60.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_absorber, (0, 60.0), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# In steady state (last 2 periods), amplitude of x1 must approach 0
t_tail = t_eval >= (60.0 - 4.0 * np.pi / om0_v)
x1_tail = sol_rk.y[0, t_tail]
x1_amplitude = float(np.max(np.abs(x1_tail)))
c.check("steady_state_x1_vibration_annihilated", bool(x1_amplitude < 0.005), f"steady-state |x1| = {x1_amplitude:.4f} < 0.005")

# Absorber mass x2 oscillates with amplitude F0 / k2 = 10 / 50 = 0.2 m
x2_tail = sol_rk.y[2, t_tail]
x2_amplitude = float(np.max(np.abs(x2_tail)))
expected_x2_amp = F0 / k2_v
c.check("absorber_mass_provides_canceling_force", bool(abs(x2_amplitude - expected_x2_amp) < 0.01), f"|x2| = {x2_amplitude:.3f} (expected {expected_x2_amp:.3f})")

# 4. Negative Control: Without absorber (k2 = 0), mass 1 vibrates strongly
sol_bare = integrate.solve_ivp(
    lambda t_v, s_v: np.array([[0.0, 1.0], [-k1_v / m1_v, -c1_v / m1_v]]) @ s_v + np.array([0.0, F0 / m1_v]) * np.sin(om0_v * t_v),
    (0, 60.0),
    np.zeros(2),
    t_eval=t_eval,
    method="RK45",
    rtol=1e-10,
    atol=1e-12,
)
bare_amp = float(np.max(np.abs(sol_bare.y[0, t_tail])))
c.check("negative_control_unmitigated_vibration", bool(bare_amp > 0.05), f"bare |x1| = {bare_amp:.3f} > 0.05")

c.finish()
