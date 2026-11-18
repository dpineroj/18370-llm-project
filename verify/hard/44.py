"""Verification for Hard 44:
Bicycle tilt observability, effect of forward velocity, and distinction from reachability.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.44.hard")

# 1. Symbolic Derivation of State Matrices
r, q, t, s = sp.symbols("r q t s", real=True)
A_sym = sp.Matrix([[0, 1], [r, 0]])
B_sym = sp.Matrix([[q], [t]])
C_sym = sp.Matrix([[1, 0]])
D_sym = sp.Matrix([[0]])

# 2. Symbolic Observability Matrix
Wo_sym = sp.Matrix.vstack(C_sym, C_sym @ A_sym)
expected_Wo = sp.eye(2)
c.check("observability_matrix_identity", bool(Wo_sym == expected_Wo), f"Wo = {Wo_sym}")

det_Wo = Wo_sym.det()
c.check("observability_matrix_determinant", bool(det_Wo == 1), f"det(Wo) = {det_Wo}")
c.check("observability_rank_full", bool(Wo_sym.rank() == 2), "rank(Wo) = 2 identically")

# 3. Observability Independence of Forward Velocity v0
# Forward velocity enters only through q and t:
# q = D*v0/(J*b), t = m*v0^2*h/(J*b)
# Since Wo depends only on A and C, and A, C contain only r and constants:
c.check("Wo_independent_of_q_and_t", bool(not Wo_sym.has(q) and not Wo_sym.has(t)), "Wo has no dependence on velocity parameters q or t")

# 4. Loss of Reachability at Zero Velocity v0 = 0
Wr_sym = sp.Matrix.hstack(B_sym, A_sym @ B_sym)
det_Wr = sp.simplify(Wr_sym.det())
# det(Wr) = r*q^2 - t^2
c.check("reachability_determinant_formula", bool(det_Wr == r * q**2 - t**2), f"det(Wr) = {det_Wr}")

# At v0 = 0: q = 0, t = 0 => B = [0, 0]^T
Wr_zero_vel = Wr_sym.subs({q: 0, t: 0})
rank_Wr_zero = Wr_zero_vel.rank()
c.check("reachability_lost_at_zero_velocity", bool(rank_Wr_zero == 0), f"rank(Wr) at v0=0 is {rank_Wr_zero} < 2")

# 5. Dual ODE Simulation of Observer at v0 = 0
# Physical parameters
m, g, h, J = 80.0, 9.81, 1.0, 80.0
r_val = float(m * g * h / J)  # = 9.81
A_num = np.array([[0.0, 1.0], [r_val, 0.0]])
B_num = np.array([[0.0], [0.0]])  # v0 = 0 => stationary bicycle
C_num = np.array([[1.0, 0.0]])

# Design Luenberger observer for (A, C) placing observer poles at -6, -8
# char poly of A - L C: s^2 + (l1) s + (l2 - r)
# desired: (s + 6)(s + 8) = s^2 + 14s + 48
l1_val = 14.0
l2_val = 48.0 + r_val
L_num = np.array([[l1_val], [l2_val]])

evals_obs = linalg.eigvals(A_num - L_num @ C_num)
c.check("observer_poles_stable", bool(np.all(np.real(evals_obs) < -5.5)), f"obs evals = {evals_obs}")

# Simulate true state x and estimated state x_hat
# Plant: dx/dt = A x (unstable lean motion from x0 = [0.05, 0.0])
# Observer: dx_hat/dt = A x_hat + L (y - C x_hat) = (A - L C) x_hat + L y
# Error dynamics: de/dt = (A - L C) e
def f_bike_obs(t_val, z_val):
    x_val = z_val[0:2]
    x_hat = z_val[2:4]
    y_val = (C_num @ x_val)[0]
    dxdt = A_num @ x_val
    dxhatdt = A_num @ x_hat + (L_num * (y_val - (C_num @ x_hat)[0])).flatten()
    return np.concatenate([dxdt, dxhatdt])

z0 = np.array([0.01, 0.0, 0.0, 0.0])  # x_hat initially zero
t_eval = np.linspace(0.0, 1.5, 100)

sol_rk = integrate.solve_ivp(f_bike_obs, (0, 1.5), z0, t_eval=t_eval, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(f_bike_obs, (0, 1.5), z0, t_eval=t_eval, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Error convergence ||x_hat(3) - x(3)|| < 1e-4
err_final = float(np.linalg.norm(sol_rk.y[2:4, -1] - sol_rk.y[0:2, -1]))
c.check("observer_error_convergence_at_zero_vel", bool(err_final < 1e-4), f"err_final = {err_final:.2e}")

# 6. Negative Control: Unobservable Output C = [0, 0] Has Rank 0
Wo_unobs = sp.Matrix.vstack(sp.Matrix([[0, 0]]), sp.Matrix([[0, 0]]) @ A_sym)
c.check("negative_control_unobservable_rank_defect", bool(Wo_unobs.rank() == 0), "Unobservable measurement C=0 gives rank 0")

c.finish()
