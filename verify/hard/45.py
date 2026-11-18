"""Verification for Hard 45:
Teorell compartment model observability, observer synthesis, and pulse simulation.
"""

import pathlib
import sys

import numpy as np
from scipy import integrate, linalg
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.45.hard")

# 1. Parameter values and Full State Matrices
k1_v, k2_v, k3_v, k4_v, k5_v = 0.02, 0.1, 0.05, 0.005, 0.005
A_full = np.array([
    [-k1_v, 0.0, 0.0, 0.0, 0.0],
    [k1_v, -k2_v - k4_v, 0.0, k3_v, 0.0],
    [0.0, k4_v, 0.0, 0.0, 0.0],
    [0.0, k2_v, 0.0, -k3_v - k5_v, 0.0],
    [0.0, 0.0, 0.0, k5_v, 0.0],
])
B_full = np.array([[1.0], [0.0], [0.0], [0.0], [0.0]])
C_full = np.array([[0.0, 1.0, 0.0, 0.0, 0.0]])

# Observability matrix of the full 5-state system
Wo_full = np.zeros((5, 5))
CA_k = C_full.copy()
for i in range(5):
    Wo_full[i, :] = CA_k
    CA_k = CA_k @ A_full

rank_Wo = np.linalg.matrix_rank(Wo_full)
c.check("full_system_observability_rank", bool(rank_Wo == 3), f"rank(Wo) = {rank_Wo} < 5")

# Columns 2 (index 2: compartment 3) and 4 (index 4: compartment 5) are identically zero
col3_zero = bool(np.all(np.abs(Wo_full[:, 2]) < 1e-15))
col5_zero = bool(np.all(np.abs(Wo_full[:, 4]) < 1e-15))
c.check("compartment_3_unobservable", col3_zero, "Column 3 of Wo is identically zero")
c.check("compartment_5_unobservable", col5_zero, "Column 5 of Wo is identically zero")

# 2. Observable Subsystem (Compartments 1, 2, 4)
# States: z = [x1, x2, x4]^T
A_obs = np.array([
    [-k1_v, 0.0, 0.0],
    [k1_v, -k2_v - k4_v, k3_v],
    [0.0, k2_v, -k3_v - k5_v],
])
B_obs = np.array([[1.0], [0.0], [0.0]])
C_obs = np.array([[0.0, 1.0, 0.0]])

Wo_obs = np.vstack([C_obs, C_obs @ A_obs, C_obs @ A_obs @ A_obs])
rank_obs = np.linalg.matrix_rank(Wo_obs)
c.check("observable_subsystem_full_rank", bool(rank_obs == 3), f"rank(Wo_obs) = {rank_obs} == 3")

# 3. Exact Rational Observer Gain Synthesis
s, l1, l2, l3 = sp.symbols("s l1 l2 l3")
A_obs_sym = sp.Matrix([
    [-sp.Rational(2, 100), 0, 0],
    [sp.Rational(2, 100), -sp.Rational(105, 1000), sp.Rational(5, 100)],
    [0, sp.Rational(1, 10), -sp.Rational(55, 1000)],
])
C_obs_sym = sp.Matrix([[0, 1, 0]])
L_sym = sp.Matrix([[l1], [l2], [l3]])
A_err_sym = A_obs_sym - L_sym * C_obs_sym

char_poly_obs = sp.Poly((s * sp.eye(3) - A_err_sym).det(), s)
des_poly_obs = sp.Poly(
    (s + sp.Rational(3, 100)) * (s + sp.Rational(5, 100)) * (s + sp.Rational(1, 10)), s
)
eqs = [
    sp.Eq(c1, c2)
    for c1, c2 in zip(char_poly_obs.all_coeffs()[1:], des_poly_obs.all_coeffs()[1:], strict=False)
]
sol_L = sp.solve(eqs, [l1, l2, l3])

expected_L = {
    l1: sp.Rational(6, 175),
    l2: sp.Rational(0, 1),
    l3: sp.Rational(271, 2800),
}
c.check("exact_rational_observer_gain", bool(sol_L == expected_L), f"sol_L = {sol_L}")

