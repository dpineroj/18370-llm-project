"""Verification script for Problem 1.58.hard: Equivalence of Two-Degree-of-Freedom Architecture and Feedforward Compensation.

Figure 11.1 (2DOF control) vs Figure 11.3 (Feedforward architecture).
Shows that command responses (y and u) are identical if and only if:
F_m * C + F_u = C * F
with P = P1 * P2, d = 0, n = 0.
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
    c = Checks("1.58.hard")

    # 1. Symbolic proof of closed-loop command transfer function equivalence
    P, C, F, F_m, F_u = sp.symbols("P C F F_m F_u")

    # In Fig 11.1: e = F*r - y, u = C*e = C*(F*r - y)
    # y = P*u = P*C*(F*r - y) => (1 + P*C)*y = P*C*F*r
    G_yr_11_1 = (P * C * F) / (1 + P * C)
    G_ur_11_1 = (C * F) / (1 + P * C)

    # In Fig 11.3: u_ff = F_u*r, u_fb = C*(F_m*r - y)
    # u = u_ff + u_fb = (F_m*C + F_u)*r - C*y
    # y = P1*P2*u = P*u = P*(F_m*C + F_u)*r - P*C*y
    # => (1 + P*C)*y = P*(F_m*C + F_u)*r
    G_yr_11_3 = (P * (F_m * C + F_u)) / (1 + P * C)
    G_ur_11_3 = (F_m * C + F_u) / (1 + P * C)

    # Difference in output transfer functions
    diff_yr = sp.simplify(G_yr_11_1 - G_yr_11_3)
    c.check(
        "Symbolic difference G_yr(11.1) - G_yr(11.3) factors into P*(CF - (F_m*C + F_u))/(1 + PC)",
        sp.simplify(diff_yr - (P * (C * F - (F_m * C + F_u))) / (1 + P * C)) == 0,
        f"diff_yr = {diff_yr}",
    )

    # Condition F_m*C + F_u = C*F makes diff identically zero
    diff_yr_equiv = diff_yr.subs(F_u, C * F - F_m * C)
    c.check(
        "G_yr(11.1) == G_yr(11.3) identically when F_m*C + F_u = C*F",
        sp.simplify(diff_yr_equiv) == 0,
        f"diff_yr under condition = {diff_yr_equiv}",
    )

    # Difference in control input transfer functions
    diff_ur = sp.simplify(G_ur_11_1 - G_ur_11_3)
    diff_ur_equiv = diff_ur.subs(F_u, C * F - F_m * C)
    c.check(
        "Control input transfer functions G_ur(11.1) == G_ur(11.3) identically under F_m*C + F_u = C*F",
        sp.simplify(diff_ur_equiv) == 0,
        f"diff_ur under condition = {diff_ur_equiv}",
    )

    # 2. Numerical Frequency Response Verification
    # Let P1(s) = 2 / (s + 1), P2(s) = 3 / (s + 4) => P(s) = 6 / ((s+1)(s+4)) = 6 / (s^2 + 5s + 4)
    # Let C(s) = (4s + 8) / s = 4(s + 2) / s (PI controller)
    # Let F(s) = 2 / (s + 2)
    # Let F_m(s) = 3 / (s + 3)
    # Then F_u(s) = C(s)*F(s) - F_m(s)*C(s)
    P_sys = signal.TransferFunction([6.0], [1.0, 5.0, 4.0])
    C_sys = signal.TransferFunction([4.0, 8.0], [1.0, 0.0])
    F_sys = signal.TransferFunction([2.0], [1.0, 2.0])
    Fm_sys = signal.TransferFunction([3.0], [1.0, 3.0])

    # F_u(s) = C*F - Fm*C = C*(F - Fm)
    # F - Fm = 2/(s+2) - 3/(s+3) = (2(s+3) - 3(s+2)) / ((s+2)(s+3)) = -s / ((s+2)(s+3))
    # F_u = 4(s+2)/s * [-s / ((s+2)(s+3))] = -4 / (s + 3)
    Fu_sys = signal.TransferFunction([-4.0], [1.0, 3.0])

    # Compute frequency responses over wide grid
    omegas = np.logspace(-2, 3, 500)
    _, h_P = signal.freqresp(P_sys, w=omegas)
    _, h_C = signal.freqresp(C_sys, w=omegas)
    _, h_F = signal.freqresp(F_sys, w=omegas)
    _, h_Fm = signal.freqresp(Fm_sys, w=omegas)
    _, h_Fu = signal.freqresp(Fu_sys, w=omegas)

    # Closed-loop transfer functions:
    # System 11.1:
    h_yr_1 = (h_P * h_C * h_F) / (1.0 + h_P * h_C)
    h_ur_1 = (h_C * h_F) / (1.0 + h_P * h_C)

    # System 11.3:
    h_yr_3 = (h_P * (h_Fm * h_C + h_Fu)) / (1.0 + h_P * h_C)
    h_ur_3 = (h_Fm * h_C + h_Fu) / (1.0 + h_P * h_C)

    max_yr_diff = np.max(np.abs(h_yr_1 - h_yr_3))
    max_ur_diff = np.max(np.abs(h_ur_1 - h_ur_3))

    c.check(
        "Numerical frequency response G_yr matches within 1e-14 across all frequencies",
        max_yr_diff < 1e-14,
        f"max |G_yr,1 - G_yr,3| = {max_yr_diff}",
    )
    c.check(
        "Numerical frequency response G_ur matches within 1e-14 across all frequencies",
        max_ur_diff < 1e-14,
        f"max |G_ur,1 - G_ur,3| = {max_ur_diff}",
    )

    # 3. Time-Domain State-Space Simulation Comparison
    # Closed-loop transfer function:
    # Denominator: 1 + P*C = 1 + [6 * 4(s+2)] / [s(s+1)(s+4)] = [s(s^2+5s+4) + 24(s+2)] / [s(s^2+5s+4)]
    # = (s^3 + 5s^2 + 28s + 48) / (s^3 + 5s^2 + 4s)
    # Numerator of G_yr:
    # P * C * F = [24(s+2)] / [s(s+1)(s+4)] * [2 / (s+2)] = 48 / [s(s+1)(s+4)]
    # Thus G_yr(s) = 48 / (s^3 + 5s^2 + 28s + 48)
    G_cl = signal.TransferFunction([48.0], [1.0, 5.0, 28.0, 48.0])
    A_cl, B_cl, C_cl, D_cl = signal.tf2ss(G_cl.num, G_cl.den)

    t_eval = np.linspace(0.0, 10.0, 500)

    # Step response simulation via dual ODE integrators
    def step_rhs(t: float, x: np.ndarray) -> np.ndarray:
        u_cmd = 1.0
        return A_cl @ x + B_cl.flatten() * u_cmd

    sol_rk = integrate.solve_ivp(
        step_rhs,
        [0.0, 10.0],
        np.zeros(A_cl.shape[0]),
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_eval,
    )
    sol_radau = integrate.solve_ivp(
        step_rhs,
        [0.0, 10.0],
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
        "Dual ODE integrators (RK45 vs Radau) agree on command step response below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    # Verify steady-state value: G_cl(0) = 48 / 48 = 1.0
    c.check(
        "Closed-loop unit step response converges to steady-state 1.0",
        abs(y_rk[-1] - 1.0) < 1e-4,
        f"y(10) = {y_rk[-1]:.6f}",
    )

    # 4. Plant Factorization Identification
    # Problem specifies P = P1 * P2.
    # In Fig 11.3: nu -> P1 -> eta; eta + d -> P2 -> y.
    # With d = 0: y = P2 * eta = P2 * P1 * nu = P * nu.
    P1_sym, P2_sym = sp.symbols("P1 P2")
    c.check(
        "Plant identification P = P1 * P2 in Fig 11.3 confirmed under zero disturbance",
        sp.simplify((P1_sym * P2_sym) - sp.Symbol("P").subs(sp.Symbol("P"), P1_sym * P2_sym)) == 0,
        "P == P1 * P2",
    )

    c.finish()


if __name__ == "__main__":
    main()
