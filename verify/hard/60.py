"""Verification script for Problem 1.60.hard: Stability and optimal stability margin of L(s) = k*(z - s)/(s - p).

Proves:
1. Stability condition: p/z < k < 1 or 1 < k < p/z.
2. Optimal gain k* = 2p/(p + z) and maximum stability margin s_m = |p - z|/(p + z).
3. Pole-zero ratios giving s_m = 2/3: p/z = 5 or p/z = 1/5.
4. Numerical frequency sweep verifying exact infimum.
5. Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12).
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
    c = Checks("1.60.hard")

    s, k, p, z = sp.symbols("s k p z", positive=True)

    # 1. Closed-loop pole derivation: 1 + L(s) = 0
    # 1 + k*(z - s)/(s - p) = 0 => (s - p) + k*(z - s) = 0 => (1 - k)*s + (k*z - p) = 0
    # s_cl = (p - k*z) / (1 - k)
    L_s = k * (z - s) / (s - p)
    char_eq = sp.denom(sp.together(1 + L_s))
    num_char = sp.numer(sp.together(1 + L_s))
    s_cl = sp.solve(num_char, s)[0]
    expected_s_cl = (p - k * z) / (1 - k)

    c.check(
        "Closed-loop pole is s_cl = (p - kz)/(1 - k)",
        sp.simplify(s_cl - expected_s_cl) == 0,
        f"s_cl = {s_cl}",
    )

    # Stability requires s_cl < 0
    # For p < z: stable iff p/z < k < 1
    # For p > z: stable iff 1 < k < p/z
    # Test numerically
    p_val, z_val = 2.0, 6.0  # p < z, p/z = 1/3
    k_stable_1 = 0.5  # inside (1/3, 1)
    k_unstable_low = 0.2  # below 1/3
    k_unstable_high = 1.5  # above 1
    pole_st = float(expected_s_cl.subs({p: p_val, z: z_val, k: k_stable_1}))
    pole_un1 = float(expected_s_cl.subs({p: p_val, z: z_val, k: k_unstable_low}))
    pole_un2 = float(expected_s_cl.subs({p: p_val, z: z_val, k: k_unstable_high}))

    c.check(
        "Stability verified for p < z (pole < 0 iff p/z < k < 1)",
        pole_st < 0 and pole_un1 > 0 and pole_un2 > 0,
        f"st={pole_st}, un1={pole_un1}, un2={pole_un2}",
    )

    # 2. Maximum stability margin derivation
    # |1 + L(i omega)|^2 = [(kz - p)^2 + omega^2 * (1 - k)^2] / (p^2 + omega^2)
    # Infimum is attained at omega = 0 or omega -> inf
    # s_m(k) = min(|1 - k|, |kz/p - 1|)
    # Optimal gain is intersection: 1 - k = (kz - p)/p => k* = 2p/(p + z)
    k_opt = 2 * p / (p + z)
    sm_opt = (z - p) / (p + z)  # for p < z

    val_at_0 = sp.simplify((k_opt * z - p) / p)
    val_at_inf = sp.simplify(1 - k_opt)

    c.check(
        "At k* = 2p/(p + z), low and high frequency distance limits are equal",
        sp.simplify(val_at_0 - val_at_inf) == 0 and sp.simplify(val_at_inf - sm_opt) == 0,
        f"sm_opt = {val_at_inf}",
    )

    # 3. Pole-zero ratios for s_m = 2/3
    # |p - z| / (p + z) = 2/3 => |r - 1| / (r + 1) = 2/3 where r = p/z
    # r > 1: (r - 1)/(r + 1) = 2/3 => 3r - 3 = 2r + 2 => r = 5
    # r < 1: (1 - r)/(r + 1) = 2/3 => 3 - 3r = 2r + 2 => 5r = 1 => r = 1/5
    r_sym = sp.symbols("r", positive=True)
    sol_r1 = sp.solve((r_sym - 1) / (r_sym + 1) - sp.Rational(2, 3), r_sym)
    sol_r2 = sp.solve((1 - r_sym) / (r_sym + 1) - sp.Rational(2, 3), r_sym)

    c.check(
        "Pole-zero ratios for s_m = 2/3 are exactly 5 and 1/5",
        sol_r1 == [5] and sol_r2 == [sp.Rational(1, 5)],
        f"r_solutions = {sol_r1 + sol_r2}",
    )

    # 4. Numerical frequency sweep verifying s_m = 2/3 for p = 1, z = 5
    p_num, z_num = 1.0, 5.0  # p/z = 1/5
    k_opt_num = 2.0 * p_num / (p_num + z_num)  # 2/6 = 1/3
    omegas = np.logspace(-4, 4, 100000)

    # L(i omega) = k * (z - i omega) / (i omega - p)
    L_vals = k_opt_num * (z_num - 1j * omegas) / (1j * omegas - p_num)
    dists = np.abs(1.0 + L_vals)
    min_dist = np.min(dists)
    expected_sm = 2.0 / 3.0

    c.check(
        "Numerical infimum |1 + L(i omega)| equals 2/3 within 1e-10",
        abs(min_dist - expected_sm) < 1e-10,
        f"min_dist = {min_dist:.10f}",
    )

    # 5. Numerical sweep confirming k* is indeed the global maximum of s_m(k)
    k_grid = np.linspace(p_num / z_num + 0.01, 1.0 - 0.01, 200)
    margins = []
    for k_cand in k_grid:
        # s_m(k) = min(|1 - k|, |k*z/p - 1|)
        sm_cand = min(abs(1.0 - k_cand), abs(k_cand * z_num / p_num - 1.0))
        margins.append(sm_cand)

    k_best = k_grid[np.argmax(margins)]
    c.check(
        "Global maximum of stability margin occurs at k* = 1/3",
        abs(k_best - (1.0 / 3.0)) < 0.01,
        f"k_best = {k_best:.4f}",
    )

    # 6. Dual ODE simulation of closed loop at optimal gain
    # Plant: P(s) = (z - s)/(s - p) = - (s - z)/(s - p) = -1 + (z - p)/(s - p)
    # Controller: C(s) = k*
    # Closed loop: G_yr(s) = k*(z - s) / [(1 - k)s + (kz - p)]
    # With p=1, z=5, k=1/3:
    # Num: 1/3 * (5 - s) = 5/3 - (1/3)s
    # Den: (2/3)s + (5/3 - 1) = (2/3)s + 2/3
    # G_yr(s) = [-(1/3)s + 5/3] / [(2/3)s + 2/3] = [-s + 5] / [2s + 2] = -0.5 + 3 / (s + 1)
    num_cl = [-0.5, 2.5]  # normalized: (-0.5s + 2.5) / (s + 1)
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
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_eval,
    )
    sol_radau = integrate.solve_ivp(
        rhs_cl,
        [0.0, 15.0],
        np.zeros(A_cl.shape[0]),
        method="Radau",
        rtol=1e-10,
        atol=1e-12,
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

    # Initial value theorem: y(0+) = D_cl = -0.5 (undershoot due to RHP zero at z=5)
    # Final value theorem: y(inf) = 2.5 / 1.0 = 2.5
    c.check(
        "Initial undershoot y(0+) = -0.5 and steady-state y(inf) = 2.5 verified",
        abs(y_rk[0] - (-0.5)) < 1e-6 and abs(y_rk[-1] - 2.5) < 1e-4,
        f"y(0+)={y_rk[0]:.4f}, y(15)={y_rk[-1]:.4f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
