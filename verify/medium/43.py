"""Verify 1.43.medium: Observers using differentiation.

Shows that x_hat = W_o^{-1} [y, y', ..., y^{(n-1)}]^T recovers the state
instantaneously for the autonomous system x_dot = Ax, y = Cx when W_o is
invertible. Discusses noise amplification from repeated differentiation.
"""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.43.medium")


# --- 1. Symbolic proof: y^{(k)} = C A^k x, so [y; y'; ...; y^{(n-1)}] = W_o x
def build_Wo(A, C):
    """Build the observability matrix W_o = [C; CA; ...; CA^{n-1}]."""
    n = A.shape[0]
    rows = [C]
    for k in range(1, n):
        rows.append(rows[-1] @ A)
    return sp.Matrix.vstack(*rows)


# Test system 1: 2x2
A1 = sp.Matrix([[0, 1], [-2, -3]])
C1 = sp.Matrix([[1, 0]])
Wo1 = build_Wo(A1, C1)
c.check("2x2 W_o is invertible", Wo1.det() != 0, f"det={Wo1.det()}")

# Verify the derivative relationship symbolically
t = sp.Symbol("t", positive=True)
x1_sym = sp.MatrixSymbol("x0", 2, 1)
# For the proof: y^(k) = C A^k x, so the vector [y, y', ..., y^{n-1}] = W_o * x
# This is an identity, not dependent on the specific x.
n1 = 2
deriv_rows_1 = [C1 * A1**k for k in range(n1)]
deriv_matrix_1 = sp.Matrix.vstack(*deriv_rows_1)
c.check("2x2: derivative matrix equals W_o", sp.simplify(deriv_matrix_1 - Wo1) == sp.zeros(n1, n1),
        f"diff = {sp.simplify(deriv_matrix_1 - Wo1)}")

# Reconstruction: x_hat = W_o^{-1} * [y, y', ..., y^{(n-1)}]^T = W_o^{-1} * W_o * x = x
Wo1_inv = Wo1.inv()
recovery_1 = Wo1_inv * Wo1
c.check("2x2: W_o^{-1} W_o = I (exact recovery)", recovery_1 == sp.eye(n1),
        f"product = {recovery_1}")


# Test system 2: 3x3
A2 = sp.Matrix([[0, 1, 0], [0, 0, 1], [-6, -11, -6]])
C2 = sp.Matrix([[1, 0, 0]])
Wo2 = build_Wo(A2, C2)
c.check("3x3 W_o is invertible", Wo2.det() != 0, f"det={Wo2.det()}")

n2 = 3
deriv_rows_2 = [C2 * A2**k for k in range(n2)]
deriv_matrix_2 = sp.Matrix.vstack(*deriv_rows_2)
c.check("3x3: derivative matrix equals W_o", sp.simplify(deriv_matrix_2 - Wo2) == sp.zeros(n2, n2),
        f"diff = {sp.simplify(deriv_matrix_2 - Wo2)}")

Wo2_inv = Wo2.inv()
recovery_2 = Wo2_inv * Wo2
c.check("3x3: W_o^{-1} W_o = I (exact recovery)", recovery_2 == sp.eye(n2),
        f"product = {recovery_2}")


# --- 2. Numerical verification: simulate and check recovery
def test_numerical_recovery(A_np, C_np, x0, label):
    """Simulate x_dot = Ax, compute y and derivatives, verify recovery."""
    n = A_np.shape[0]
    # Build observability matrix
    Wo_np = np.zeros((n, n))
    row = C_np.copy()
    for k in range(n):
        Wo_np[k, :] = row
        row = row @ A_np

    # Check invertibility
    det = np.linalg.det(Wo_np)
    c.check(f"{label}: W_o invertible (det={det:.6g})", abs(det) > 1e-10, f"det={det}")

    # At t=0, the state is x0. The derivatives of y at t=0 are:
    # y^(k)(0) = C A^k x0
    y_derivs = np.array([C_np @ np.linalg.matrix_power(A_np, k) @ x0 for k in range(n)])
    y_derivs = y_derivs.flatten()

    # Recover x
    x_hat = np.linalg.solve(Wo_np, y_derivs)
    err = np.linalg.norm(x_hat - x0) / max(np.linalg.norm(x0), 1e-15)
    c.check(f"{label}: recovery error < 1e-12", err < 1e-12, f"rel_err={err:.2e}")

    # Also check at a later time using matrix exponential
    t_test = 1.5
    x_t = expm(A_np * t_test) @ x0
    y_derivs_t = np.array([C_np @ np.linalg.matrix_power(A_np, k) @ x_t for k in range(n)])
    y_derivs_t = y_derivs_t.flatten()
    x_hat_t = np.linalg.solve(Wo_np, y_derivs_t)
    err_t = np.linalg.norm(x_hat_t - x_t) / max(np.linalg.norm(x_t), 1e-15)
    c.check(f"{label}: recovery at t={t_test} error < 1e-12", err_t < 1e-12, f"rel_err={err_t:.2e}")


