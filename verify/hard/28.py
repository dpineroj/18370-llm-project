"""Verification for Hard 28:
Lyapunov functions for:
dot{x}_1 = -a x_1,  dot{x}_2 = -b x_1 - c x_2,  with a, b, c > 0.
Investigate V_1(x) = 0.5*x_1^2 + 0.5*x_2^2
and V_2(x) = 0.5*x_1^2 + 0.5*(x_2 + b/(c - a)*x_1)^2.

Checks:
- Symbolic derivative dot{V}_1 = -a*x_1^2 - b*x_1*x_2 - c*x_2^2
- Determinant of symmetric matrix Q_1: det(Q_1) = a*c - b^2 / 4
- Condition for V_1: b^2 <= 4*a*c (strict if b^2 < 4*a*c)
- Numerical falsification of V_1 when b^2 > 4*a*c: finding direction with dot{V}_1 > 0
- Numerical confirmation of V_1 when b^2 <= 4*a*c: dot{V}_1 < 0 on fine circle grid
- Symbolic derivative dot{V}_2 = -a*x_1^2 - c*(x_2 + b/(c-a)*x_1)^2
- Verification that dot{z}_2 = -c*z_2 holds identically for z_2 = x_2 + b/(c-a)*x_1
- Condition for V_2: c != a (holds for any b > 0)
- Numerical confirmation of V_2 for both c > a and c < a across large b
- Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12) of the 2D system
- Negative controls:
  * V_1 fails when b = 3, a = c = 1 (b^2 = 9 > 4)
  * V_2 undefined at c = a
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.28.hard")

# 1. Symbolic Derivation of dot{V}_1
x1, x2, a_sym, b_sym, c_sym = sp.symbols("x1 x2 a b c", real=True)
x1_dot = -a_sym * x1
x2_dot = -b_sym * x1 - c_sym * x2

V1 = sp.Rational(1, 2) * x1**2 + sp.Rational(1, 2) * x2**2
V1_dot = x1 * x1_dot + x2 * x2_dot
V1_dot_expected = -a_sym * x1**2 - b_sym * x1 * x2 - c_sym * x2**2
c.check("symbolic_V1_dot", bool(sp.expand(V1_dot - V1_dot_expected) == 0), f"dot(V1) = {sp.expand(V1_dot)}")

# Quadratic form: - [x1, x2] * [[a, b/2], [b/2, c]] * [x1, x2]^T
Q1 = sp.Matrix([[a_sym, b_sym / 2], [b_sym / 2, c_sym]])
det_Q1 = sp.simplify(Q1.det())
c.check("det_Q1_formula", bool(det_Q1 == a_sym * c_sym - b_sym**2 / 4), f"det(Q1) = {det_Q1}")

# 2. Numerical Testing of V_1
# Case 2A: b^2 <= 4*a*c (e.g., a=1, c=1, b=1 => b^2 = 1 <= 4)
a_val, c_val, b_val_stable = 1.0, 1.0, 1.0
thetas = np.linspace(0, 2 * np.pi, 360, endpoint=False)
x1_grid = np.cos(thetas)
x2_grid = np.sin(thetas)
V1_dot_vals = -a_val * x1_grid**2 - b_val_stable * x1_grid * x2_grid - c_val * x2_grid**2
c.check("V1_negative_when_b_small", bool(np.all(V1_dot_vals < 0)), f"dot(V1) < 0 everywhere on unit circle (max = {np.max(V1_dot_vals):.4f})")

# Case 2B: b^2 > 4*a*c (e.g., a=1, c=1, b=3 => b^2 = 9 > 4)
b_val_unstable = 3.0
V1_dot_unstable = -a_val * x1_grid**2 - b_val_unstable * x1_grid * x2_grid - c_val * x2_grid**2
max_dot = float(np.max(V1_dot_unstable))
c.check("V1_positive_when_b_large", bool(max_dot > 0), f"dot(V1) attains positive values: max = {max_dot:.4f} > 0")

# 3. Symbolic Derivation of dot{V}_2
z2 = x2 + (b_sym / (c_sym - a_sym)) * x1
z2_dot = sp.simplify((-b_sym * x1 - c_sym * x2) + (b_sym / (c_sym - a_sym)) * (-a_sym * x1))
c.check("z2_diagonalized", bool(sp.simplify(z2_dot - (-c_sym * z2)) == 0), "dot(z2) = -c * z2 holds identically")

V2 = sp.Rational(1, 2) * x1**2 + sp.Rational(1, 2) * z2**2
V2_dot = x1 * x1_dot + z2 * z2_dot
V2_dot_expected = -a_sym * x1**2 - c_sym * z2**2
c.check("symbolic_V2_dot", bool(sp.simplify(V2_dot - V2_dot_expected) == 0), "dot(V2) equals -a*x1^2 - c*z2^2")

# 4. Numerical Testing of V_2
# Test with b very large (e.g., b = 10), c != a
for a_t, c_t, b_t in [(1.0, 2.0, 10.0), (3.0, 1.0, 10.0)]:
    z2_vals = x2_grid + (b_t / (c_t - a_t)) * x1_grid
    V2_dot_vals = -a_t * x1_grid**2 - c_t * z2_vals**2
    c.check(
        f"V2_negative_a_{a_t}_c_{c_t}",
        bool(np.all(V2_dot_vals < 0)),
        f"a={a_t}, c={c_t}, b={b_t}: dot(V2) < 0 everywhere (max = {np.max(V2_dot_vals):.4f})",
    )

# 5. Dual ODE Simulation of the Linear System
# System with a = 1, b = 2, c = 3
A_mat = np.array([[-1.0, 0.0], [-2.0, -3.0]])


def ode_sys(t, x_arr):
    return A_mat @ x_arr


t_span = (0.0, 5.0)
t_eval = np.linspace(0.0, 5.0, 501)
x_init = np.array([1.0, -1.0])

sol_rk = integrate.solve_ivp(ode_sys, t_span, x_init, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_sys, t_span, x_init, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

x_final = sol_rad.y[:, -1]
c.check("origin_attracting", bool(np.linalg.norm(x_final) < 1e-2), f"||x(5)|| = {np.linalg.norm(x_final):.4e} -> 0")

# 6. Negative Controls
# V_1 fails for b = 3 > 2*sqrt(1*1) = 2
c.check("negative_control_V1_fails", bool(b_val_unstable**2 > 4 * a_val * c_val), "b=3 fails b^2 <= 4ac")

# V_2 is undefined at c = a
V2_at_unit_state = V2.subs({x1: 1, x2: 0, b_sym: 1})
c.check("negative_control_V2_singularity",
        sp.limit(V2_at_unit_state, c_sym, a_sym) == sp.oo,
        "V2 at (1,0) diverges as c approaches a for b=1")

c.finish()
