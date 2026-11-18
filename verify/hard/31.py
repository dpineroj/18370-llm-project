"""Verification for Hard 31:
Operational-amplifier oscillator and stable limit cycle.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.31.hard")

# 1. Symbolic derivation of state equations via KCL
R1, R2, R3, R4, R11, R22, C1, C2 = sp.symbols("R1 R2 R3 R4 R11 R22 C1 C2", positive=True)
v1, v2, v3, ae, v0 = sp.symbols("v1 v2 v3 ae v0", real=True)
dv1_dt, dv2_dt = sp.symbols("dv1_dt dv2_dt", real=True)
ae_def = v1**2 + v2**2 - v0**2

# Stage 2: v2/R3 + v3/R4 = 0
v3_sol = sp.solve(sp.Eq(v2 / R3 + v3 / R4, 0), v3)[0]
c.check("stage2_inverting_gain", bool(sp.simplify(v3_sol - (-(R4 / R3) * v2)) == 0), f"v3 = {v3_sol}")

# Stage 3: v3/R1 + (ae*v1)/R11 + C1*dv1_dt = 0
dv1_sol = sp.solve(sp.Eq(v3_sol / R1 + (ae * v1) / R11 + C1 * dv1_dt, 0), dv1_dt)[0].subs(ae, ae_def)
expected_dv1 = (R4 / (R1 * R3 * C1)) * v2 + (1 / (R11 * C1)) * v1 * (v0**2 - v1**2 - v2**2)
c.check("stage3_dv1_equation", bool(sp.simplify(dv1_sol - expected_dv1) == 0), "dv1/dt matches textbook model")

# Stage 1: v1/R2 + (ae*v2)/R22 + C2*dv2_dt = 0
dv2_sol = sp.solve(sp.Eq(v1 / R2 + (ae * v2) / R22 + C2 * dv2_dt, 0), dv2_dt)[0].subs(ae, ae_def)
expected_dv2 = -(1 / (R2 * C2)) * v1 + (1 / (R22 * C2)) * v2 * (v0**2 - v1**2 - v2**2)
c.check("stage1_dv2_equation", bool(sp.simplify(dv2_sol - expected_dv2) == 0), "dv2/dt matches textbook model")

# 2. Radial energy derivative
omega0, gamma1, gamma2 = sp.symbols("omega0 gamma1 gamma2", positive=True)
r2 = v1**2 + v2**2
dv1 = omega0 * v2 + gamma1 * v1 * (v0**2 - r2)
dv2 = -omega0 * v1 + gamma2 * v2 * (v0**2 - r2)
dr2_dt = sp.simplify(2 * v1 * dv1 + 2 * v2 * dv2)
expected_dr2_dt = 2 * (gamma1 * v1**2 + gamma2 * v2**2) * (v0**2 - r2)
c.check("radial_derivative_formula", bool(sp.simplify(dr2_dt - expected_dr2_dt) == 0), "d(r^2)/dt cross-terms cancel")

# 3. Dual ODE simulation: inside and outside trajectories
omega0_num = 5.0
v0_num = 2.0
gamma1_num = 1.5
gamma2_num = 2.5

def f_osc(t, y):
    val_r2 = y[0] ** 2 + y[1] ** 2
    return [
        omega0_num * y[1] + gamma1_num * y[0] * (v0_num**2 - val_r2),
        -omega0_num * y[0] + gamma2_num * y[1] * (v0_num**2 - val_r2),
    ]

t_eval = np.linspace(0, 8.0, 400)
# Inside trajectory (r0 = 0.5)
sol_rk_in = integrate.solve_ivp(f_osc, (0, 8.0), [0.5, 0.0], t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_in = integrate.solve_ivp(f_osc, (0, 8.0), [0.5, 0.0], t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_in = float(np.max(np.abs(sol_rk_in.y - sol_rad_in.y)))
c.check("dual_ode_inside_agreement", bool(diff_in < 1e-7), f"diff_in = {diff_in:.2e}")

r_final_in = float(np.mean(np.sqrt(sol_rk_in.y[0, -50:] ** 2 + sol_rk_in.y[1, -50:] ** 2)))
c.check("inside_converges_to_v0", bool(abs(r_final_in - v0_num) < 1e-4), f"r_final_in = {r_final_in:.4f}")

# Outside trajectory (r0 = 4.0)
sol_rk_out = integrate.solve_ivp(f_osc, (0, 8.0), [0.0, 4.0], t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad_out = integrate.solve_ivp(f_osc, (0, 8.0), [0.0, 4.0], t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_out = float(np.max(np.abs(sol_rk_out.y - sol_rad_out.y)))
c.check("dual_ode_outside_agreement", bool(diff_out < 1e-7), f"diff_out = {diff_out:.2e}")

r_final_out = float(np.mean(np.sqrt(sol_rk_out.y[0, -50:] ** 2 + sol_rk_out.y[1, -50:] ** 2)))
c.check("outside_converges_to_v0", bool(abs(r_final_out - v0_num) < 1e-4), f"r_final_out = {r_final_out:.4f}")

# 4. Matched gamma analytical closed-form verification
gamma_m = 2.0
def f_matched(t, y):
    val_r2 = y[0] ** 2 + y[1] ** 2
    return [
        omega0_num * y[1] + gamma_m * y[0] * (v0_num**2 - val_r2),
        -omega0_num * y[0] + gamma_m * y[1] * (v0_num**2 - val_r2),
    ]

sol_m = integrate.solve_ivp(f_matched, (0, 3.0), [0.8, 0.0], t_eval=np.linspace(0, 3.0, 100), method="RK45", rtol=1e-10, atol=1e-12)
r_m_num = np.sqrt(sol_m.y[0] ** 2 + sol_m.y[1] ** 2)
r2_exact = (v0_num**2) / (1.0 + (v0_num**2 / 0.8**2 - 1.0) * np.exp(-2 * gamma_m * v0_num**2 * sol_m.t))
diff_exact = float(np.max(np.abs(r_m_num - np.sqrt(r2_exact))))
c.check("matched_gamma_analytical_solution", bool(diff_exact < 1e-5), f"diff_exact = {diff_exact:.2e}")

# 5. Negative controls
# Linear oscillator
def f_lin(t, y):
    return [omega0_num * y[1], -omega0_num * y[0]]

sol_lin = integrate.solve_ivp(f_lin, (0, 5.0), [1.0, 0.0], method="RK45", rtol=1e-10, atol=1e-12)
r_lin_final = float(np.sqrt(sol_lin.y[0, -1] ** 2 + sol_lin.y[1, -1] ** 2))
c.check("negative_control_linear_no_attraction", bool(abs(r_lin_final - 1.0) < 1e-8 and abs(r_lin_final - v0_num) > 0.5), f"r_lin = {r_lin_final:.4f}")

# Origin Jacobian instability
J0 = np.array([[gamma1_num * v0_num**2, omega0_num], [-omega0_num, gamma2_num * v0_num**2]])
evals_0 = np.linalg.eigvals(J0)
c.check("negative_control_origin_unstable", bool(np.all(np.real(evals_0) > 0)), f"origin_evals_real = {np.real(evals_0)}")

# Re-check (2026-11-18): origin is a focus only if |g1-g2| v0^2 < 2 w0, otherwise a node.
J_sym = sp.Matrix([dv1, dv2]).jacobian([v1, v2]).subs({v1: 0, v2: 0})
lam = sp.symbols("lam")
cp = sp.Poly(J_sym.charpoly(lam).as_expr(), lam)
a1, a0 = cp.all_coeffs()[1], cp.all_coeffs()[2]
disc = sp.expand(a1**2 - 4 * a0)
c.check("origin_jacobian_discriminant",
        bool(sp.expand(disc - ((gamma1 - gamma2) ** 2 * v0**4 - 4 * omega0**2)) == 0),
        f"discriminant = {sp.factor(disc)}")
v0p = sp.symbols("v0p", positive=True)  # problem statement: v0 > 0
c.check("origin_trace_det_positive", bool((-a1).subs(v0, v0p).is_positive and a0.subs(v0, v0p).is_positive),
        f"trace = {-a1}, det = {a0}")
# Node case: g1 = 3, g2 = 0.1, v0 = 1, w0 = 1 gives |g1-g2| v0^2 = 2.9 > 2 w0 = 2
J_node = np.array(J_sym.subs({gamma1: 3.0, gamma2: 0.1, v0: 1.0, omega0: 1.0}).tolist(), dtype=float)
ev_node = np.linalg.eigvals(J_node)
c.check("origin_node_case_real_eigs", bool(np.all(np.abs(np.imag(ev_node)) < 1e-12) and np.all(np.real(ev_node) > 0)),
        f"eigs = {ev_node}")
# Focus case for the main test values: |1.5-2.5|*4 = 4 < 10
c.check("origin_focus_case_complex_eigs", bool(np.all(np.abs(np.imag(evals_0)) > 0)), f"eigs = {evals_0}")

c.finish()