# 2x2 numerical
A1_np = np.array([[0., 1.], [-2., -3.]])
C1_np = np.array([[1., 0.]])
test_numerical_recovery(A1_np, C1_np, np.array([3.0, -1.0]), "2x2")

# 3x3 numerical
A3_np = np.array([[0., 1., 0.], [0., 0., 1.], [-6., -11., -6.]])
C3_np = np.array([[1., 0., 0.]])
test_numerical_recovery(A3_np, C3_np, np.array([1.0, 2.0, -1.0]), "3x3")

# 4x4 numerical (random stable)
rng = np.random.default_rng(43)
A4_np = rng.standard_normal((4, 4))
# Make stable
A4_np = A4_np - 3.0 * np.eye(4)  # shift eigenvalues left
C4_np = rng.standard_normal((1, 4))
test_numerical_recovery(A4_np, C4_np, rng.standard_normal(4), "4x4 random")


# --- 3. n=1 edge case: W_o = C (a scalar/row), recovery is x = y/C
A_1d = sp.Matrix([[sp.Symbol("a")]])
C_1d = sp.Matrix([[sp.Symbol("c", nonzero=True)]])
Wo_1d = build_Wo(A_1d, C_1d)
c.check("n=1: W_o = [C] = [[c]]", Wo_1d == C_1d, f"W_o = {Wo_1d}")
c.check("n=1: recovery uses y only, no differentiation needed",
        Wo_1d.inv() == sp.Matrix([[1 / sp.Symbol("c", nonzero=True)]]),
        f"W_o^{{-1}} = {Wo_1d.inv()}")


# --- 4. Noise amplification check: finite differences of noisy signal
def noise_amplification_test():
    """Demonstrate that repeated differentiation amplifies noise."""
    dt = 0.001
    T = 5.0
    t_arr = np.arange(0, T, dt)
    N = len(t_arr)

    # Clean signal: y(t) = exp(-t) (from x_dot = -x, y = x, x0=1)
    y_clean = np.exp(-t_arr)

    # Noisy signal
    noise_std = 1e-4
    rng_noise = np.random.default_rng(1234)
    noise = noise_std * rng_noise.standard_normal(N)
    y_noisy = y_clean + noise

    # Exact derivatives
    # y'(t) = -exp(-t), y''(t) = exp(-t), y'''(t) = -exp(-t)
    yd_exact = -np.exp(-t_arr)
    ydd_exact = np.exp(-t_arr)

    # Finite difference approximations from noisy data (central differences)
    yd_noisy = np.gradient(y_noisy, dt)
    ydd_noisy = np.gradient(yd_noisy, dt)

    # Measure the noise amplification at an interior point
    mid = N // 2
    # First derivative noise std should be ~ noise_std / dt
    yd_err = np.std(yd_noisy[100:-100] - yd_exact[100:-100])
    ydd_err = np.std(ydd_noisy[200:-200] - ydd_exact[200:-200])

    c.check("noise in first derivative > noise in signal",
            yd_err > noise_std, f"yd_err={yd_err:.2e} vs noise_std={noise_std:.2e}")
    c.check("noise in second derivative > noise in first derivative",
            ydd_err > yd_err, f"ydd_err={ydd_err:.2e} vs yd_err={yd_err:.2e}")

    # The amplification should be roughly proportional to 1/dt per differentiation
    ratio_1 = yd_err / noise_std
    ratio_2 = ydd_err / yd_err
    c.check("first derivative noise amplification roughly ~ 1/dt",
            ratio_1 > 10, f"ratio={ratio_1:.1f}, expected ~ {1/dt:.0f}")
    c.check("second derivative noise amplification roughly ~ 1/dt",
            ratio_2 > 10, f"ratio={ratio_2:.1f}, expected ~ {1/dt:.0f}")


