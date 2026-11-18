"""Verification for Hard 32:
Self-activating genetic circuit equilibria and Lyapunov stability analysis.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.32.hard")

# 1. Symbolic Derivation of Nullclines and Jacobian
m, p, alpha, alpha0, k_sym, gamma, beta, delta = sp.symbols(
    "m p alpha alpha0 k gamma beta delta", positive=True
)

m_dot = (alpha * p**2) / (1 + k_sym * p**2) + alpha0 - gamma * m
p_dot = beta * m - delta * p

# Steady state: m = (delta / beta) * p
kappa = (gamma * delta) / beta
g_p = kappa * p - (alpha * p**2) / (1 + k_sym * p**2) - alpha0
poly_p = sp.simplify(g_p * (1 + k_sym * p**2))
expected_poly = kappa * k_sym * p**3 - (alpha + alpha0 * k_sym) * p**2 + kappa * p - alpha0
c.check("cubic_polynomial_derivation", bool(sp.simplify(poly_p - expected_poly) == 0), "Cubic polynomial derived")

# Jacobian matrix
J_sym = sp.Matrix([[sp.diff(m_dot, m), sp.diff(m_dot, p)], [sp.diff(p_dot, m), sp.diff(p_dot, p)]])
tr_J = sp.simplify(sp.trace(J_sym))
expected_tr = -(gamma + delta)
c.check("jacobian_trace_negative", bool(sp.simplify(tr_J - expected_tr) == 0), f"tr(J) = {tr_J} < 0")

det_J = sp.simplify(J_sym.det())
# Show det(J) = beta * g'(p)
g_prime = sp.diff(g_p, p)
c.check("jacobian_det_proportional_to_gprime", bool(sp.simplify(det_J - beta * g_prime) == 0), "det(J) = beta * g'(p)")

# 2. Numerical Monostable Regime
# Choose parameters with single equilibrium
params_mono = {"alpha": 1.0, "alpha0": 0.5, "k": 1.0, "gamma": 1.0, "beta": 1.0, "delta": 1.0}
# kappa = 1.0. poly: 1.0*p^3 - 1.5*p^2 + 1.0*p - 0.5 = 0
coeffs_mono = [1.0, -1.5, 1.0, -0.5]
roots_mono = np.roots(coeffs_mono)
real_roots_mono = [float(np.real(r)) for r in roots_mono if np.isclose(np.imag(r), 0.0) and np.real(r) > 0]
c.check("monostable_single_root", bool(len(real_roots_mono) == 1), f"real_roots = {real_roots_mono}")

p_mono = real_roots_mono[0]
m_mono = (params_mono["delta"] / params_mono["beta"]) * p_mono
f_prime_mono = (2 * params_mono["alpha"] * p_mono) / ((1 + params_mono["k"] * p_mono**2) ** 2)
J_mono = np.array([[-params_mono["gamma"], f_prime_mono], [params_mono["beta"], -params_mono["delta"]]])
evals_mono = linalg.eigvals(J_mono)
c.check("monostable_stable", bool(np.all(np.real(evals_mono) < 0)), f"evals = {evals_mono}")

# Lyapunov equation for monostable state
P_mono = linalg.solve_continuous_lyapunov(J_mono.T, -np.eye(2))
c.check("monostable_lyapunov_posdef", bool(np.all(linalg.eigvalsh(P_mono) > 0)), "Lyapunov P is positive definite")

# 3. Numerical Bistable Regime
# Parameters chosen to have 3 positive real roots
params_bi = {"alpha": 5.0, "alpha0": 0.2, "k": 1.0, "gamma": 1.0, "beta": 1.0, "delta": 2.0}
# kappa = 1.0 * 2.0 / 1.0 = 2.0.
# poly: 2.0*p^3 - (5.0 + 0.2)*p^2 + 2.0*p - 0.2 = 2.0*p^3 - 5.2*p^2 + 2.0*p - 0.2 = 0
coeffs_bi = [2.0, -5.2, 2.0, -0.2]
roots_bi = np.sort([float(np.real(r)) for r in np.roots(coeffs_bi) if np.isclose(np.imag(r), 0.0) and np.real(r) > 0])
c.check("bistable_three_roots", bool(len(roots_bi) == 3), f"bistable roots = {roots_bi}")

p1, p2, p3 = roots_bi[0], roots_bi[1], roots_bi[2]

def get_jacobian_evals(p_val):
    fp = (2 * params_bi["alpha"] * p_val) / ((1 + params_bi["k"] * p_val**2) ** 2)
    J = np.array([[-params_bi["gamma"], fp], [params_bi["beta"], -params_bi["delta"]]])
    return J, linalg.eigvals(J), linalg.det(J)

J1, ev1, det1 = get_jacobian_evals(p1)
J2, ev2, det2 = get_jacobian_evals(p2)
J3, ev3, det3 = get_jacobian_evals(p3)

c.check("p1_stable", bool(np.all(np.real(ev1) < 0) and det1 > 0), f"p1={p1:.3f}: evals={ev1}, det={det1:.3f}")
c.check("p2_saddle_unstable", bool(det2 < 0 and np.min(np.real(ev2)) < 0 < np.max(np.real(ev2))), f"p2={p2:.3f}: evals={ev2}, det={det2:.3f}")
c.check("p3_stable", bool(np.all(np.real(ev3) < 0) and det3 > 0), f"p3={p3:.3f}: evals={ev3}, det={det3:.3f}")

# 4. Dual ODE Simulation in Bistable Regime
def f_bi(t, state):
    m_val, p_val = state[0], state[1]
    dm = (params_bi["alpha"] * p_val**2) / (1 + params_bi["k"] * p_val**2) + params_bi["alpha0"] - params_bi["gamma"] * m_val
    dp = params_bi["beta"] * m_val - params_bi["delta"] * p_val
    return [dm, dp]

m1 = (params_bi["delta"] / params_bi["beta"]) * p1
m3 = (params_bi["delta"] / params_bi["beta"]) * p3

t_span = (0, 60.0)
t_eval = np.linspace(0, 60.0, 300)

# Initial state below saddle -> converges to (m1, p1)
x0_low = [0.1, 0.1]
sol_rk_low = integrate.solve_ivp(f_bi, t_span, x0_low, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_low = integrate.solve_ivp(f_bi, t_span, x0_low, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_low = float(np.max(np.abs(sol_rk_low.y - sol_rad_low.y)))
c.check("dual_ode_low_agreement", bool(diff_low < 1e-8), f"diff_low = {diff_low:.2e}")
c.check("low_converges_to_p1", bool(abs(sol_rk_low.y[1, -1] - p1) < 1e-4), f"p_final = {sol_rk_low.y[1, -1]:.4f} -> {p1:.4f}")

# Initial state above saddle -> converges to (m3, p3)
x0_high = [6.0, 4.0]
sol_rk_high = integrate.solve_ivp(f_bi, t_span, x0_high, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_high = integrate.solve_ivp(f_bi, t_span, x0_high, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_high = float(np.max(np.abs(sol_rk_high.y - sol_rad_high.y)))
c.check("dual_ode_high_agreement", bool(diff_high < 1e-8), f"diff_high = {diff_high:.2e}")
c.check("high_converges_to_p3", bool(abs(sol_rk_high.y[1, -1] - p3) < 1e-4), f"p_final = {sol_rk_high.y[1, -1]:.4f} -> {p3:.4f}")

# 5. Negative Controls
# Trace is strictly negative for any positive parameters, so tr(J) = 0 is impossible
c.check("negative_control_trace_strictly_negative", bool(-(params_bi["gamma"] + params_bi["delta"]) < 0), "tr(J) < 0 always")
# Saddle cannot have a positive-definite Lyapunov matrix
P2 = linalg.solve_continuous_lyapunov(J2.T, -np.eye(2))
c.check("negative_control_saddle_not_posdef", bool(not np.all(linalg.eigvalsh(P2) > 0)), "Saddle cannot have positive-definite Lyapunov P")

c.finish()
