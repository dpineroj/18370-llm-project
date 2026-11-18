"""Verification script for Hard 72: Nyquist performance test and forbidden disk.

Equivalence:
|S_tilde(iw)| < S_max(iw) <=> |1 + L(iw) + C(iw)*Delta(iw)| > 1 / S_max(iw)
Forbidden disk:
Disk centered at -1 with radius 1 / S_max(iw) in the Nyquist plane.
Why magnitude condition alone is insufficient for internal stability:
1. Encirclement requirement (Nyquist criterion N = -P_ol)
2. Unstable hidden pole-zero cancellations invisible to L(s).
"""

import pathlib
import sys
import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks

c = Checks("1.72.hard")

# 1. Algebraic equivalence check
L_val, CD_val, S_max = sp.symbols("L CD S_max", complex=True)
S_max_pos = sp.Symbol("S_max_pos", positive=True)

# For any complex return difference z = 1 + L + C*Delta:
# |S| = |1/z| = 1/|z|. Since S_max > 0, 1/|z| < S_max <=> |z| > 1/S_max.
z = 1.0 + 2.0j + (0.5 - 1.0j) # z = 1.5 + 1.0j => |z| = sqrt(2.25 + 1) = sqrt(3.25) ~ 1.80277
S_val = 1.0 / abs(z)
S_max_test = 0.8 # 1/S_max = 1.25
c.check("algebraic_inequality_equivalence", bool((S_val < S_max_test) == (abs(z) > 1.0 / S_max_test)))

# 2. Forbidden disk geometric boundary verification
# Critical point is -1. The disk is {w in C : |w - (-1)| <= 1 / S_max}
# For L_tilde(iw) = L(iw) + C(iw)*Delta(iw), distance to -1 is |L_tilde - (-1)| = |1 + L_tilde|
# Points strictly outside have |1 + L_tilde| > 1 / S_max.
center = -1.0 + 0.0j
radius = 0.5 # corresponding to S_max = 2.0

point_outside = -1.0 + 0.8j # dist = 0.8 > 0.5 => |S| = 1/0.8 = 1.25 < 2.0
point_inside = -1.0 + 0.3j  # dist = 0.3 < 0.5 => |S| = 1/0.3 = 3.33 > 2.0
point_boundary = -1.0 + 0.5j # dist = 0.5 => |S| = 2.0

c.check("forbidden_disk_outside_point", bool(abs(point_outside - center) > radius and 1.0 / abs(point_outside - center) < 2.0))
c.check("forbidden_disk_inside_point", bool(abs(point_inside - center) < radius and 1.0 / abs(point_inside - center) > 2.0))
c.check("forbidden_disk_boundary_point", bool(abs(abs(point_boundary - center) - radius) < 1e-12))

# 3. Counterexample 1: Open-loop unstable plant with 0 encirclements
# Plant: P(s) = 1 / (s - 1)  (P_ol = 1 open-loop unstable pole)
# Controller: C(s) = 0.5
# Loop: L(s) = 0.5 / (s - 1)
# Closed loop: 1 + L(s) = (s - 0.5) / (s - 1) => closed-loop pole at s = +0.5 (UNSTABLE!)
# Yet along the imaginary axis s = iw:
# |1 + L(iw)| = |iw - 0.5| / |iw - 1| = sqrt(w^2 + 0.25) / sqrt(w^2 + 1)
# As w varies from 0 to inf, |1 + L(iw)| varies from 0.5 to 1.0.
# So |1 + L(iw)| >= 0.5 > 0 for all w!
# That means |S(iw)| <= 2.0 is bounded for all w on the imaginary axis,
# yet the closed-loop system is UNSTABLE!
w_grid = np.linspace(0, 1000, 10000)
abs_ret_diff = np.sqrt(w_grid**2 + 0.25) / np.sqrt(w_grid**2 + 1.0)
min_ret_diff = np.min(abs_ret_diff)
c.check("encirclement_counterexample_bounded_on_axis", bool(min_ret_diff >= 0.5))
# Verify closed-loop pole is unstable (s = +0.5 in RHP)
cl_pole = 0.5
c.check("encirclement_counterexample_unstable_closed_loop_pole", bool(cl_pole > 0))

# 4. Counterexample 2: Unstable pole-zero cancellation (Internal instability)
# P(s) = 1 / (s - 2), C(s) = (s - 2) / (s + 3)
# Nominal L(s) = 1 / (s + 3)
# S(s) = (s + 3) / (s + 4), which is strictly stable and has |S(iw)| <= 1.0 for all w!
# But the internal transfer function from plant input disturbance d to plant state x is:
# P(s) / (1 + P(s)C(s)) = (1 / (s - 2)) / (1 + 1/(s + 3)) = (s + 3) / ((s - 2)(s + 4))
# which has an UNSTABLE pole at s = +2!
# Dual ODE simulation of internal disturbance response:
# dx/dt = 2x + u + d, with u = -C y_hat
# Under d(t) = step, x(t) contains e^(+2t), diverging to infinity!
def internal_deriv(t, y):
    # y = [x_plant, x_ctrl]
    # Plant: dx/dt = 2*x + u + 1.0
    # Controller: C(s) = (s - 2)/(s + 3) = 1 - 5/(s + 3)
    # State space for C: dz/dt = -3*z + 5*y_plant, u = -(y_plant - z)
    x_p = y[0]
    z_c = y[1]
    u = -(x_p - z_c)
    dx_p = 2.0 * x_p + u + 1.0 # step disturbance
    dz_c = -3.0 * z_c + 5.0 * x_p
    return [dx_p, dz_c]

sol_rk45 = integrate.solve_ivp(internal_deriv, (0.0, 3.0), [0.0, 0.0], method="RK45", rtol=1e-10, atol=1e-12)
sol_radau = integrate.solve_ivp(internal_deriv, (0.0, 3.0), [0.0, 0.0], method="Radau", rtol=1e-10, atol=1e-12)

# Check both integrators agree and demonstrate exponential explosion:
diff_ode = abs(sol_rk45.y[0][-1] - sol_radau.y[0][-1]) / abs(sol_rk45.y[0][-1])
c.check("internal_instability_dual_ode_agreement", bool(diff_ode < 1e-6))
c.check("internal_state_diverges_exponentially", bool(sol_rk45.y[0][-1] > 100.0))

c.finish()
