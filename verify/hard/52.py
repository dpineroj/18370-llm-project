"""Verification for Hard 52:
Vectored-thrust aircraft lateral dynamics block diagram, transfer functions, and RHP zero.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.52.hard")

# 1. Symbolic Block Diagram Derivation
s, r, J, m, g, c_d = sp.symbols("s r J m g c", positive=True)

# Path to theta: u1 -> r/(J*s^2) -> theta
H_theta_sym = r / (J * s**2)
expected_H_theta = r / (J * s**2)
c.check("transfer_function_theta_u1", bool(sp.simplify(H_theta_sym - expected_H_theta) == 0), f"H_theta = {H_theta_sym}")

# Path to summing junction: nu = u1 + (-mg)*theta = u1 * (1 - mg*r/(J*s^2))
nu_over_u1 = 1 - m * g * (r / (J * s**2))
expected_nu = (J * s**2 - m * g * r) / (J * s**2)
c.check("summing_junction_transfer_function", bool(sp.simplify(nu_over_u1 - expected_nu) == 0), f"nu/u1 = {nu_over_u1}")

# Path to x: x = 1/(m*s^2 + c*s) * nu
H_x_sym = sp.simplify(nu_over_u1 * (1 / (m * s**2 + c_d * s)))
expected_H_x = (J * s**2 - m * g * r) / (J * s**2 * (m * s**2 + c_d * s))
c.check("transfer_function_x_u1", bool(sp.simplify(H_x_sym - expected_H_x) == 0), f"H_x = {H_x_sym}")

# 2. Transmission Zero Analysis
num_x = sp.Poly(sp.numer(H_x_sym), s)
zeros_x = sp.solve(num_x, s)
rhp_zero = [z for z in zeros_x if sp.simplify(z.subs({m: 1, g: 9.8, r: 0.1, J: 0.05})) > 0][0]
expected_rhp = sp.sqrt(m * g * r / J)
c.check("non_minimum_phase_rhp_zero", bool(sp.simplify(rhp_zero - expected_rhp) == 0), f"z_RHP = {rhp_zero}")

# 3. State-Space Realization Equivalence
# State: z = [theta, dot_theta, x, dot_x]^T
A_ss_sym = sp.Matrix([
    [0, 1, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 1],
    [-g, 0, 0, -c_d / m],
])
B_ss_sym = sp.Matrix([[0], [r / J], [0], [1 / m]])
C_theta_sym = sp.Matrix([[1, 0, 0, 0]])
C_x_sym = sp.Matrix([[0, 0, 1, 0]])

# Resolvent
sI_A = s * sp.eye(4) - A_ss_sym
resolv = sI_A.inv()
H_theta_ss = sp.simplify((C_theta_sym @ resolv @ B_ss_sym)[0, 0])
H_x_ss = sp.simplify((C_x_sym @ resolv @ B_ss_sym)[0, 0])

c.check("state_space_theta_match", bool(sp.simplify(H_theta_ss - expected_H_theta) == 0), "SS matches H_theta")
c.check("state_space_x_match", bool(sp.simplify(H_x_ss - expected_H_x) == 0), "SS matches H_x")

# 4. Dual ODE Simulation and Undershoot Characterization
# Physical values for experimental planar aircraft
m_v, J_v, r_v, g_v, c_v = 1.5, 0.047, 0.25, 9.8, 0.1
A_num = np.array([
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [-g_v, 0.0, 0.0, -c_v / m_v],
])
B_num = np.array([[0.0], [r_v / J_v], [0.0], [1.0 / m_v]])
C_x_num = np.array([[0.0, 0.0, 1.0, 0.0]])

# Step input u1(t) = 0.1 N
def f_aircraft(t_val, state):
    u_val = 0.1
    return A_num @ state + (B_num * u_val).flatten()

z0 = np.zeros(4)
t_eval = np.linspace(0.0, 2.0, 200)

sol_rk = integrate.solve_ivp(f_aircraft, (0, 2.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_aircraft, (0, 2.0), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Initial movement is in positive direction (x > 0 initially from 1/m * u1), then swings negative
# due to -g * theta integration:
# x(t) = (1/m)*(t^2/2)*u1 - g*(r/J)*(t^4/24)*u1
x_traj = sol_rk.y[2, :]
initial_pos = bool(x_traj[10] > 0.0)  # at early t, direct force pushes cart right
c.check("initial_direct_acceleration_positive", initial_pos, "Initial motion is positive from direct force")

# Later t: negative drift from tilted thrust
later_neg = bool(x_traj[-1] < 0.0)
c.check("subsequent_reversal_negative", later_neg, "Later motion reverses negative due to -mg*theta tilt")

# 5. Negative Control: Missing Direct Force Has No Positive Peak
B_no_direct = np.array([[0.0], [r_v / J_v], [0.0], [0.0]])
sol_no_dir = integrate.solve_ivp(lambda t_v, s_v: A_num @ s_v + (B_no_direct * 0.1).flatten(), (0, 2.0), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
x_no_dir = sol_no_dir.y[2, :]
c.check("negative_control_missing_direct_force_never_positive", bool(np.all(x_no_dir[1:] <= 0.0)), "Without direct force, x(t) is strictly negative")

c.finish()
