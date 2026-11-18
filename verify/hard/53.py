"""Verification for Hard 53:
Vehicle suspension quarter-car model, tire-hop invariant comfort limit.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.53.hard")

# 1. Symbolic Derivation with General Transfer Function C(s)
# Laplace equations:
# mb * s^2 * Xb = F
# mw * s^2 * Xw = -F + kt * (Xr - Xw)
# Sum: mb * s^2 * Xb + (mw * s^2 + kt) * Xw = kt * Xr
s, mb, mw, kt = sp.symbols("s mb mw kt", positive=True)
C_s = sp.Function("C")(s)  # arbitrary controller: F = C(s) * (Xw - Xb)

# Solve for Xb and Xw symbolically:
# mb * s^2 * Xb = C(s) * (Xw - Xb) => (mb * s^2 + C(s)) * Xb - C(s) * Xw = 0
# mw * s^2 * Xw = -C(s) * (Xw - Xb) + kt * Xr - kt * Xw => -C(s) * Xb + (mw * s^2 + kt + C(s)) * Xw = kt * Xr
# Matrix equation: [[mb*s^2 + C, -C], [-C, mw*s^2 + kt + C]] [Xb; Xw] = [0; kt * Xr]
Det_mat = (mb * s**2 + C_s) * (mw * s**2 + kt + C_s) - C_s**2
Xb_over_Xr = (C_s * kt) / Det_mat

# Body acceleration A(s) = s^2 * Xb(s)
G_axr = sp.simplify(s**2 * Xb_over_Xr)

# Evaluate at s = i * omega_t where omega_t^2 = kt / mw
# At s^2 = -kt/mw:
# mw * s^2 + kt = mw * (-kt/mw) + kt = 0 identically!
# Det_mat at s^2 = -kt/mw:
# (mb * (-kt/mw) + C_s) * (0 + C_s) - C_s^2 = - (mb*kt/mw)*C_s + C_s^2 - C_s^2 = - (mb*kt/mw)*C_s
# Numerator of G_axr at s^2 = -kt/mw:
# s^2 * C_s * kt = (-kt/mw) * C_s * kt
# Ratio: [(-kt/mw) * C_s * kt] / [- (mb*kt/mw) * C_s] = kt / mb !

# Verify symbolically by substituting s^2 -> -kt/mw:
s2 = sp.symbols("s2")
G_axr_s2 = (s2 * C_s * kt) / ((mb * s2 + C_s) * (mw * s2 + kt + C_s) - C_s**2)
G_axr_at_omegat = sp.simplify(G_axr_s2.subs(s2, -kt / mw))

expected_invariant = kt / mb
c.check("tire_hop_comfort_invariant_symbolic", bool(G_axr_at_omegat == expected_invariant), f"G_axr(i*omega_t) = {G_axr_at_omegat}")

# 2. Invariance holds for arbitrary parameter values and controllers
# Test 3 different controller structures:
# Controller 1: passive spring-damper C(s) = c*s + k
# Controller 2: skyhook active damper C(s) = c_sky
# Controller 3: high-order lead-lag C(s) = 1000*(s+1)/(s+10)
np.random.seed(42)
mb_val, mw_val, kt_val = 300.0, 40.0, 200000.0
omega_t_val = np.sqrt(kt_val / mw_val)  # rad/s ~ 70.71 rad/s
expected_gain = kt_val / mb_val        # 200000 / 300 = 666.67 (m/s^2) / m

all_controllers_pass = True
controllers = [
    lambda s_v: 1500.0 * s_v + 30000.0,
    lambda s_v: 5000.0,
    lambda s_v: 20000.0 * (s_v + 5.0) / (s_v + 50.0),
    lambda s_v: 800.0 * s_v + 15000.0 + 2000.0 / s_v,
]

for ctrl in controllers:
    s_eval = 1j * omega_t_val
    c_val = ctrl(s_eval)
    det_val = (mb_val * s_eval**2 + c_val) * (mw_val * s_eval**2 + kt_val + c_val) - c_val**2
    g_val = (s_eval**2 * c_val * kt_val) / det_val
    if not np.isclose(np.abs(g_val), expected_gain, atol=1e-10):
        all_controllers_pass = False

c.check("numerical_controller_invariance", all_controllers_pass, "G_axr(i*omega_t) = kt/mb holds across passive, skyhook, and lead-lag controllers")

# 3. Dual ODE Simulation of Harmonic Response at Tire-Hop Frequency
# Using standard passive suspension C(s) = c_s * s + k_s
c_s, k_s = 1500.0, 30000.0
# State: z = [xb, dot_xb, xw, dot_xw]
# Input: xr(t) = X0 * sin(omega_t * t)
X0 = 0.01  # 1 cm road ripple
omega_t = float(omega_t_val)

A_car = np.array([
    [0.0, 1.0, 0.0, 0.0],
    [-k_s / mb_val, -c_s / mb_val, k_s / mb_val, c_s / mb_val],
    [0.0, 0.0, 0.0, 1.0],
    [k_s / mw_val, c_s / mw_val, -(k_s + kt_val) / mw_val, -c_s / mw_val],
])
B_car = np.array([[0.0], [0.0], [0.0], [kt_val / mw_val]])

def f_suspension(t_val, state):
    xr_val = X0 * np.sin(omega_t * t_val)
    return A_car @ state + (B_car * xr_val).flatten()

z0 = np.zeros(4)
t_eval = np.linspace(0.0, 2.0, 500)

sol_rk = integrate.solve_ivp(f_suspension, (0, 2.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_suspension, (0, 2.0), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Steady-state acceleration amplitude:
# a(t) = ddot_xb(t) = -k_s/mb * xb - c_s/mb * dot_xb + k_s/mb * xw + c_s/mb * dot_xw
# In steady state, amplitude is expected_gain * X0 = 666.67 * 0.01 = 6.6667 m/s^2
a_traj = (A_car[1, :] @ sol_rk.y)
# Take peak over the last period
t_last_period = t_eval >= (2.0 - 2 * np.pi / omega_t)
a_peak_sim = float(np.max(np.abs(a_traj[t_last_period])))
c.check("steady_state_acceleration_amplitude", bool(abs(a_peak_sim - expected_gain * X0) / (expected_gain * X0) < 0.05), f"a_peak = {a_peak_sim:.2f} (expected {expected_gain*X0:.2f})")

# 4. Negative Control: Response at off-resonance frequency differs from kt/mb
omega_off = 0.5 * omega_t
s_off = 1j * omega_off
c_off = c_s * s_off + k_s
det_off = (mb_val * s_off**2 + c_off) * (mw_val * s_off**2 + kt_val + c_off) - c_off**2
g_off = (s_off**2 * c_off * kt_val) / det_off
diff_gain = abs(np.abs(g_off) - expected_gain)
c.check("negative_control_off_resonance_not_kt_over_mb", bool(diff_gain > 100.0), f"diff at 0.5*omega_t = {diff_gain:.1f} != 0")

c.finish()
