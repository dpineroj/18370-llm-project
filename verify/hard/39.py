"""Verification for Hard 39:
Rear-steered bicycle reachability, critical velocity, and pole-zero cancellation.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.39.hard")

# 1. Symbolic Derivation of State Matrices
g, h, b, a, v0 = sp.symbols("g h b a v0", positive=True)

# State: x = [phi, dphi/dt, delta]^T, input u = ddelta/dt
A_sym = sp.Matrix([
    [0, 1, 0],
    [g / h, 0, v0**2 / (b * h)],
    [0, 0, 0],
])

B_sym = sp.Matrix([
    [0],
    [- (a * v0) / (b * h)],
    [1],
])

# 2. Reachability Matrix and Determinant
AB = A_sym @ B_sym
A2B = A_sym @ AB
Wr = sp.Matrix.hstack(B_sym, AB, A2B)

det_Wr = sp.simplify(Wr.det())
expected_det = (v0**2 / (b**2 * h**2)) * ((g * a**2) / h - v0**2)
c.check("symbolic_reachability_determinant", bool(sp.simplify(det_Wr - expected_det) == 0), f"det(Wr) = {det_Wr}")

# Critical velocity: v0_crit = a * sqrt(g/h)
v0_crit = a * sp.sqrt(g / h)
det_at_crit = sp.simplify(det_Wr.subs(v0, v0_crit))
c.check("det_zero_at_critical_velocity", bool(det_at_crit == 0), "det(Wr) = 0 at v0 = a*sqrt(g/h)")

# 3. Transfer Function and Pole-Zero Cancellation
s = sp.symbols("s")
# Transfer function from delta to phi: (s^2 - g/h)*Phi(s) = (v0^2/(bh) - a*v0*s/(bh))*Delta(s)
num_P = (v0**2 / (b * h)) - (a * v0 * s / (b * h))
den_P = s**2 - g / h

zero_P = sp.solve(num_P, s)[0]
expected_zero = v0 / a
c.check("transfer_function_zero", bool(sp.simplify(zero_P - expected_zero) == 0), f"zero = {zero_P}")

# At critical velocity, zero matches unstable pole sqrt(g/h)
zero_at_crit = sp.simplify(zero_P.subs(v0, v0_crit))
unstable_pole = sp.sqrt(g / h)
c.check("unstable_pole_zero_cancellation", bool(sp.simplify(zero_at_crit - unstable_pole) == 0), "Zero cancels unstable pole sqrt(g/h)")

# 4. Numerical Reachability across Velocities
params = {"g": 9.81, "h": 0.8, "b": 1.0, "a": 0.3}
# v_crit = 0.3 * sqrt(9.81 / 0.8) = 0.3 * 3.501785 = 1.0505 m/s
v_crit_num = params["a"] * np.sqrt(params["g"] / params["h"])

def get_Wr_rank(v_val):
    A_n = np.array([
        [0.0, 1.0, 0.0],
        [params["g"] / params["h"], 0.0, v_val**2 / (params["b"] * params["h"])],
        [0.0, 0.0, 0.0],
    ])
    B_n = np.array([[0.0], [- (params["a"] * v_val) / (params["b"] * params["h"])], [1.0]])
    Wr_n = np.hstack([B_n, A_n @ B_n, A_n @ A_n @ B_n])
    return np.linalg.matrix_rank(Wr_n, tol=1e-8), linalg.det(Wr_n)

# At non-critical speed: full rank 3
rank_normal, det_normal = get_Wr_rank(3.0)
c.check("normal_speed_reachable", bool(rank_normal == 3 and abs(det_normal) > 1e-4), f"v=3: rank={rank_normal}, det={det_normal:.4f}")

# At critical speed: rank deficient 2
rank_crit, det_crit = get_Wr_rank(v_crit_num)
c.check("critical_speed_unreachable", bool(rank_crit == 2 and np.isclose(det_crit, 0.0, atol=1e-8)), f"v=v_crit={v_crit_num:.4f}: rank={rank_crit}, det={det_crit:.2e}")

# 5. Dual ODE Simulation
# Stabilizing controller at normal speed v0 = 3.0 m/s
v0_sim = 3.0
A_sim = np.array([
    [0.0, 1.0, 0.0],
    [params["g"] / params["h"], 0.0, v0_sim**2 / (params["b"] * params["h"])],
    [0.0, 0.0, 0.0],
])
B_sim = np.array([[0.0], [- (params["a"] * v0_sim) / (params["b"] * params["h"])], [1.0]])
# LQR stabilization
Q_lqr = np.diag([10.0, 1.0, 1.0])
R_lqr = np.array([[1.0]])
P_lqr = linalg.solve_continuous_are(A_sim, B_sim, Q_lqr, R_lqr)
K_lqr = B_sim.T @ P_lqr

A_cl = A_sim - B_sim @ K_lqr

def f_bike(t_val, x_val):
    return A_cl @ x_val

x0_bike = [0.1, 0.0, 0.0]
t_eval = np.linspace(0, 5.0, 100)
sol_rk = integrate.solve_ivp(f_bike, (0, 5.0), x0_bike, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_bike, (0, 5.0), x0_bike, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)
diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Lean angle stabilized to 0
phi_final = float(abs(sol_rk.y[0, -1]))
c.check("normal_speed_stabilized", bool(phi_final < 1e-4), f"phi(5) = {phi_final:.2e} -> 0")

# 6. Negative Controls
# Zero velocity v0 = 0: rank is 1
rank_zero, _ = get_Wr_rank(0.0)
c.check("negative_control_zero_speed_rank_one", bool(rank_zero == 1), f"v0=0 rank = {rank_zero}")

# When a = 0 (mass over rear axle): critical velocity is 0, always reachable for v0 > 0
det_a_zero = sp.simplify(det_Wr.subs(a, 0))
c.check("negative_control_a_zero_always_reachable", bool(det_a_zero == - v0**4 / (b**2 * h**2)), f"det at a=0 is {det_a_zero} != 0")


c.check("negative critical speed also unreachable", sp.simplify(det_Wr.subs(v0, -v0_crit)) == 0)
c.check("negative critical speed hides stable pole", sp.simplify(zero_P.subs(v0, -v0_crit) + sp.sqrt(g/h)) == 0)

c.finish()
