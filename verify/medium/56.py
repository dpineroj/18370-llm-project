"""Verify 1.56.medium: Ideal PID controllers (error feedback vs 2-DOF).

Checks:
- Symbolic derivation of G_yr for architecture (a) and (b)
- Equivalence to problem statement formulas
- Shared characteristic polynomial (identical poles)
- High-frequency feedthrough and initial step response values
- Numerical step response simulation with ODE integration (RK45 vs Radau)
- Comparison of peak overshoot, rise time, and initial jump
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import scipy.signal as signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.answer import final_answer_text  # noqa: E402

c = Checks("1.56.medium")

# --- 1. Symbolic Derivation ---
s, a, b, kp, ki, kd = sp.symbols("s a b kp ki kd")
r, y = sp.symbols("r y")

# Architecture (a): Error feedback
# e = r - y, u = (kp + ki/s + kd*s)*e, y = b/(s + a) * u
P = b / (s + a)
C_a = kp + ki / s + kd * s
# y = P * C_a * (r - y) => (1 + P*C_a)*y = P*C_a*r => y/r = P*C_a / (1 + P*C_a)
G_a = sp.cancel(P * C_a / (1 + P * C_a))

# Expected G_a
num_a_expected = b * kd * s**2 + b * kp * s + b * ki
den_expected = (1 + b * kd) * s**2 + (a + b * kp) * s + b * ki
G_a_expected = num_a_expected / den_expected

diff_a = sp.simplify(G_a - G_a_expected)
c.check("Symbolic derivation of G_yr^(a) matches problem statement", diff_a == 0, f"diff = {diff_a}")

# Architecture (b): Two degrees of freedom
# u = (ki/s)*(r - y) - kp*y - kd*s*y = (ki/s)*r - (kp + ki/s + kd*s)*y
# y = P * u = P * ( (ki/s)*r - C_a*y ) => (1 + P*C_a)*y = P*(ki/s)*r
G_b = sp.cancel((P * (ki / s)) / (1 + P * C_a))
G_b_expected = (b * ki) / den_expected

diff_b = sp.simplify(G_b - G_b_expected)
c.check("Symbolic derivation of G_yr^(b) matches problem statement", diff_b == 0, f"diff = {diff_b}")

# Compare characteristic polynomials
den_a = sp.denom(G_a)
den_b = sp.denom(G_b)
c.check("Both systems share identical characteristic polynomial", sp.simplify(den_a - den_b) == 0, "D_a(s) == D_b(s)")

# Static gain (s -> 0)
dc_a = sp.limit(G_a, s, 0)
dc_b = sp.limit(G_b, s, 0)
c.check("Both transfer functions have unity DC gain G(0) = 1", (dc_a == 1) and (dc_b == 1), f"dc_a={dc_a}, dc_b={dc_b}")

# High-frequency gain (s -> infinity)
hf_a = sp.limit(G_a, s, sp.oo)
hf_b = sp.limit(G_b, s, sp.oo)
c.check("High frequency limit G_a(oo) = b*kd / (1 + b*kd)", hf_a == (b * kd) / (1 + b * kd), f"hf_a={hf_a}")
c.check("High frequency limit G_b(oo) = 0 (strictly proper)", hf_b == 0, f"hf_b={hf_b}")

# Negative control: perturbed numerator in (b) fails
c.check("Negative control: modified numerator fails check", sp.simplify(G_b - (b * ki + s) / den_expected) != 0, "Correctly rejected")


# --- 2. Numerical Simulation and Comparison ---
# Choose parameters:
# Plant: a = 1.0, b = 1.0
# Controller: kp = 3.0, ki = 5.0, kd = 0.2
a_val, b_val = 1.0, 1.0
kp_val, ki_val, kd_val = 3.0, 5.0, 0.2

# Closed-loop coefficients
# Denominator: (1 + b*kd)*s^2 + (a + b*kp)*s + b*ki
d2 = 1.0 + b_val * kd_val  # 1 + 1*0.2 = 1.2
d1 = a_val + b_val * kp_val  # 1 + 1*3.0 = 4.0
d0 = b_val * ki_val  # 1*5.0 = 5.0
den_coeffs = [d2, d1, d0]

# Numerator (a): b*kd*s^2 + b*kp*s + b*ki
num_a_coeffs = [b_val * kd_val, b_val * kp_val, b_val * ki_val]  # [0.2, 3.0, 5.0]

# Numerator (b): b*ki
num_b_coeffs = [b_val * ki_val]  # [5.0]

sys_a = signal.TransferFunction(num_a_coeffs, den_coeffs)
sys_b = signal.TransferFunction(num_b_coeffs, den_coeffs)

# Step response using scipy.signal
t_grid = np.linspace(0, 10, 1001)
t_a, y_a = signal.step(sys_a, T=t_grid)
t_b, y_b = signal.step(sys_b, T=t_grid)

# Initial jump in system (a)
expected_y0_a = (b_val * kd_val) / (1.0 + b_val * kd_val)  # 0.2 / 1.2 = 1/6 ~ 0.1667
c.check("System (a) initial step value y(0+) = b*kd / (1 + b*kd)", abs(y_a[0] - expected_y0_a) < 1e-4, f"y_a(0) = {y_a[0]:.4f}")
c.check("System (b) initial step value y(0+) = 0.0", abs(y_b[0]) < 1e-6, f"y_b(0) = {y_b[0]:.6f}")

# Final values match 1.0
c.check("System (a) steady-state value reaches 1.0", abs(y_a[-1] - 1.0) < 1e-3, f"y_a(end) = {y_a[-1]:.4f}")
c.check("System (b) steady-state value reaches 1.0", abs(y_b[-1] - 1.0) < 1e-3, f"y_b(end) = {y_b[-1]:.4f}")

# Peak comparison:
peak_a = float(np.max(y_a))
peak_b = float(np.max(y_b))
c.check("System (a) has higher peak than System (b)", peak_a > peak_b, f"peak_a={peak_a:.3f}, peak_b={peak_b:.3f}")

# Re-check (2026-11-18): stated poles, zeros and peak values, derived from the numeric coefficients
_poles = np.roots(den_coeffs)
_pole_claim = np.array([-5.0 / 3.0 + 1j * 5.0 * np.sqrt(2.0) / 6.0, -5.0 / 3.0 - 1j * 5.0 * np.sqrt(2.0) / 6.0])
c.check("poles are -5/3 +- j 5 sqrt(2)/6 (~ +-1.179j)",
        bool(max(min(abs(p - _pole_claim)) for p in _poles) < 1e-12), f"poles = {_poles}")
_zeros = np.sort(np.roots(num_a_coeffs).real)
_zero_claim = np.sort(np.array([(-3.0 - np.sqrt(5.0)) / 0.4, (-3.0 + np.sqrt(5.0)) / 0.4]))
c.check("zeros of (a) are (-3 +- sqrt 5)/0.4 ~ -13.090, -1.910",
        bool(np.max(np.abs(_zeros - _zero_claim)) < 1e-12 and abs(_zeros[1] + 1.910) < 1e-3), f"zeros = {_zeros}")
_tf = np.linspace(0, 10, 200001)
_, _ya = signal.step(sys_a, T=_tf)
_, _yb = signal.step(sys_b, T=_tf)
c.check("peak of (a) is 1.052", bool(abs(_ya.max() - 1.052) < 5e-4), f"peak_a = {_ya.max():.5f}")
c.check("peak of (b) is 1.012", bool(abs(_yb.max() - 1.012) < 5e-4), f"peak_b = {_yb.max():.5f}")
c.check("System (a) has non-zero initial jump while System (b) is smooth at origin", (y_a[0] > 0.1) and (abs(y_b[0]) < 1e-5), "Confirmed")

# --- 3. ODE Integration Dual-Method Verification (RK45 vs Radau) ---
# State space for plant + controller
# Plant: dy/dt = -a*y + b*u
# For (a), instantaneous state jump at t=0+: y(0+) = b*kd/(1 + b*kd)
# For t > 0: u = [kp*r + (a*kd - kp)*y + ki*x_I] / (1 + b*kd)
def ode_sys_a(t, z):
    y_val, x_I = z[0], z[1]
    u = (kp_val * 1.0 + (a_val * kd_val - kp_val) * y_val + ki_val * x_I) / (1.0 + b_val * kd_val)
    dy = -a_val * y_val + b_val * u
    dx_I = 1.0 - y_val
    return [dy, dx_I]


z0_a = [expected_y0_a, 0.0]
sol_rk45_a = integrate.solve_ivp(ode_sys_a, (1e-6, 10.0), z0_a, method="RK45", t_eval=t_grid[1:], rtol=1e-10, atol=1e-12)
sol_radau_a = integrate.solve_ivp(ode_sys_a, (1e-6, 10.0), z0_a, method="Radau", t_eval=t_grid[1:], rtol=1e-10, atol=1e-12)

max_diff_ode_a = float(np.max(np.abs(sol_rk45_a.y[0] - sol_radau_a.y[0])))
c.check("Dual ODE solvers (RK45 vs Radau) agree for System (a)", max_diff_ode_a < 1e-8, f"max_diff = {max_diff_ode_a:.2e}")

# Check agreement between scipy.signal and ODE for (a)
max_diff_tf_ode_a = float(np.max(np.abs(y_a[1:] - sol_rk45_a.y[0])))
c.check("Transfer function and ODE step response agree for System (a)", max_diff_tf_ode_a < 1e-4, f"max_diff = {max_diff_tf_ode_a:.2e}")


# (b) Two degrees of freedom:
# u = [ki*x_I + (a*kd - kp)*y] / (1 + b*kd)
# y(0) = 0, x_I(0) = 0.
def ode_sys_b(t, z):
    y_val, x_I = z[0], z[1]
    u = (ki_val * x_I + (a_val * kd_val - kp_val) * y_val) / (1.0 + b_val * kd_val)
    dy = -a_val * y_val + b_val * u
    dx_I = 1.0 - y_val
    return [dy, dx_I]


z0_b = [0.0, 0.0]
sol_rk45_b = integrate.solve_ivp(ode_sys_b, (0.0, 10.0), z0_b, method="RK45", t_eval=t_grid, rtol=1e-10, atol=1e-12)
sol_radau_b = integrate.solve_ivp(ode_sys_b, (0.0, 10.0), z0_b, method="Radau", t_eval=t_grid, rtol=1e-10, atol=1e-12)

max_diff_ode_b = float(np.max(np.abs(sol_rk45_b.y[0] - sol_radau_b.y[0])))
c.check("Dual ODE solvers (RK45 vs Radau) agree for System (b)", max_diff_ode_b < 1e-8, f"max_diff = {max_diff_ode_b:.2e}")

max_diff_tf_ode_b = float(np.max(np.abs(y_b - sol_rk45_b.y[0])))
c.check("Transfer function and ODE step response agree for System (b)", max_diff_tf_ode_b < 1e-4, f"max_diff = {max_diff_tf_ode_b:.2e}")


# Independent all-unit-gains counterexample: architecture (b) has twice the overshoot.
reg_t = np.linspace(0., 20., 20001)
_, reg_a = signal.step(signal.TransferFunction([1., 1., 1.], [2., 2., 1.]), T=reg_t)
_, reg_b = signal.step(signal.TransferFunction([1.], [2., 2., 1.]), T=reg_t)
c.check("overshoot reduction is not universal", max(reg_b) > max(reg_a) and np.isclose(max(reg_b)-1, 2*(max(reg_a)-1), atol=1e-9))
submitted = final_answer_text("medium", 56)
c.check("submitted overshoot claim is qualified", "not guaranteed for arbitrary gains" in submitted)
for name, result in list(globals().copy().items()):
    if name.startswith("sol_") and hasattr(result, "success"):
        c.check("ODE completed " + name, result.success and np.isclose(result.t[-1], 10.))

c.finish()
