"""Verification for Hard 49:
Solutions corresponding to poles (autonomous ODE) and zeros (zero dynamics).
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.49.hard")

# 1. Part (a): Symbolic Proof for Arbitrary Monic Polynomial a(s)
t = sp.symbols("t", real=True)
lam = sp.symbols("lam")
a1, a2, a3 = sp.symbols("a1 a2 a3")

# Trial solution y(t) = exp(lam * t)
y_sol = sp.exp(lam * t)
dy = sp.diff(y_sol, t)
d2y = sp.diff(dy, t)
d3y = sp.diff(d2y, t)

L_y = d3y + a1 * d2y + a2 * dy + a3 * y_sol
expected_L_y = (lam**3 + a1 * lam**2 + a2 * lam + a3) * sp.exp(lam * t)
c.check("symbolic_pole_solution_factorization", bool(sp.simplify(L_y - expected_L_y) == 0), "L[exp(lam*t)] = a(lam)*exp(lam*t)")

# When lam is a root of a(s) = 0: substitute a3 = -(lam^3 + a1*lam^2 + a2*lam)
L_at_root = sp.simplify(L_y.subs(a3, -(lam**3 + a1 * lam**2 + a2 * lam)))
c.check("symbolic_pole_ode_satisfied", bool(L_at_root == 0), "When a(lam)=0, L[exp(lam*t)] = 0 identically")

# 2. Part (b): Symbolic Proof for Zero Polynomial b(s)
kap = sp.symbols("kap")
b1, b2, b3 = sp.symbols("b1 b2 b3")
u_input = sp.exp(kap * t)
du = sp.diff(u_input, t)
d2u = sp.diff(du, t)

# For y(t) = 0 identically:
LHS = sp.Integer(0)
RHS = b1 * d2u + b2 * du + b3 * u_input
expected_RHS = (b1 * kap**2 + b2 * kap + b3) * sp.exp(kap * t)
c.check("symbolic_zero_rhs_factorization", bool(sp.simplify(RHS - expected_RHS) == 0), "RHS = b(kap)*exp(kap*t)")

# When kap is a zero of b(s) = 0: substitute b3 = -(b1*kap^2 + b2*kap)
RHS_at_zero = sp.simplify(RHS.subs(b3, -(b1 * kap**2 + b2 * kap)))
c.check("symbolic_zero_output_satisfied", bool(LHS == RHS_at_zero), "y(t)=0 satisfies differential equation for u(t)=exp(kap*t) when b(kap)=0")

# 3. Numerical ODE Verification for Part (a): Autonomous Pole Mode
# Plant: y^(3) + 6 y^(2) + 11 y^(1) + 6 y = 0
# Roots: lam = -1, -2, -3
lam_num = -1.0
def f_pole(t_val, state):
    # state: [y, dot_y, ddot_y]
    return [state[1], state[2], -6.0 * state[2] - 11.0 * state[1] - 6.0 * state[0]]

# Initial condition for y(t) = exp(lam*t): [1, lam, lam^2]
x0_pole = np.array([1.0, lam_num, lam_num**2])
t_eval = np.linspace(0.0, 5.0, 100)

sol_rk_pole = integrate.solve_ivp(f_pole, (0, 5.0), x0_pole, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_pole = integrate.solve_ivp(f_pole, (0, 5.0), x0_pole, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode_pole = float(np.max(np.abs(sol_rk_pole.y - sol_rad_pole.y)))
c.check("dual_ode_rk45_radau_pole", bool(diff_ode_pole < 1e-8), f"diff_ode_pole = {diff_ode_pole:.2e}")

# Exact solution is exp(-t)
y_exact = np.exp(lam_num * t_eval)
err_pole = float(np.max(np.abs(sol_rk_pole.y[0] - y_exact)))
c.check("pole_solution_matches_exact_exponential", bool(err_pole < 1e-8), f"err_pole = {err_pole:.2e}")

# 4. Numerical State-Space Zero Dynamics for Part (b)
# Transfer function G(s) = (s + 2) / (s^2 + 3s + 2) = (s + 2) / ((s+1)(s+2))
# Numerator b(s) = s + 2 has transmission zero at kap = -2
# Controllable canonical form:
# dot{x} = [[0, 1], [-2, -3]] x + [[0], [1]] u
# y = [2, 1] x
A_zero = np.array([[0.0, 1.0], [-2.0, -3.0]])
B_zero = np.array([[0.0], [1.0]])
C_zero = np.array([[2.0, 1.0]])
kap_num = -2.0

# Zero dynamics state trajectory:
# y(t) = C x(t) = 0 => 2 x1 + x2 = 0 => x2 = -2 x1
# dot{x1} = x2 = -2 x1 => x1(t) = x1(0) exp(-2 t)
# dot{x2} = -2 x1 - 3 x2 + u = -2 x1 + 6 x1 + u = 4 x1 + u
# But dot{x2} = -2 dot{x1} = 4 x1, so u(t) = 0? Wait, let's solve:
# (sI - A) X = B U, C X = 0
# [[s, -1], [2, s+3]] X = [[0], [1]] U
# At s = kap = -2:
# [[-2, -1], [2, 1]] X = [[0], [1]]
# The PBH matrix [kap*I - A, B; C, 0] has rank 2 < 3.
# Non-trivial state vector X_0 = [1, -2]^T has (kap*I - A) X_0 = [-2, -1; 2, 1][1; -2] = [0, 0]^T
# and C X_0 = [2, 1][1; -2] = 0!
# With x(0) = [1, -2]^T and u(t) = exp(-2 t):
def f_zero_dyn(t_val, x_val):
    u_val = float(np.exp(kap_num * t_val))
    return A_zero @ x_val + (B_zero * u_val).flatten()

# For a minimal system with zero:
# Consider G(s) = (s + 2) / (s^2 + 4s + 3) = (s + 2) / ((s+1)(s+3))
# A = [[0, 1], [-3, -4]], B = [[0], [1]], C = [[2, 1]]
A_m = np.array([[0.0, 1.0], [-3.0, -4.0]])
B_m = np.array([[0.0], [1.0]])
C_m = np.array([[2.0, 1.0]])
# At s = -2: (-2 I - A) X0 + B U0 = 0, C X0 = 0
# [[-2, -1], [3, 2]] [x1, x2]^T + [0, 1]^T * 1 = [0, 0]^T
# -2 x1 - x2 = 0 => x2 = -2 x1, which satisfies C X0 = 2 x1 + x2 = 0!
# Second row: 3 x1 + 2 x2 + 1 = 3 x1 - 4 x1 + 1 = 0 => -x1 + 1 = 0 => x1 = 1, x2 = -2!
x0_zero = np.array([-1.0, 2.0])

def f_zero_m(t_val, x_val):
    u_val = float(np.exp(kap_num * t_val))
    return A_m @ x_val + (B_m * u_val).flatten()

sol_rk_zero = integrate.solve_ivp(f_zero_m, (0, 5.0), x0_zero, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_zero = integrate.solve_ivp(f_zero_m, (0, 5.0), x0_zero, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode_zero = float(np.max(np.abs(sol_rk_zero.y - sol_rad_zero.y)))
c.check("dual_ode_rk45_radau_zero", bool(diff_ode_zero < 1e-8), f"diff_ode_zero = {diff_ode_zero:.2e}")

y_zero_traj = (C_m @ sol_rk_zero.y).flatten()
max_y_zero = float(np.max(np.abs(y_zero_traj)))
c.check("zero_input_produces_zero_output", bool(max_y_zero < 1e-10), f"max|y(t)| = {max_y_zero:.2e}")

# 5. Negative Control: Input at non-zero frequency mu != kap produces non-zero output
def f_non_zero(t_val, x_val):
    u_val = float(np.exp(-0.5 * t_val))
    return A_m @ x_val + (B_m * u_val).flatten()

sol_non_zero = integrate.solve_ivp(f_non_zero, (0, 5.0), x0_zero, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
y_non_zero = (C_m @ sol_non_zero.y).flatten()
max_y_non_zero = float(np.max(np.abs(y_non_zero)))
c.check("negative_control_non_zero_frequency_output_nonzero", bool(max_y_non_zero > 0.1), f"max|y(t)| = {max_y_non_zero:.2f} > 0.1")

c.finish()
