"""Verification for Hard 36:
Nondiagonal Jordan form and secular polynomial growth.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.36.hard")

# 1. Part (a): Nilpotent Jordan block for lambda = 0
t = sp.symbols("t", positive=True)
J0_sym = sp.Matrix([[0, 1], [0, 0]])
exp_J0_sym = sp.exp(J0_sym * t)
expected_exp_J0 = sp.Matrix([[1, t], [0, 1]])
c.check("part_a_symbolic_exp", bool(exp_J0_sym == expected_exp_J0), f"exp(J0*t) = {exp_J0_sym}")

# Solution from generalized eigenvector x0 = [0, 1]^T
x0_sym = sp.Matrix([0, 1])
x_t_sym = exp_J0_sym @ x0_sym
c.check("part_a_linear_growth_solution", bool(x_t_sym == sp.Matrix([t, 1])), f"x(t) = {x_t_sym}")

# 2. Part (b): 4x4 Jordan block for purely imaginary eigenvalues +/- i omega
omega = sp.symbols("omega", positive=True)
Ji_sym = sp.Matrix([
    [0, omega, 1, 0],
    [-omega, 0, 0, 1],
    [0, 0, 0, omega],
    [0, 0, -omega, 0],
])

# Matrix exponential of Ji
# Block decomposition: D = diag(Omega, Omega), N = [[0, I], [0, 0]]
exp_Ji_sym = sp.simplify(sp.exp(Ji_sym * t))
# Check (0, 2) entry is t*cos(omega*t) and (0, 3) is t*sin(omega*t)
c.check(
    "part_b_secular_term_cos",
    bool(sp.simplify(exp_Ji_sym[0, 2] - t * sp.cos(omega * t)) == 0),
    f"entry (0,2) = {exp_Ji_sym[0, 2]}",
)
c.check(
    "part_b_secular_term_sin",
    bool(sp.simplify(exp_Ji_sym[0, 3] - t * sp.sin(omega * t)) == 0),
    f"entry (0,3) = {exp_Ji_sym[0, 3]}",
)

# 3. Dual ODE Simulation for Part (a)
def f_ode_a(t_val, state):
    return [state[1], 0.0]

t_eval_a = np.linspace(0, 10.0, 100)
sol_rk_a = integrate.solve_ivp(f_ode_a, (0, 10.0), [0.0, 1.0], t_eval=t_eval_a, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_a = integrate.solve_ivp(f_ode_a, (0, 10.0), [0.0, 1.0], t_eval=t_eval_a, method="Radau", rtol=1e-10, atol=1e-12)
diff_ode_a = float(np.max(np.abs(sol_rk_a.y - sol_rad_a.y)))
c.check("dual_ode_part_a_agreement", bool(diff_ode_a < 1e-8), f"diff = {diff_ode_a:.2e}")

# Check linear growth: x_1(t) = t
diff_exact_a = float(np.max(np.abs(sol_rk_a.y[0] - t_eval_a)))
c.check("part_a_numerical_linear_growth", bool(diff_exact_a < 1e-8), f"diff_exact = {diff_exact_a:.2e}")

# 4. Dual ODE Simulation for Part (b)
omega_num = 2.5
Ji_num = np.array([
    [0.0, omega_num, 1.0, 0.0],
    [-omega_num, 0.0, 0.0, 1.0],
    [0.0, 0.0, 0.0, omega_num],
    [0.0, 0.0, -omega_num, 0.0],
])

def f_ode_b(t_val, state):
    return Ji_num @ state

x0_b = [0.0, 0.0, 1.0, 0.0]
t_eval_b = np.linspace(0, 10.0, 300)
sol_rk_b = integrate.solve_ivp(f_ode_b, (0, 10.0), x0_b, t_eval=t_eval_b, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_b = integrate.solve_ivp(f_ode_b, (0, 10.0), x0_b, t_eval=t_eval_b, method="Radau", rtol=1e-10, atol=1e-12)
diff_ode_b = float(np.max(np.abs(sol_rk_b.y - sol_rad_b.y)))
c.check("dual_ode_part_b_agreement", bool(diff_ode_b < 1e-8), f"diff = {diff_ode_b:.2e}")

# Verify norm of solution matches sqrt(t^2 + 1)
norms_b = np.sqrt(np.sum(sol_rk_b.y**2, axis=0))
expected_norms_b = np.sqrt(t_eval_b**2 + 1.0)
diff_norm_b = float(np.max(np.abs(norms_b - expected_norms_b)))
c.check("part_b_exact_norm_growth", bool(diff_norm_b < 1e-8), f"diff_norm = {diff_norm_b:.2e}")

# 5. Negative Controls
# Diagonal Jordan block (semi-simple zero / imaginary eigenvalues): no growth, bounded norm
Omega_diag = np.array([[0.0, omega_num], [-omega_num, 0.0]])
sol_diag = integrate.solve_ivp(
    lambda t_v, s: Omega_diag @ s, (0, 20.0), [1.0, 0.0], t_eval=t_eval_b, method="RK45", rtol=1e-10, atol=1e-12
)
norms_diag = np.sqrt(np.sum(sol_diag.y**2, axis=0))
c.check("negative_control_diagonal_bounded", bool(np.allclose(norms_diag, 1.0, atol=1e-10)), "Semi-simple block has bounded norm 1.0")

# Trace of Ji is zero
c.check("negative_control_trace_zero", bool(np.isclose(np.trace(Ji_num), 0.0)), "Trace of Ji is 0")

c.finish()
