"""Verification script for Problem 1.65.hard: Difference in sensitivity and complementary sensitivity functions.

Proves:
1. T(P1, C) - T(P2, C) = (P1 - P2)*C / [(1 + P1*C)*(1 + P2*C)]
2. S(P1, C) - S(P2, C) = - (P1 - P2)*C / [(1 + P1*C)*(1 + P2*C)] = - (T(P1, C) - T(P2, C))
3. Numerical frequency sweep verifying exact agreement within 1e-14.
4. Dual ODE simulation (RK45 vs Radau at rtol=1e-11, atol=1e-13).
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
    c = Checks("1.65.hard")

    P1, P2, C = sp.symbols("P1 P2 C")

    # 1. Symbolic derivation for complementary sensitivity T
    T1 = (P1 * C) / (1 + P1 * C)
    T2 = (P2 * C) / (1 + P2 * C)
    diff_T = sp.simplify(T1 - T2)
    expected_diff_T = ((P1 - P2) * C) / ((1 + P1 * C) * (1 + P2 * C))

    c.check(
        "Symbolic identity for T(P1, C) - T(P2, C) holds",
        sp.simplify(diff_T - expected_diff_T) == 0,
        f"diff_T = {diff_T}",
    )

    # 2. Symbolic derivation for sensitivity S
    S1 = 1 / (1 + P1 * C)
    S2 = 1 / (1 + P2 * C)
    diff_S = sp.simplify(S1 - S2)
    expected_diff_S = - ((P1 - P2) * C) / ((1 + P1 * C) * (1 + P2 * C))

    c.check(
        "Symbolic identity for S(P1, C) - S(P2, C) holds",
        sp.simplify(diff_S - expected_diff_S) == 0,
        f"diff_S = {diff_S}",
    )

    # 3. Sensitivity sum relation: S + T = 1 => diff_S = - diff_T
    c.check(
        "diff_S == - diff_T due to S + T == 1",
        sp.simplify(diff_S + diff_T) == 0,
        f"diff_S + diff_T = {sp.simplify(diff_S + diff_T)}",
    )

    # In terms of sensitivity products: diff_T = S1 * S2 * (P1 - P2) * C
    prod_T = S1 * S2 * (P1 - P2) * C
    c.check(
        "diff_T factorizes as S1 * S2 * (P1 - P2) * C",
        sp.simplify(diff_T - prod_T) == 0,
        f"prod_T = {prod_T}",
    )

    # 4. Numerical frequency sweep
    # Let P1(s) = 2 / (s + 2), P2(s) = 3 / (s + 5), C(s) = (s + 1) / s
    P1_sys = signal.TransferFunction([2.0], [1.0, 2.0])
    P2_sys = signal.TransferFunction([3.0], [1.0, 5.0])
    C_sys = signal.TransferFunction([1.0, 1.0], [1.0, 0.0])

    omegas = np.logspace(-2, 3, 500)
    _, h_P1 = signal.freqresp(P1_sys, w=omegas)
    _, h_P2 = signal.freqresp(P2_sys, w=omegas)
    _, h_C = signal.freqresp(C_sys, w=omegas)

    h_T1 = (h_P1 * h_C) / (1.0 + h_P1 * h_C)
    h_T2 = (h_P2 * h_C) / (1.0 + h_P2 * h_C)
    actual_diff_T = h_T1 - h_T2

    formula_diff_T = ((h_P1 - h_P2) * h_C) / ((1.0 + h_P1 * h_C) * (1.0 + h_P2 * h_C))
    max_err_T = np.max(np.abs(actual_diff_T - formula_diff_T))

    c.check(
        "Numerical frequency response for diff_T matches formula within 1e-14",
        max_err_T < 1e-14,
        f"max error T = {max_err_T}",
    )

    h_S1 = 1.0 / (1.0 + h_P1 * h_C)
    h_S2 = 1.0 / (1.0 + h_P2 * h_C)
    actual_diff_S = h_S1 - h_S2
    formula_diff_S = - ((h_P1 - h_P2) * h_C) / ((1.0 + h_P1 * h_C) * (1.0 + h_P2 * h_C))
    max_err_S = np.max(np.abs(actual_diff_S - formula_diff_S))

    c.check(
        "Numerical frequency response for diff_S matches formula within 1e-14",
        max_err_S < 1e-14,
        f"max error S = {max_err_S}",
    )

    # 5. Dual ODE simulation of output difference y1(t) - y2(t) under unit step
    # T1(s) = 2(s+1) / [s(s+2) + 2(s+1)] = (2s + 2) / (s^2 + 4s + 2)
    # T2(s) = 3(s+1) / [s(s+5) + 3(s+1)] = (3s + 3) / (s^2 + 8s + 3)
    T1_sys = signal.TransferFunction([2.0, 2.0], [1.0, 4.0, 2.0])
    T2_sys = signal.TransferFunction([3.0, 3.0], [1.0, 8.0, 3.0])

    A1, B1, C1, D1 = signal.tf2ss(T1_sys.num, T1_sys.den)
    A2, B2, C2, D2 = signal.tf2ss(T2_sys.num, T2_sys.den)

    t_eval = np.linspace(0.0, 25.0, 500)

    def rhs_comb(t: float, x: np.ndarray) -> np.ndarray:
        # x is [x1_0, x1_1, x2_0, x2_1]
        x1_vec = x[:2]
        x2_vec = x[2:]
        dx1 = A1 @ x1_vec + B1.flatten() * 1.0
        dx2 = A2 @ x2_vec + B2.flatten() * 1.0
        return np.concatenate([dx1, dx2])

    sol_rk = integrate.solve_ivp(
        rhs_comb,
        [0.0, 25.0],
        np.zeros(4),
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )
    sol_radau = integrate.solve_ivp(
        rhs_comb,
        [0.0, 25.0],
        np.zeros(4),
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )

    y1_rk = (C1 @ sol_rk.y[:2] + D1 * 1.0).flatten()
    y2_rk = (C2 @ sol_rk.y[2:] + D2 * 1.0).flatten()
    dy_rk = y1_rk - y2_rk

    y1_rad = (C1 @ sol_radau.y[:2] + D1 * 1.0).flatten()
    y2_rad = (C2 @ sol_radau.y[2:] + D2 * 1.0).flatten()
    dy_rad = y1_rad - y2_rad

    dual_diff = np.max(np.abs(dy_rk - dy_rad))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree on output difference below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    # Both systems have integral action in C => T1(0) = 1, T2(0) = 1 => dy(inf) = 0
    c.check(
        "Steady-state output difference y1(inf) - y2(inf) converges to zero",
        abs(dy_rk[-1]) < 1e-4,
        f"dy(25) = {dy_rk[-1]:.6f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
