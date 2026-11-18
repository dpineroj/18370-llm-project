"""Verification for Hard 43:
Motor-drive state feedback design, pole placement, and step response simulation.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.43.hard")

# 1. System Matrices and Open-Loop Poles
A = np.array([
    [0.0, 0.0, 1.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [-0.9, 0.9, -0.09, 0.09],
    [0.1, -0.1, 0.01, -0.01],
])
B = np.array([[0.0], [0.0], [0.9], [0.0]])
E = np.array([[0.0], [0.0], [0.0], [0.1]])
C = np.array([[0.0, 1.0, 0.0, 0.0]])

ol_evals = linalg.eigvals(A)
# Sort by real part
ol_evals_sorted = sorted(ol_evals, key=lambda z: z.real)

# Two eigenvalues approximately 0
zeros_ol = [ev for ev in ol_evals if abs(ev) < 1e-4]
c.check("open_loop_double_zero", bool(len(zeros_ol) == 2), f"zeros count = {len(zeros_ol)}")

# Complex conjugate pair
complex_ol = [ev for ev in ol_evals if abs(ev) > 0.1]
c.check("open_loop_complex_pair_count", bool(len(complex_ol) == 2), f"complex evals = {complex_ol}")
real_part_ol = float(np.real(complex_ol[0]))
imag_part_ol = float(abs(np.imag(complex_ol[0])))
c.check("open_loop_real_part", bool(np.isclose(real_part_ol, -0.05, atol=1e-4)), f"real_part = {real_part_ol:.4f}")
c.check("open_loop_imag_part", bool(np.isclose(imag_part_ol, 0.99875, atol=1e-4)), f"imag_part = {imag_part_ol:.5f}")

# 2. Symbolic Pole Placement
s = sp.symbols("s")
k1, k2, k3, k4 = sp.symbols("k1 k2 k3 k4", real=True)
A_sym = sp.Matrix([
    [0, 0, 1, 0],
    [0, 0, 0, 1],
    [-sp.Rational(9, 10), sp.Rational(9, 10), -sp.Rational(9, 100), sp.Rational(9, 100)],
    [sp.Rational(1, 10), -sp.Rational(1, 10), sp.Rational(1, 100), -sp.Rational(1, 100)],
])
B_sym = sp.Matrix([[0], [0], [sp.Rational(9, 10)], [0]])
C_sym = sp.Matrix([[0, 1, 0, 0]])
K_sym = sp.Matrix([[k1, k2, k3, k4]])

A_cl_sym = A_sym - B_sym @ K_sym
char_poly_sym = sp.Poly((s * sp.eye(4) - A_cl_sym).det(), s)

# Desired polynomial: (s+2)(s+1)(s^2 + 2s + 2) = s^4 + 5s^3 + 10s^2 + 10s + 4
des_poly_sym = sp.Poly(s**4 + 5 * s**3 + 10 * s**2 + 10 * s + 4, s)
eqs = [sp.Eq(c1, c2) for c1, c2 in zip(char_poly_sym.all_coeffs()[1:], des_poly_sym.all_coeffs()[1:], strict=False)]
sol_K = sp.solve(eqs, [k1, k2, k3, k4])

expected_K = {
    k1: sp.Rational(134, 15),
    k2: sp.Rational(1598, 45),
    k3: sp.Rational(49, 9),
    k4: sp.Rational(911, 9),
}
c.check("exact_rational_gain_K", bool(sol_K == expected_K), f"sol_K = {sol_K}")

# Reference gain kr for unit steady-state tracking
K_exact_mat = sp.Matrix([[sol_K[k1], sol_K[k2], sol_K[k3], sol_K[k4]]])
A_cl_exact = A_sym - B_sym @ K_exact_mat
dc_gain_sym = (C_sym @ A_cl_exact.inv() @ B_sym)[0, 0]
kr_sym = sp.simplify(-1 / dc_gain_sym)
expected_kr = sp.Rational(400, 9)
c.check("exact_rational_reference_gain", bool(kr_sym == expected_kr), f"kr = {kr_sym}")

# 3. Numerical Gain Verification
K_num = np.array([[float(sol_K[k1]), float(sol_K[k2]), float(sol_K[k3]), float(sol_K[k4])]])
kr_num = float(kr_sym)
A_cl_num = A - B @ K_num
cl_evals = linalg.eigvals(A_cl_num)
expected_poles = np.array([-2.0, -1.0, -1.0 + 1.0j, -1.0 - 1.0j])
cl_sorted = sorted(cl_evals, key=lambda z: (round(float(z.real), 6), round(float(z.imag), 6)))
exp_sorted = sorted(expected_poles, key=lambda z: (round(float(z.real), 6), round(float(z.imag), 6)))
diff_poles = float(np.max(np.abs(np.array(cl_sorted) - np.array(exp_sorted))))
c.check("numerical_closed_loop_poles", bool(diff_poles < 1e-8), f"diff_poles = {diff_poles:.2e}")

# 4. Dual ODE Simulation
# r(t) = 1.0 for t >= 0
# Td(t) = 1.0 for t >= 10.0
def f_motor(t_val, x_val):
    r_val = 1.0
    Td_val = 1.0 if t_val >= 10.0 else 0.0
    u_val = float(- (K_num @ x_val)[0] + kr_num * r_val)
    dxdt = A @ x_val + (B * u_val).flatten() + (E * Td_val).flatten()
    return dxdt

x0 = np.zeros(4)
t_eval = np.linspace(0.0, 30.0, 600)
sol_rk = integrate.solve_ivp(f_motor, (0, 30.0), x0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_motor, (0, 30.0), x0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Unit tracking before disturbance: y(9.9) ~ 1.0
y_traj = (C @ sol_rk.y).flatten()
idx_pre_dist = np.where(t_eval <= 9.9)[0][-1]
y_pre_dist = float(y_traj[idx_pre_dist])
c.check("pre_disturbance_unit_tracking", bool(abs(y_pre_dist - 1.0) < 1e-3), f"y(9.9) = {y_pre_dist:.4f}")

# Steady-state post disturbance:
# x_ss = - (A - B K)^{-1} (B kr r + E Td)
x_ss_theory = - linalg.inv(A_cl_num) @ (B * kr_num * 1.0 + E * 1.0)
y_ss_theory = float((C @ x_ss_theory)[0, 0])
y_final = float(y_traj[-1])
diff_y_ss = abs(y_final - y_ss_theory)
c.check("post_disturbance_steady_state_match", bool(diff_y_ss < 1e-4), f"y_final = {y_final:.4f}, theory = {y_ss_theory:.4f}")

# Re-check (2026-11-18): exact disturbance offset and timing claims of the Final Answer
_R = sp.Rational
_A = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-_R(9, 10), _R(9, 10), -_R(9, 100), _R(9, 100)],
                [_R(1, 10), -_R(1, 10), _R(1, 100), -_R(1, 100)]])
_B = sp.Matrix([0, 0, _R(9, 10), 0])
_E = sp.Matrix([0, 0, 0, _R(1, 10)])
_C = sp.Matrix([[0, 1, 0, 0]])
_K = sp.Matrix([[_R(134, 15), _R(1598, 45), _R(49, 9), _R(911, 9)]])
_off = (-_C * (_A - _B * _K).inv() * _E)[0, 0]
c.check("exact_disturbance_offset_447/2000", bool(_off == _R(447, 2000)), f"offset = {_off}")
c.check("y_ss_matches_exact_2447/2000", bool(abs(y_ss_theory - 2447 / 2000) < 1e-12), f"y_ss = {y_ss_theory}")
_tf = np.linspace(0.0, 10.0, 100001)
_sol = integrate.solve_ivp(f_motor, (0, 10.0), x0, t_eval=_tf, method="Radau", rtol=1e-11, atol=1e-13)
_y = (C @ _sol.y).flatten()
_t50 = float(_tf[np.argmax(_y >= 0.5)])
c.check("half_rise_time_2.27", bool(abs(_t50 - 2.27) < 0.01), f"t50 = {_t50:.4f}")
c.check("no_overshoot_before_disturbance", bool(_y.max() < 1.0), f"max y = {_y.max():.6f}")

# 5. Negative Control: Open-Loop System Is Unstable
sol_ol = integrate.solve_ivp(
    lambda t_v, s: A @ s + (B * 1.0).flatten(), (0, 30.0), x0, method="RK45", rtol=1e-10, atol=1e-12
)
y_ol_final = float(sol_ol.y[1, -1])
c.check("negative_control_open_loop_unbounded", bool(abs(y_ol_final) > 20.0), f"y_ol(30) = {y_ol_final:.2f} (unbounded)")

c.finish()
