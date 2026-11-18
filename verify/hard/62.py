"""Verification script for Problem 1.62.hard: Phase margin formulas for sensitivity functions.

Formula to prove:
|S(i omega_gc)| = |T(i omega_gc)| = 1 / (2 * sin(phi_m / 2))
where |L(i omega_gc)| = 1 and arg L(i omega_gc) = -pi + phi_m.
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from scipy import integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def main() -> None:
    c = Checks("1.62.hard")

    # 1. Symbolic derivation using half-angle trigonometric identities
    phi_m = sp.symbols("phi_m", positive=True)

    # At omega_gc: |L| = 1, arg L = -pi + phi_m
    # L = exp(i * (-pi + phi_m)) = -exp(i * phi_m) = -cos(phi_m) - i*sin(phi_m)
    L_gc = -sp.cos(phi_m) - sp.I * sp.sin(phi_m)

    # 1 + L = (1 - cos(phi_m)) - i*sin(phi_m)
    re_denom = 1 - sp.cos(phi_m)
    im_denom = -sp.sin(phi_m)
    denom_sq = sp.simplify(re_denom**2 + im_denom**2)
    # denom_sq = 1 - 2*cos(phi_m) + cos^2 + sin^2 = 2 - 2*cos(phi_m) = 2*(1 - cos(phi_m)) = 4*sin^2(phi_m/2)

    expected_denom_sq = 4 * sp.sin(phi_m / 2)**2
    c.check(
        "Denom magnitude squared |1 + L|^2 simplifies identically to 4*sin^2(phi_m/2)",
        sp.simplify(denom_sq - (2 - 2 * sp.cos(phi_m))) == 0
        and sp.simplify(denom_sq.rewrite(sp.sin) - expected_denom_sq) == 0,
        f"denom_sq = {denom_sq}",
    )

    # Magnitude of S: |S| = 1 / sqrt(denom_sq) = 1 / (2*sin(phi_m/2))
    # Magnitude of T: |T| = |L| / sqrt(denom_sq) = 1 / sqrt(denom_sq) = 1 / (2*sin(phi_m/2))
    mag_L_sq = sp.simplify(sp.re(L_gc)**2 + sp.im(L_gc)**2)
    c.check(
        "Numerator of T has unit magnitude (|L(i omega_gc)| == 1)",
        mag_L_sq == 1,
        f"|L|^2 = {mag_L_sq}",
    )

    # 2. Numerical evaluation across dense grid of phase margins phi_m in (5 deg, 175 deg)
    phi_deg_grid = np.linspace(5.0, 175.0, 500)
    all_matched = True
    max_err = 0.0

    for phi_d in phi_deg_grid:
        phi_r = np.deg2rad(phi_d)
        L_val = -np.exp(1j * phi_r)
        S_val = 1.0 / (1.0 + L_val)
        T_val = L_val / (1.0 + L_val)

        mag_S = abs(S_val)
        mag_T = abs(T_val)
        formula_val = 1.0 / (2.0 * np.sin(phi_r / 2.0))

        err_S = abs(mag_S - formula_val)
        err_T = abs(mag_T - formula_val)
        err_ST = abs(mag_S - mag_T)

        if max(err_S, err_T, err_ST) > max_err:
            max_err = max(err_S, err_T, err_ST)
        if max(err_S, err_T, err_ST) > 1e-14:
            all_matched = False

    c.check(
        "|S| == |T| == 1/(2*sin(phi_m/2)) verified across all phi_m within 1e-14",
        all_matched,
        f"max error = {max_err}",
    )

    # 3. Benchmark angles:
    # 60 degrees: sin(30 deg) = 0.5 => |S| = |T| = 1.0
    val_60 = 1.0 / (2.0 * np.sin(np.deg2rad(30.0)))
    c.check(
        "Benchmark: phi_m = 60 deg yields |S| = |T| = 1.0 exactly",
        abs(val_60 - 1.0) < 1e-15,
        f"val_60 = {val_60}",
    )

    # 90 degrees: sin(45 deg) = 1/sqrt(2) => |S| = |T| = 1/sqrt(2) = 0.70710678
    val_90 = 1.0 / (2.0 * np.sin(np.deg2rad(45.0)))
    expected_90 = 1.0 / np.sqrt(2.0)
    c.check(
        "Benchmark: phi_m = 90 deg yields |S| = |T| = 1/sqrt(2) exactly",
        abs(val_90 - expected_90) < 1e-15,
        f"val_90 = {val_90}",
    )

    # 4. Closed-loop physical realization and dual ODE simulation
    # Let L(s) = omega_gc / s with omega_gc = 2.0.
    # At omega = 2: |L(i*2)| = 1, arg L(i*2) = -pi/2 => phi_m = pi/2 = 90 deg.
    # Then |S(i*2)| = |T(i*2)| = 1/(2*sin(pi/4)) = 1/sqrt(2) ~ 0.7071.
    # Plant P(s) = 2/s, controller C(s) = 1 => G_cl(s) = 2 / (s + 2).
    # Sensitivity S(s) = s / (s + 2), Complementary T(s) = 2 / (s + 2).
    A_cl = np.array([[-2.0]])
    B_cl = np.array([[2.0]])
    C_cl = np.array([[1.0]])
    D_cl = np.array([[0.0]])

    t_eval = np.linspace(0.0, 5.0, 500)

    # Driven by sinusoidal input at omega_gc = 2: r(t) = sin(2*t)
    def driven_rhs(t: float, x: np.ndarray) -> np.ndarray:
        u_in = np.sin(2.0 * t)
        return A_cl @ x + B_cl.flatten() * u_in

    sol_rk = integrate.solve_ivp(
        driven_rhs,
        [0.0, 10.0],
        [0.0],
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=np.linspace(0.0, 10.0, 500),
    )
    sol_radau = integrate.solve_ivp(
        driven_rhs,
        [0.0, 10.0],
        [0.0],
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=np.linspace(0.0, 10.0, 500),
    )

    dual_diff = np.max(np.abs(sol_rk.y - sol_radau.y))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    # Steady state sinusoidal amplitude of T(i*2):
    # |T(i*2)| = 2 / |2i + 2| = 2 / (2*sqrt(2)) = 1/sqrt(2) ~ 0.707107
    y_driven = sol_rk.y[0]
    # Check peak of last two cycles (t in [7, 10])
    t_mask = sol_rk.t > 7.0
    measured_amp = (np.max(y_driven[t_mask]) - np.min(y_driven[t_mask])) / 2.0
    c.check(
        "Steady-state output amplitude matches |T(i omega_gc)| = 1/sqrt(2)",
        abs(measured_amp - expected_90) < 1e-3,
        f"measured amp = {measured_amp:.6f}, expected = {expected_90:.6f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
