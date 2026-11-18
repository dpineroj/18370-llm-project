"""Verification for Hard 40:
Non-maintainable equilibria in normalized pendulum-on-cart model.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.40.hard")

# 1. Symbolic Derivation of Equilibrium Conditions
x_pos, v_cart, theta, omega_pen, u_const = sp.symbols("x v_cart theta omega_pen u", real=True)
theta0 = sp.symbols("theta0", real=True)

# Full state derivatives
# d(x)/dt = v_cart
# d(v_cart)/dt = u
# d(theta)/dt = omega_pen
# d(omega_pen)/dt = -theta + u

# Equilibrium requires all time derivatives to vanish:
eq_v_cart = sp.Eq(v_cart, 0)
eq_a_cart = sp.Eq(u_const, 0)
eq_omega = sp.Eq(omega_pen, 0)
eq_alpha = sp.Eq(-theta0 + u_const, 0)

# From cart: u = 0
sol_u = sp.solve(eq_a_cart, u_const)[0]
c.check("cart_rest_forces_zero_input", bool(sol_u == 0), f"u = {sol_u}")

# From pendulum: theta0 = u = 0
sol_theta = sp.solve(eq_alpha.subs(u_const, sol_u), theta0)[0]
c.check("equilibrium_forces_theta_zero", bool(sol_theta == 0), f"theta0 = {sol_theta}")

# 2. State-Space Nullspace Characterization
# X = [x, v_cart, theta, omega_pen]^T
A_mat = sp.Matrix([
    [0, 1, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 1],
    [0, 0, -1, 0],
])
B_vec = sp.Matrix([[0], [1], [0], [1]])

# For constant u and equilibrium: A X + B u = 0
# Row 2: 0*x + 0*v + 0*theta + 0*omega + 1*u = 0 => u = 0
# Row 4: -theta + u = 0 => -theta + 0 = 0 => theta = 0
# Row 1: v_cart = 0
# Row 3: omega_pen = 0
# Row 1 and 2 leave x arbitrary
null_X = A_mat.nullspace()
c.check("nullspace_only_pure_position", bool(len(null_X) == 1 and null_X[0] == sp.Matrix([1, 0, 0, 0])), "Only purely cart position is an equilibrium")

# 3. Dynamic Simulation of Attempted Tilt Maintenance (u = theta0)
theta0_val = 0.5  # prescribed nonzero angle (e.g. 0.5 rad)
u_attempt = theta0_val

def f_pendulum_cart(t_v, state):
    # state = [x, v_cart, theta, omega_pen]
    x, v, th, om = state
    dx = v
    dv = u_attempt
    dth = om
    dom = -th + u_attempt
    return [dx, dv, dth, dom]

# Initial condition: at prescribed angle with zero velocities
x0_state = [0.0, 0.0, theta0_val, 0.0]
t_eval = np.linspace(0, 5.0, 100)

sol_rk = integrate.solve_ivp(f_pendulum_cart, (0, 5.0), x0_state, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_pendulum_cart, (0, 5.0), x0_state, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Check pendulum angle remains constant: theta(t) == theta0
max_theta_err = float(np.max(np.abs(sol_rk.y[2] - theta0_val)))
c.check("pendulum_held_at_theta0", bool(max_theta_err < 1e-12), f"max_theta_err = {max_theta_err:.2e}")

# Check that cart accelerates and position grows quadratically: x(t) = 0.5 * u * t^2
expected_x = 0.5 * u_attempt * t_eval**2
diff_x = float(np.max(np.abs(sol_rk.y[0] - expected_x)))
c.check("cart_accelerates_quadratically", bool(diff_x < 1e-10), f"diff_x = {diff_x:.2e}")

# Cart velocity grows linearly: v(t) = u * t
expected_v = u_attempt * t_eval
diff_v = float(np.max(np.abs(sol_rk.y[1] - expected_v)))
c.check("cart_velocity_grows_linearly", bool(diff_v < 1e-10), f"diff_v = {diff_v:.2e}")

# Cart is NOT at rest: v(5) = 2.5 m/s != 0
v_final = float(sol_rk.y[1, -1])
c.check("cart_not_at_rest", bool(v_final > 2.0), f"v_final = {v_final:.2f} != 0")

# 4. Negative Controls
# For theta0 = 0, u = 0, cart remains at rest and pendulum remains upright
sol_zero = integrate.solve_ivp(
    lambda t_v, s: [s[1], 0.0, s[3], -s[2]], (0, 5.0), [1.0, 0.0, 0.0, 0.0], method="RK45", rtol=1e-10, atol=1e-12
)
c.check("negative_control_theta_zero_is_equilibrium", bool(np.allclose(sol_zero.y[:, -1], [1.0, 0.0, 0.0, 0.0], atol=1e-12)), "theta0 = 0 is a genuine equilibrium")

c.finish()