# Numerical pole placement check
L_num = np.array([[float(sol_L[l1])], [float(sol_L[l2])], [float(sol_L[l3])]])
A_err_num = A_obs - L_num @ C_obs
evals_err = linalg.eigvals(A_err_num)
expected_evals = np.array([-0.03, -0.05, -0.10])
diff_evals = float(np.max(np.abs(np.sort(evals_err) - np.sort(expected_evals))))
c.check("observer_closed_loop_eigenvalues", bool(diff_evals < 1e-12), f"diff_evals = {diff_evals:.2e}")

# 4. Dual ODE Simulation: Pulse Injection Input u(t) = 1 for 0 <= t < 10, else 0
# Coupled system: 5 plant states + 3 observer states = 8 state variables
# Piece 1: 0 <= t <= 10 (u = 1.0)
def f_pulse(t_val, state_vec):
    x = state_vec[0:5]
    x_hat = state_vec[5:8]
    y_val = x[1]
    dxdt = A_full @ x + B_full.flatten()
    dxhatdt = A_obs @ x_hat + B_obs.flatten() + (L_num * (y_val - x_hat[1])).flatten()
    return np.concatenate([dxdt, dxhatdt])

# Piece 2: 10 <= t <= 300 (u = 0.0)
def f_free(t_val, state_vec):
    x = state_vec[0:5]
    x_hat = state_vec[5:8]
    y_val = x[1]
    dxdt = A_full @ x
    dxhatdt = A_obs @ x_hat + (L_num * (y_val - x_hat[1])).flatten()
    return np.concatenate([dxdt, dxhatdt])

state0 = np.zeros(8)
t1 = np.linspace(0.0, 10.0, 50)
t2 = np.linspace(10.0, 300.0, 250)

sol_rk1 = integrate.solve_ivp(f_pulse, (0, 10.0), state0, t_eval=t1, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad1 = integrate.solve_ivp(f_pulse, (0, 10.0), state0, t_eval=t1, method="Radau", rtol=1e-10, atol=1e-12)

sol_rk2 = integrate.solve_ivp(f_free, (10.0, 300.0), sol_rk1.y[:, -1], t_eval=t2, method="RK45", rtol=1e-10, atol=1e-12)
sol_rad2 = integrate.solve_ivp(f_free, (10.0, 300.0), sol_rad1.y[:, -1], t_eval=t2, method="Radau", rtol=1e-10, atol=1e-12)

diff_ode1 = float(np.max(np.abs(sol_rk1.y - sol_rad1.y)))
diff_ode2 = float(np.max(np.abs(sol_rk2.y - sol_rad2.y)))
diff_ode = max(diff_ode1, diff_ode2)
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"diff_ode = {diff_ode:.2e}")

# Perfect tracking from zero initial conditions
diff_est1 = float(np.max(np.abs(sol_rk1.y[[0, 1, 3], :] - sol_rk1.y[5:8, :])))
diff_est2 = float(np.max(np.abs(sol_rk2.y[[0, 1, 3], :] - sol_rk2.y[5:8, :])))
diff_est = max(diff_est1, diff_est2)
c.check("zero_initial_state_tracking", bool(diff_est < 1e-12), f"diff_est = {diff_est:.2e}")

# 5. Robustness Test: Estimator convergence from nonzero initial estimation error
state0_err = np.zeros(8)
state0_err[5:8] = np.array([0.5, 0.5, 0.5])  # observer starts with error

sol_err1 = integrate.solve_ivp(f_pulse, (0, 10.0), state0_err, method="RK45", rtol=1e-10, atol=1e-12)
sol_err2 = integrate.solve_ivp(f_free, (10.0, 300.0), sol_err1.y[:, -1], method="RK45", rtol=1e-10, atol=1e-12)
err_final = sol_err2.y[[0, 1, 3], -1] - sol_err2.y[5:8, -1]
norm_err_final = float(np.linalg.norm(err_final))
c.check("nonzero_initial_error_convergence", bool(norm_err_final < 1e-4), f"norm_err(300) = {norm_err_final:.2e}")

