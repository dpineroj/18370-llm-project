"""Verification script for Hard 67: Smith predictor sensitivity functions.

Identity to verify:
P(s) = exp(-s*tau)*P_0(s)
C(s) = C_0(s) / (1 + C_0(s)*P_0(s)*(1 - exp(-s*tau)))
S(s) = (1 + (1 - exp(-s*tau))*P_0(s)*C_0(s)) / (1 + P_0(s)*C_0(s))
T(s) = (P_0(s)*C_0(s) / (1 + P_0(s)*C_0(s))) * exp(-s*tau)
"""

import pathlib
import sys
import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks
from _lib.answer import final_answer_text  # noqa: E402

c = Checks("1.67.hard")

# 1. Symbolic proof in SymPy
s, tau = sp.symbols("s tau", positive=True)
P0 = sp.Function("P0")(s)
C0 = sp.Function("C0")(s)

D = 1 + C0 * P0 * (1 - sp.exp(-s * tau))
C = C0 / D
P = sp.exp(-s * tau) * P0
L = sp.simplify(P * C)

# Sensitivity: S = 1 / (1 + L)
# 1 + L = (D + exp(-s*tau)*P0*C0) / D = (1 + P0*C0 - P0*C0*exp(-s*tau) + P0*C0*exp(-s*tau)) / D = (1 + P0*C0) / D
# Therefore S = D / (1 + P0*C0) = (1 + (1 - exp(-s*tau))*P0*C0) / (1 + P0*C0)
S_calc = sp.simplify(1 / (1 + L))
S_target = (1 + (1 - sp.exp(-s * tau)) * P0 * C0) / (1 + P0 * C0)
c.check("symbolic_sensitivity_matches", bool(sp.simplify(S_calc - S_target) == 0))

# Complementary sensitivity: T = L / (1 + L)
T_calc = sp.simplify(L / (1 + L))
T_target = (P0 * C0 / (1 + P0 * C0)) * sp.exp(-s * tau)
c.check("symbolic_comp_sensitivity_matches", bool(sp.simplify(T_calc - T_target) == 0))

# Complementarity: S + T = 1
sum_st = sp.simplify(S_target + T_target)
c.check("sensitivity_complementarity", bool(sp.simplify(sum_st - 1) == 0))

# 2. High-precision numerical frequency-domain verification across two distinct systems
# System A: First-order lag
tau_val = 0.75
omega = np.logspace(-2, 3, 2000)
s_grid = 1j * omega

P0_grid = 1.0 / (s_grid + 1.0)
C0_grid = 3.0 + 1.5 / s_grid

D_grid = 1.0 + C0_grid * P0_grid * (1.0 - np.exp(-s_grid * tau_val))
C_grid = C0_grid / D_grid
P_grid = np.exp(-s_grid * tau_val) * P0_grid
L_grid = P_grid * C_grid

S_direct = 1.0 / (1.0 + L_grid)
T_direct = L_grid / (1.0 + L_grid)

S_formula = (1.0 + (1.0 - np.exp(-s_grid * tau_val)) * P0_grid * C0_grid) / (1.0 + P0_grid * C0_grid)
T_formula = (P0_grid * C0_grid / (1.0 + P0_grid * C0_grid)) * np.exp(-s_grid * tau_val)

max_err_S_A = np.max(np.abs(S_direct - S_formula))
max_err_T_A = np.max(np.abs(T_direct - T_formula))
c.check("numerical_freq_error_system_a_S", bool(max_err_S_A < 1e-12))
c.check("numerical_freq_error_system_a_T", bool(max_err_T_A < 1e-12))

# System B: Second-order underdamped plant with lead compensator
tau_val_B = 1.2
P0_grid_B = 4.0 / (s_grid**2 + 1.6 * s_grid + 4.0)
C0_grid_B = 2.0 * (s_grid + 1.0) / (s_grid + 5.0)

D_grid_B = 1.0 + C0_grid_B * P0_grid_B * (1.0 - np.exp(-s_grid * tau_val_B))
C_grid_B = C0_grid_B / D_grid_B
P_grid_B = np.exp(-s_grid * tau_val_B) * P0_grid_B
L_grid_B = P_grid_B * C_grid_B

S_direct_B = 1.0 / (1.0 + L_grid_B)
T_direct_B = L_grid_B / (1.0 + L_grid_B)

S_formula_B = (1.0 + (1.0 - np.exp(-s_grid * tau_val_B)) * P0_grid_B * C0_grid_B) / (1.0 + P0_grid_B * C0_grid_B)
T_formula_B = (P0_grid_B * C0_grid_B / (1.0 + P0_grid_B * C0_grid_B)) * np.exp(-s_grid * tau_val_B)

max_err_S_B = np.max(np.abs(S_direct_B - S_formula_B))
max_err_T_B = np.max(np.abs(T_direct_B - T_formula_B))
c.check("numerical_freq_error_system_b_S", bool(max_err_S_B < 1e-12))
c.check("numerical_freq_error_system_b_T", bool(max_err_T_B < 1e-12))

# 3. Dual ODE step response verification of nominal closed-loop T_0(s)
# For P0 = 1/(s+1), C0 = k (proportional control with k=2)
# T0(s) = P0 C0 / (1 + P0 C0) = 2/(s + 3)
# State equation for step response: dy/dt = -3y + 2, y(0) = 0 => y(t) = 2/3 * (1 - exp(-3t))
def deriv(t, y):
    return [-3.0 * y[0] + 2.0]

t_span = (0.0, 5.0)
t_eval = np.linspace(0.0, 5.0, 501)

sol_rk45 = integrate.solve_ivp(deriv, t_span, [0.0], t_eval=t_eval, method="RK45", rtol=1e-11, atol=1e-13)
sol_radau = integrate.solve_ivp(deriv, t_span, [0.0], t_eval=t_eval, method="Radau", rtol=1e-11, atol=1e-13)

diff_ode = np.max(np.abs(sol_rk45.y[0] - sol_radau.y[0]))
c.check("dual_ode_integrator_agreement", bool(diff_ode < 1e-9))

# Check exact analytical step response formula
y_exact = (2.0 / 3.0) * (1.0 - np.exp(-3.0 * t_eval))
max_err_analytical = np.max(np.abs(sol_rk45.y[0] - y_exact))
c.check("exact_analytical_step_response_match", bool(max_err_analytical < 1e-10))


submitted = final_answer_text("hard", 67)
c.check("submitted proof includes return-difference step", "D+e^{-s\\tau}Q" in submitted)

c.finish()
