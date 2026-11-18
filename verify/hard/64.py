"""Verification script for Problem 1.64.hard: Uncertainty paths for a moving zero.

Plant: P1(s) = 1/(s + 1), Pa(s) = (s + a)/(s + 1)^2.
Uncertainty models:
1. Additive: Pa = P1 + Delta_A => Delta_A = (a - 1)/(s + 1)^2
2. Multiplicative: Pa = P1*(1 + Delta_M) => Delta_M = (a - 1)/(s + 1)
3. Feedback: Pa = P1 / (1 + Delta_F * P1) => Delta_F = (1 - a)*(s + 1)/(s + a)

Proves:
- Delta_A and Delta_M have poles at s = -1 in LHP for all real a, permitting paths to any a.
- Delta_F has a pole at s = -a, which is in LHP iff a > 0.
- Paths to a < 0 under feedback uncertainty are impossible because Delta_F is unstable for a < 0
  and ||Delta_F||_inf diverges as a -> 0+.
- Dual ODE simulation (RK45 vs Radau at rtol=1e-11, atol=1e-13).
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
    c = Checks("1.64.hard")

    s, a = sp.symbols("s a")

    P1 = 1 / (s + 1)
    Pa = (s + a) / (s + 1)**2

    # 1. Symbolic derivation of uncertainty representations
    Delta_A_sym = sp.simplify(Pa - P1)
    expected_Delta_A = (a - 1) / (s + 1)**2
    c.check(
        "Additive uncertainty Delta_A = (a - 1)/(s + 1)^2",
        sp.simplify(Delta_A_sym - expected_Delta_A) == 0,
        f"Delta_A = {Delta_A_sym}",
    )

    Delta_M_sym = sp.simplify((Pa / P1) - 1)
    expected_Delta_M = (a - 1) / (s + 1)
    c.check(
        "Multiplicative uncertainty Delta_M = (a - 1)/(s + 1)",
        sp.simplify(Delta_M_sym - expected_Delta_M) == 0,
        f"Delta_M = {Delta_M_sym}",
    )

    # Pa = P1 / (1 + Delta_F * P1) => 1 + Delta_F*P1 = P1/Pa => Delta_F = (P1/Pa - 1)/P1
    Delta_F_sym = sp.simplify(((P1 / Pa) - 1) / P1)
    expected_Delta_F = (1 - a) * (s + 1) / (s + a)
    c.check(
        "Feedback uncertainty Delta_F = (1 - a)*(s + 1)/(s + a)",
        sp.simplify(Delta_F_sym - expected_Delta_F) == 0,
        f"Delta_F = {Delta_F_sym}",
    )

    # 2. Pole analysis
    # Poles of Delta_A: denominator roots of (s + 1)^2 => s = -1 (LHP for all a)
    poles_A = sp.solve(sp.denom(expected_Delta_A), s)
    poles_M = sp.solve(sp.denom(expected_Delta_M), s)
    poles_F = sp.solve(sp.denom(expected_Delta_F), s)

    c.check(
        "Poles of Delta_A and Delta_M are at s = -1 (independent of a, always in LHP)",
        poles_A == [-1] and poles_M == [-1],
        f"poles_A = {poles_A}, poles_M = {poles_M}",
    )
    c.check(
        "Pole of Delta_F is at s = -a (in LHP iff a > 0)",
        poles_F == [-a],
        f"poles_F = {poles_F}",
    )

    # 3. Numerical H-infinity norms for a > 0 and a < 0
    # For a = 2.0 (positive target):
    omegas = np.logspace(-3, 3, 2000)
    a_pos = 2.0
    h_A_pos = abs(a_pos - 1.0) / (omegas**2 + 1.0)
    h_M_pos = abs(a_pos - 1.0) / np.sqrt(omegas**2 + 1.0)
    # Delta_F(i omega) = (1 - a)*(i*omega + 1)/(i*omega + a)
    h_F_pos = abs(1.0 - a_pos) * np.sqrt(omegas**2 + 1.0) / np.sqrt(omegas**2 + a_pos**2)

    norm_A_pos = np.max(h_A_pos)
    norm_M_pos = np.max(h_M_pos)
    norm_F_pos = np.max(h_F_pos)

    c.check(
        "For a = 2 > 0, all three uncertainties have bounded H-infinity norm and LHP poles",
        norm_A_pos < 10.0 and norm_M_pos < 10.0 and norm_F_pos < 10.0,
        f"norms at a=2: A={norm_A_pos:.3f}, M={norm_M_pos:.3f}, F={norm_F_pos:.3f}",
    )

    # For a = -2.0 (negative target):
    # Delta_A and Delta_M are stable
    a_neg = -2.0
    h_A_neg = abs(a_neg - 1.0) / (omegas**2 + 1.0)
    h_M_neg = abs(a_neg - 1.0) / np.sqrt(omegas**2 + 1.0)
    norm_A_neg = np.max(h_A_neg)
    norm_M_neg = np.max(h_M_neg)

    # Delta_F has pole at s = -(-2) = +2 > 0 (UNSTABLE)
    pole_F_neg = float(-a_neg)
    c.check(
        "For a = -2 < 0, Delta_A and Delta_M remain stable with bounded norm",
        abs(norm_A_neg - 3.0) < 1e-4 and abs(norm_M_neg - 3.0) < 1e-4,
        f"norms at a=-2: A={norm_A_neg}, M={norm_M_neg}",
    )
    c.check(
        "For a = -2 < 0, Delta_F is inadmissible due to RHP pole at s = +2",
        pole_F_neg > 0,
        f"pole of Delta_F = {pole_F_neg}",
    )

    # 4. Singularity at a = 0 (norm divergence)
    a_values = [0.1, 0.01, 0.001, 0.0001]
    low_freq_norms = [abs(1.0 - a_val) / a_val for a_val in a_values]
    c.check(
        "||Delta_F||_inf diverges as a -> 0+ (approaching imaginary axis boundary)",
        low_freq_norms[-1] > 999.0 and low_freq_norms[-1] > low_freq_norms[-2],
        f"norm at a=0.0001: {low_freq_norms[-1]:.1f}",
    )

    # 4b. Re-check: ||Delta_F||_inf = |1 - a| * max(1, 1/a) for a > 0, evaluated from the
    # symbolically derived Delta_F on a dense frequency grid (includes a > 2, where the
    # earlier formula max(1, |1 - a|/a) is wrong).
    Delta_F_fn = sp.lambdify((s, a), Delta_F_sym, "numpy")
    w_dense = np.concatenate(([0.0], np.logspace(-6, 6, 200001)))
    norm_ok = True
    norm_detail = []
    for a_val in [0.25, 0.5, 2.0, 3.0, 5.0]:
        h_num = float(np.max(np.abs(Delta_F_fn(1j * w_dense, a_val))))
        h_formula = abs(1.0 - a_val) * max(1.0, 1.0 / a_val)
        norm_ok = norm_ok and abs(h_num - h_formula) < 1e-6
        norm_detail.append(f"a={a_val}: {h_num:.6f} vs {h_formula:.6f}")
    c.check(
        "||Delta_F||_inf = |1 - a| max(1, 1/a) for a > 0",
        norm_ok,
        "; ".join(norm_detail),
    )

    # 4c. Re-check: Delta_F is uniquely determined by P_a (the defining equation is linear in
    # Delta_F), so for a < 0 the only representing Delta_F has an RHP pole at s = -a.
    D = sp.symbols("D")
    D_solutions = sp.solve(sp.Eq(Pa, P1 / (1 + D * P1)), D)
    c.check(
        "Feedback uncertainty Delta_F is unique: P_a = P1/(1 + D P1) has exactly one solution D",
        len(D_solutions) == 1 and sp.simplify(D_solutions[0] - expected_Delta_F) == 0,
        f"solutions = {D_solutions}",
    )

    # 5. Dual ODE simulation of plant P_a(s) for a = -1 (NMP plant)
    # Pa(s) = (s - 1)/(s + 1)^2 = (s - 1)/(s^2 + 2s + 1)
    num_pa = [1.0, -1.0]
    den_pa = [1.0, 2.0, 1.0]
    A_p, B_p, C_p, D_p = signal.tf2ss(num_pa, den_pa)

    t_eval = np.linspace(0.0, 10.0, 500)

    def rhs_pa(t: float, x: np.ndarray) -> np.ndarray:
        return A_p @ x + B_p.flatten() * 1.0

    sol_rk = integrate.solve_ivp(
        rhs_pa,
        [0.0, 10.0],
        np.zeros(A_p.shape[0]),
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )
    sol_radau = integrate.solve_ivp(
        rhs_pa,
        [0.0, 10.0],
        np.zeros(A_p.shape[0]),
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_eval,
    )

    y_rk = (C_p @ sol_rk.y + D_p * 1.0).flatten()
    y_radau = (C_p @ sol_radau.y + D_p * 1.0).flatten()

    dual_diff = np.max(np.abs(y_rk - y_radau))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    c.check(
        "Step response steady-state y(inf) = -1.0 matches DC gain of Pa(s)",
        abs(y_rk[-1] - (-1.0)) < 1e-3,
        f"y(10) = {y_rk[-1]:.4f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