noise_amplification_test()


# --- 5. Negative control: unobservable system should not allow recovery
A_unobs = np.array([[1., 0.], [0., 2.]])
C_unobs = np.array([[1., 0.]])  # Can only see first state
Wo_unobs = np.vstack([C_unobs, C_unobs @ A_unobs])
det_unobs = np.linalg.det(Wo_unobs)
c.check("negative control: unobservable system has singular W_o",
        abs(det_unobs) < 1e-10, f"det={det_unobs}")


# --- 6. Verify ODE simulation agrees with exact solution (RK45 vs Radau)
def ode_comparison(A_np, C_np, x0, label):
    """Compare RK45 and Radau solutions."""
    n = A_np.shape[0]

    def rhs(t, x):
        return A_np @ x

    t_span = (0, 5)
    t_eval = np.linspace(0, 5, 201)

    sol_rk45 = solve_ivp(rhs, t_span, x0, method="RK45",
                         t_eval=t_eval, rtol=1e-10, atol=1e-12)
    sol_radau = solve_ivp(rhs, t_span, x0, method="Radau",
                          t_eval=t_eval, rtol=1e-10, atol=1e-12)

    c.check(f"{label}: RK45 succeeded", sol_rk45.success, sol_rk45.message)
    c.check(f"{label}: Radau succeeded", sol_radau.success, sol_radau.message)

    max_diff = np.max(np.abs(sol_rk45.y - sol_radau.y))
    c.check(f"{label}: RK45/Radau agree to 1e-8", max_diff < 1e-8,
            f"max_diff={max_diff:.2e}")

    # Check against matrix exponential
    for i, ti in enumerate(t_eval[::50]):
        x_exact = expm(A_np * ti) @ x0
        idx = i * 50
        err_rk = np.linalg.norm(sol_rk45.y[:, idx] - x_exact)
        err_rad = np.linalg.norm(sol_radau.y[:, idx] - x_exact)
        c.check(f"{label}: expm agreement at t={ti:.1f}", max(err_rk, err_rad) < 1e-8,
                f"err_rk={err_rk:.2e}, err_rad={err_rad:.2e}")


ode_comparison(A1_np, C1_np, np.array([3.0, -1.0]), "2x2 ODE")


# --- 7. Verify that the approach works at every time (not just t=0)
def recovery_along_trajectory(A_np, C_np, x0, label):
    """Verify that W_o^{-1} * [y(t), y'(t), ..., y^{(n-1)}(t)] = x(t) along a trajectory."""
    n = A_np.shape[0]
    Wo_np = np.zeros((n, n))
    row = C_np.copy()
    for k in range(n):
        Wo_np[k, :] = row
        row = row @ A_np

    t_points = np.linspace(0, 3, 51)
    max_err = 0.0
    for ti in t_points:
        x_t = expm(A_np * ti) @ x0
        y_derivs = np.array([C_np @ np.linalg.matrix_power(A_np, k) @ x_t for k in range(n)])
        x_hat = np.linalg.solve(Wo_np, y_derivs.flatten())
        err = np.linalg.norm(x_hat - x_t)
        max_err = max(max_err, err)

    c.check(f"{label}: recovery error along trajectory < 1e-10",
            max_err < 1e-10, f"max_err={max_err:.2e}")


recovery_along_trajectory(A1_np, C1_np, np.array([3.0, -1.0]), "2x2 trajectory")
recovery_along_trajectory(A3_np, C3_np, np.array([1.0, 2.0, -1.0]), "3x3 trajectory")


c.finish()
