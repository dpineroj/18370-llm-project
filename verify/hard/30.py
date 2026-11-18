"""Verification for Hard 30:
Discrete-time Lyapunov theorem and compact sublevel set forward invariance.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.30.hard")

# 1. Symbolic discrete Lyapunov linearized expansion
x1, x2 = sp.symbols("x1 x2", real=True)
x = sp.Matrix([x1, x2])
A_sym = sp.Matrix([[sp.Rational(1, 2), -sp.Rational(1, 5)], [sp.Rational(3, 10), sp.Rational(3, 5)]])
h_sym = sp.Matrix([sp.Rational(1, 10) * x1**2, -sp.Rational(1, 10) * x2**2])
f_sym = A_sym @ x + h_sym

A_num = np.array([[0.5, -0.2], [0.3, 0.6]])
P_num = linalg.solve_discrete_lyapunov(A_num, np.eye(2))
p11, p12, p22 = (
    sp.Rational(round(P_num[0, 0] * 1000), 1000),
    sp.Rational(round(P_num[0, 1] * 1000), 1000),
    sp.Rational(round(P_num[1, 1] * 1000), 1000),
)
P_sym = sp.Matrix([[p11, p12], [p12, p22]])
V_sym = (x.T @ P_sym @ x)[0, 0]
V_f_sym = (f_sym.T @ P_sym @ f_sym)[0, 0]
Delta_V = sp.simplify(V_f_sym - V_sym)

hessian_0 = sp.hessian(Delta_V, x).subs({x1: 0, x2: 0})
evals_hessian = [float(ev) for ev in hessian_0.eigenvals().keys()]
c.check("symbolic_hessian_negative_definite", bool(all(ev < 0 for ev in evals_hessian)), f"evals = {evals_hessian}")

# 2. Numerical sublevel set forward invariance
def f_map(pt):
    return np.array([
        0.5 * pt[0] - 0.2 * pt[1] + 0.2 * pt[0] * pt[1],
        0.3 * pt[0] + 0.6 * pt[1] - 0.15 * pt[0] ** 2,
    ])

grid_1d = np.linspace(-0.8, 0.8, 81)
X1, X2 = np.meshgrid(grid_1d, grid_1d)
c_level = 0.5
points_in_Omega = []
for p1, p2 in zip(X1.ravel(), X2.ravel(), strict=False):
    pt = np.array([p1, p2])
    if pt.T @ P_num @ pt <= c_level:
        points_in_Omega.append(pt)

c.check("sublevel_set_nonempty", bool(len(points_in_Omega) > 50), f"points = {len(points_in_Omega)}")

max_V_next = 0.0
all_decreased = True
for pt in points_in_Omega:
    pt_next = f_map(pt)
    v_curr = pt.T @ P_num @ pt
    v_next = pt_next.T @ P_num @ pt_next
    max_V_next = max(max_V_next, v_next)
    if np.linalg.norm(pt) > 1e-4 and v_next >= v_curr:
        all_decreased = False

c.check("sublevel_forward_invariance", bool(max_V_next <= c_level), f"max_V_next = {max_V_next:.4f} <= {c_level}")
c.check("strict_lyapunov_decrease", bool(all_decreased), "Delta V < 0 on all non-zero grid points")

# 3. Discrete trajectory convergence
x_init = np.array([0.3, -0.2])
xk = x_init.copy()
for _ in range(40):
    xk = f_map(xk)

c.check("discrete_trajectory_convergence", bool(np.linalg.norm(xk) < 1e-8), f"||x(40)|| = {np.linalg.norm(xk):.2e}")

# 4. Continuous-time gradient flow dual ODE
def ode_grad(t, state):
    return -P_num @ state

t_eval = np.linspace(0, 5.0, 50)
sol_rk = integrate.solve_ivp(ode_grad, (0, 5.0), x_init, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_radau = integrate.solve_ivp(ode_grad, (0, 5.0), x_init, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_grad = float(np.max(np.abs(sol_rk.y - sol_radau.y)))
c.check("dual_ode_rk45_radau", bool(diff_grad < 1e-8), f"diff_grad = {diff_grad:.2e}")

# 5. Negative controls
# Pure rotation
theta = 0.5
R = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
pt_rot = np.array([1.0, 0.0])
for _ in range(20):
    pt_rot = R @ pt_rot
c.check("negative_control_rotation_neutral", bool(np.isclose(np.linalg.norm(pt_rot), 1.0, atol=1e-12)), "||x|| remains 1.0")

# Trajectory escape outside basin
def f_escape(val):
    return 0.5 * val + val**3

val_out = 1.0
for _ in range(3):
    val_out = f_escape(val_out)
c.check("negative_control_escape_outside_basin", bool(val_out > 10.0), f"escaped to {val_out:.1f}")

c.finish()
