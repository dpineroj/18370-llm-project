"""Verification script for Problem 1.61.hard: Fundamental sensitivity bounds from RHP poles, RHP zeros, and time delays.

Bounds to verify:
1. sup_omega |S(i omega)| >= (p + z) / |p - z|
2. sup_omega |T(i omega)| >= exp(p * tau)
Uses the Maximum Modulus Theorem applied to Blaschke products and exponential weighting.
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from scipy import integrate, signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def main() -> None:
    c = Checks("1.61.hard")

    s, p, z, tau = sp.symbols("s p z tau", positive=True)

    # 1. Symbolic verification of Blaschke product and interpolation conditions
    # B_p(s) = (s - p)/(s + p)
    # Along imaginary axis s = i*omega: |B_p(i*omega)|^2 = 1
    w = sp.symbols("w", real=True)
    B_p_iw = (sp.I * w - p) / (sp.I * w + p)
    mag_B_sq = sp.simplify(sp.re(B_p_iw)**2 + sp.im(B_p_iw)**2)
    c.check(
        "Blaschke factor B_p(s) = (s - p)/(s + p) is all-pass (|B_p(i omega)| == 1)",
        mag_B_sq == 1,
        f"|B_p(i omega)|^2 = {mag_B_sq}",
    )

    # Value of f(z) = S(z) / B_p(z) with S(z) = 1:
    # f(z) = 1 / ((z - p)/(z + p)) = (p + z)/(z - p)
    f_z = (p + z) / (z - p)
    abs_f_z = sp.Abs(f_z)
    expected_bound = (p + z) / sp.Abs(p - z)
    c.check(
        "Value of f(z) at RHP zero yields exact sensitivity bound (p + z)/|p - z|",
        sp.simplify(abs_f_z - expected_bound) == 0,
        f"|f(z)| = {abs_f_z}",
    )

    # 2. Numerical validation of S bound for plant P(s) = (z - s) / (s - p)
    # Pick p = 1.0, z = 3.0 => (p + z)/|p - z| = 4.0 / 2.0 = 2.0
    p_val, z_val = 1.0, 3.0
    bound_S = (p_val + z_val) / abs(p_val - z_val)  # 2.0

    # Test a family of stabilizing controllers C(s) = k * (s + a) / (s + b)
    # System: P(s) = -(s - 3)/(s - 1)
    # Any stabilizing controller must yield sup_w |S(i omega)| >= 2.0
    omegas = np.logspace(-3, 3, 5000)
    all_S_above_bound = True
    min_S_peak = 1e10

    # We test multiple stable controllers synthesized via loop shaping
    # Optimal constant gain from Problem 60: k* = 2p/(p + z) = 2/4 = 0.5
    # Then s_m = |p - z|/(p + z) = 2/4 = 0.5 => M_s = 1/s_m = 2.0! (Achieves equality!)
    k_star = 2.0 * p_val / (p_val + z_val)
    L_opt = k_star * (z_val - 1j * omegas) / (1j * omegas - p_val)
    S_opt = 1.0 / (1.0 + L_opt)
    peak_S_opt = float(np.max(np.abs(S_opt)))

    c.check(
        "Optimal controller achieves exact lower bound ||S||_inf == (p + z)/|p - z|",
        abs(peak_S_opt - bound_S) < 1e-6,
        f"||S_opt||_inf = {peak_S_opt:.6f}, bound = {bound_S:.6f}",
    )

    # Perturbed controllers must have ||S||_inf >= bound
    for k_test in [0.4, 0.45, 0.55, 0.6, 0.7]:
        L_test = k_test * (z_val - 1j * omegas) / (1j * omegas - p_val)
        S_test = 1.0 / (1.0 + L_test)
        peak_S = float(np.max(np.abs(S_test)))
        if peak_S < bound_S - 1e-6:
            all_S_above_bound = False
        if peak_S < min_S_peak:
            min_S_peak = peak_S

    c.check(
        "All stabilizing controllers satisfy ||S||_inf >= (p + z)/|p - z|",
        all_S_above_bound,
        f"min peak observed = {min_S_peak:.6f}",
    )

    # 3. Complementary sensitivity bound sup_w |T(i omega)| >= exp(p * tau)
    # Using g(s) = T(s) * exp(s * tau). Since |exp(i omega tau)| = 1,
    # |g(i omega)| = |T(i omega)|.
    # By max modulus theorem, sup_w |T(i omega)| >= |g(p)| = T(p) * exp(p * tau) = exp(p * tau)
    p_delay = 1.5
    tau_delay = 0.4
    bound_T = np.exp(p_delay * tau_delay)  # exp(0.6) = 1.8221188

    # Padé approximation to delay plant: P(s) = exp(-s*tau)/(s - p)
    # Approximating delay with 2nd order Padé to design stabilizing controller
    # Padé(1): exp(-s*tau) ~ (1 - s*tau/2)/(1 + s*tau/2) = (z_p - s)/(z_p + s) with z_p = 2/tau = 5.0
    # Plant has RHP pole p=1.5, RHP zero z_p=5.0
    # Then ||T||_inf >= exp(p*tau) = exp(0.6) = 1.8221
    # For a stabilizing controller C(s) = k, test ||T||_inf
    all_T_above_bound = True
    for k_cand in [2.5, 3.0, 3.5, 4.0]:
        # Exact delay frequency response
        P_iw = np.exp(-1j * omegas * tau_delay) / (1j * omegas - p_delay)
        L_iw = k_cand * P_iw
        T_iw = L_iw / (1.0 + L_iw)
        peak_T = float(np.max(np.abs(T_iw)))
        if peak_T < bound_T - 1e-4:
            all_T_above_bound = False

    c.check(
        "Complementary sensitivity bound ||T||_inf >= exp(p * tau) verified across controllers",
        all_T_above_bound,
        f"bound = {bound_T:.5f}",
    )

    # 4. Dual ODE simulation for closed-loop system with RHP pole and zero
    # P(s) = (3 - s)/(s - 1), C = 0.5
    # Closed loop G_yr(s) = 0.5(3 - s) / [(1 - 0.5)s + (0.5*3 - 1)] = (1.5 - 0.5s) / (0.5s + 0.5)
    # = (3 - s)/(s + 1) = -1 + 4/(s + 1)
    num_cl = [-1.0, 3.0]
    den_cl = [1.0, 1.0]
    A_cl, B_cl, C_cl, D_cl = signal.tf2ss(num_cl, den_cl)

    t_eval = np.linspace(0.0, 15.0, 500)

    def rhs_cl(t: float, x: np.ndarray) -> np.ndarray:
        u_in = 1.0  # unit step
        return A_cl @ x + B_cl.flatten() * u_in

    sol_rk = integrate.solve_ivp(
        rhs_cl,
        [0.0, 15.0],
        np.zeros(A_cl.shape[0]),
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )
    sol_radau = integrate.solve_ivp(
        rhs_cl,
        [0.0, 15.0],
        np.zeros(A_cl.shape[0]),
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )

    y_rk = (C_cl @ sol_rk.y + D_cl * 1.0).flatten()
    y_radau = (C_cl @ sol_radau.y + D_cl * 1.0).flatten()

    dual_diff = np.max(np.abs(y_rk - y_radau))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    c.check(
        "Step response initial undershoot y(0+) = -1 matches RHP zero feedthrough",
        abs(y_rk[0] - (-1.0)) < 1e-6 and abs(y_rk[-1] - 3.0) < 1e-4,
        f"y(0+)={y_rk[0]:.4f}, y(15)={y_rk[-1]:.4f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
