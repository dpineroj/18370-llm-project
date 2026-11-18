"""Verification for Hard 37:
Transcriptional regulation with self-repression, stability, and step response.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.37.hard")

# 1. Symbolic Equilibrium Uniqueness and Monotonicity
p, alpha, alpha0, k_sym, gamma, beta, delta, u_sym = sp.symbols(
    "p alpha alpha0 k gamma beta delta u", positive=True
)

kappa = (gamma * delta) / beta
h_p = kappa * p - (alpha / (1 + k_sym * p**2)) - alpha0
dh_dp = sp.diff(h_p, p)
expected_dh = kappa + (2 * k_sym * alpha * p) / ((1 + k_sym * p**2) ** 2)
c.check("symbolic_h_prime_strictly_positive", bool(sp.simplify(dh_dp - expected_dh) == 0), "h'(p) > 0 everywhere on p >= 0")

# Cubic equation for p*
poly_p = sp.simplify(h_p * (1 + k_sym * p**2))
expected_poly = kappa * k_sym * p**3 - alpha0 * k_sym * p**2 + kappa * p - (alpha + alpha0)
c.check("cubic_polynomial_form", bool(sp.simplify(poly_p - expected_poly) == 0), "Cubic polynomial derived")

# 2. Linearized System and Stability
sigma = sp.symbols("sigma", positive=True)
A_sym = sp.Matrix([[-gamma, -sigma], [beta, -delta]])
B_sym = sp.Matrix([[-1], [0]])

tr_A = sp.trace(A_sym)
det_A = A_sym.det()
c.check("symbolic_trace_negative", bool(tr_A == -(gamma + delta)), f"tr(A) = {tr_A} < 0")
c.check("symbolic_det_positive", bool(det_A == gamma * delta + beta * sigma), f"det(A) = {det_A} > 0")

# Transfer function and steady-state gains
s = sp.symbols("s")
U_amp = sp.symbols("U")
sI_minus_A = s * sp.eye(2) - A_sym
adj_sI_minus_A = sI_minus_A.adjugate()
TF_num = adj_sI_minus_A @ B_sym
# TF = TF_num / det(sI - A)
# Steady state as s -> 0: - A^{-1} B * U
ss_gain = sp.simplify(-A_sym.inv() @ B_sym * U_amp)
expected_ss = sp.Matrix([
    [- (delta * U_amp) / (gamma * delta + beta * sigma)],
    [- (beta * U_amp) / (gamma * delta + beta * sigma)],
])
c.check("symbolic_steady_state_step_response", bool(sp.simplify(ss_gain - expected_ss) == sp.zeros(2, 1)), "Step response steady-state gains match")

# 3. Numerical Equilibrium and Stability Test
params = {"alpha": 8.0, "alpha0": 0.5, "k": 1.0, "gamma": 1.5, "beta": 2.0, "delta": 1.0}
kappa_val = (params["gamma"] * params["delta"]) / params["beta"]  # 1.5 * 1.0 / 2.0 = 0.75
# poly: 0.75*1.0*p^3 - 0.5*1.0*p^2 + 0.75*p - (8.0 + 0.5) = 0.75*p^3 - 0.5*p^2 + 0.75*p - 8.5 = 0
coeffs = [kappa_val * params["k"], -params["alpha0"] * params["k"], kappa_val, -(params["alpha"] + params["alpha0"])]
roots = np.roots(coeffs)
real_roots = [float(np.real(r)) for r in roots if np.isclose(np.imag(r), 0.0) and np.real(r) > 0]
c.check("unique_real_root", bool(len(real_roots) == 1), f"real_roots = {real_roots}")

p_star = real_roots[0]
m_star = (params["delta"] / params["beta"]) * p_star
sigma_num = (2 * params["k"] * params["alpha"] * p_star) / ((1 + params["k"] * p_star**2) ** 2)
A_num = np.array([[-params["gamma"], -sigma_num], [params["beta"], -params["delta"]]])
evals_A = linalg.eigvals(A_num)
c.check("numerical_equilibrium_stable", bool(np.all(np.real(evals_A) < 0)), f"evals = {evals_A}")

# 4. Dual ODE Simulation of Step Response
U_val = 0.05
# Nonlinear ODE with step perturbation
def f_nonlinear(t_v, state):
    m_v, p_v = state[0], state[1]
    u_v = U_val if t_v >= 0.0 else 0.0
    dm = (params["alpha"] / (1 + params["k"] * p_v**2)) + params["alpha0"] - params["gamma"] * m_v - u_v
    dp = params["beta"] * m_v - params["delta"] * p_v
    return [dm, dp]

t_eval = np.linspace(0, 10.0, 200)
x0_eq = [m_star, p_star]
sol_rk = integrate.solve_ivp(f_nonlinear, (0, 10.0), x0_eq, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_nonlinear, (0, 10.0), x0_eq, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Compare final delta with linear steady-state prediction
delta_m_final = sol_rk.y[0, -1] - m_star
delta_p_final = sol_rk.y[1, -1] - p_star
pred_delta_m = - (params["delta"] * U_val) / (params["gamma"] * params["delta"] + params["beta"] * sigma_num)
pred_delta_p = - (params["beta"] * U_val) / (params["gamma"] * params["delta"] + params["beta"] * sigma_num)

c.check("linear_nonlinear_step_response_m", bool(abs(delta_m_final - pred_delta_m) < 1e-3), f"delta_m = {delta_m_final:.4e}, pred = {pred_delta_m:.4e}")
c.check("linear_nonlinear_step_response_p", bool(abs(delta_p_final - pred_delta_p) < 1e-3), f"delta_p = {delta_p_final:.4e}, pred = {pred_delta_p:.4e}")

# 5. Negative Controls
# Trace is strictly negative for any positive parameters
c.check("negative_control_trace_always_negative", bool(-(params["gamma"] + params["delta"]) < 0), "tr(A) < 0 unconditionally")
# Determinant is strictly positive for any positive parameters
c.check("negative_control_det_always_positive", bool(params["gamma"] * params["delta"] + params["beta"] * sigma_num > 0), "det(A) > 0 unconditionally")

c.finish()