# 6. Negative Control: Compartment 5 is strictly unobservable (PBH test at lambda = 0)
# Column 5 of sI - A at s = 0 is identically zero, and C has 0 in column 5
PBH_mat_0 = np.vstack([0.0 * np.eye(5) - A_full, C_full])
rank_PBH_0 = np.linalg.matrix_rank(PBH_mat_0)
c.check("negative_control_compartment_5_unobservable", bool(rank_PBH_0 < 5), f"rank(PBH at 0) = {rank_PBH_0} < 5")

# 7. Re-check (2026-11-18): displayed error characteristic polynomial, built from the
# symbolic k_i of the problem statement and then substituted
k1s, k2s, k3s, k4s, k5s = sp.symbols("k1 k2 k3 k4 k5")
A_obs_k = sp.Matrix([[-k1s, 0, 0], [k1s, -k2s - k4s, k3s], [0, k2s, -k3s - k5s]])
k_subs = {k1s: sp.Rational(2, 100), k2s: sp.Rational(1, 10), k3s: sp.Rational(5, 100),
          k4s: sp.Rational(5, 1000), k5s: sp.Rational(5, 1000)}
poly_k = sp.Poly(sp.expand((s * sp.eye(3) - (A_obs_k - L_sym * C_obs_sym)).det().subs(k_subs)), s)
claimed_poly = sp.Poly(
    s**3 + (sp.Rational(18, 100) + l2) * s**2
    + (sp.Rational(3975, 10**6) + sp.Rational(2, 100) * l1 + sp.Rational(75, 1000) * l2 + sp.Rational(5, 100) * l3) * s
    + (sp.Rational(155, 10**7) + sp.Rational(11, 10000) * l1 + sp.Rational(11, 10000) * l2 + sp.Rational(1, 1000) * l3),
    s,
)
c.check("recheck_error_char_poly", bool(sp.expand(poly_k.as_expr() - claimed_poly.as_expr()) == 0),
        f"char poly = {poly_k.as_expr()}")

# 8. Re-check: pulse-response numbers (dense, high-accuracy simulation of the plant from the problem data)
def f_plant(t_val, x):
    return A_full @ x + B_full.flatten() * (1.0 if t_val < 10.0 else 0.0)

sp1 = integrate.solve_ivp(f_plant, (0, 10.0), np.zeros(5), method="Radau", rtol=1e-11, atol=1e-13)
sp2 = integrate.solve_ivp(f_plant, (10.0, 300.0), sp1.y[:, -1], method="Radau", rtol=1e-11, atol=1e-13,
                          dense_output=True)
t_dense = np.linspace(10.0, 300.0, 29001)
Y_dense = sp2.sol(t_dense)
i_max = int(np.argmax(Y_dense[1]))
x2_peak, t_peak = float(Y_dense[1, i_max]), float(t_dense[i_max])
c.check("recheck_x2_peak", bool(abs(x2_peak - 2.28) < 0.01 and abs(t_peak - 81) < 1.0),
        f"x2 max = {x2_peak:.4f} at t = {t_peak:.2f}")
x300 = Y_dense[:, -1]
claimed_x300 = np.array([0.027, 1.007, 2.53, 2.007, 4.42])
c.check("recheck_state_at_300", bool(np.all(np.abs(x300 - claimed_x300) < 0.01)),
        f"x(300) = {np.array2string(x300, precision=4)}")
eigs_obs = np.sort(np.linalg.eigvals(A_obs).real)
c.check("recheck_observable_eigs", bool(np.allclose(eigs_obs, [-0.155, -0.02, -0.005], atol=1e-12)),
        f"eig(A_obs) = {eigs_obs}")
dense_err = integrate.solve_ivp(f_free, (10.0, 300.0), sol_err1.y[:, -1], method="Radau", rtol=1e-11,
                                atol=1e-14, dense_output=True)
e_norm = np.linalg.norm(dense_err.sol(t_dense)[[0, 1, 3], :] - dense_err.sol(t_dense)[5:8, :], axis=0)
t_below = float(t_dense[np.where(e_norm > 1e-4)[0].max() + 1])
c.check("recheck_error_below_1e-4_time", bool(abs(t_below - 268) < 1.5 and abs(e_norm[-1] - 3.9e-5) < 0.1e-5),
        f"error < 1e-4 from t = {t_below:.2f}; error(300) = {e_norm[-1]:.3e}")

c.finish()
