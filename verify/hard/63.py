"""Verification script for Problem 1.63.hard: Complementary-sensitivity integral.

Proves:
int_0^inf (log|T(i omega)| / omega^2) d omega = (pi/2) * T'(0) + pi * sum_i Re(1/z_i)
for real-rational strictly proper T(s) with T(0) = 1 and poles in LHP.
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from scipy import integrate, signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def numerical_integral(num_coeffs: list[float], den_coeffs: list[float]) -> float:
    """Compute int_0^inf (log|T(i omega)| / omega^2) d omega accurately."""
    def integrand(w: float) -> float:
        if w == 0.0:
            return 0.0
        s_val = 1j * w
        num_val = np.polyval(num_coeffs, s_val)
        den_val = np.polyval(den_coeffs, s_val)
        mag = abs(num_val / den_val)
        return float(np.log(mag) / (w**2))

    # Split integral into [0, 1] and [1, inf] via substitution w = 1/u for high freq
    val1, _ = integrate.quad(integrand, 1e-9, 1.0, limit=200, points=[1e-5, 1e-3, 0.1])

    def integrand_inf(u: float) -> float:
        if u == 0.0:
            return 0.0
        w = 1.0 / u
        s_val = 1j * w
        num_val = np.polyval(num_coeffs, s_val)
        den_val = np.polyval(den_coeffs, s_val)
        mag = abs(num_val / den_val)
        # dw = -1/u^2 du, integrand * dw = (log(mag) / (1/u^2)) * (1/u^2) du = log(mag) du
        return float(np.log(mag))

    val2, _ = integrate.quad(integrand_inf, 1e-9, 1.0, limit=200)
    return float(val1 + val2)


def main() -> None:
    c = Checks("1.63.hard")

    s = sp.symbols("s")

    # 1. System 1: Minimum phase T1(s) = 1 / (s + 1)
    # T(0) = 1, T'(s) = -1/(s+1)^2 => T'(0) = -1. No RHP zeros.
    # Analytical integral = -pi / 2
    num1 = [1.0]
    den1 = [1.0, 1.0]
    I1_num = numerical_integral(num1, den1)
    I1_pred = -np.pi / 2.0

    c.check(
        "System 1 (minimum phase) integral matches (pi/2)*T'(0) = -pi/2 within 1e-6",
        abs(I1_num - I1_pred) < 1e-6,
        f"I1_num = {I1_num:.6f}, I1_pred = {I1_pred:.6f}",
    )

    # 2. System 2: Real RHP zero at z = 2
    # T2(s) = (1 - s/2) / (s + 1)^2 = (-0.5s + 1) / (s^2 + 2s + 1)
    # T2(0) = 1
    # T2'(s) = [-0.5(s+1)^2 - 2(s+1)(1 - 0.5s)] / (s+1)^4
    # At s=0: T2'(0) = -0.5 - 2 = -2.5
    # RHP zero z = 2 => Re(1/z) = 0.5
    # Predicted integral = (pi/2)*(-2.5) + pi*(0.5) = -1.25*pi + 0.5*pi = -0.75*pi
    num2 = [-0.5, 1.0]
    den2 = [1.0, 2.0, 1.0]
    I2_num = numerical_integral(num2, den2)
    I2_pred = -0.75 * np.pi

    c.check(
        "System 2 (real RHP zero) integral matches (pi/2)*T'(0) + pi/z within 1e-6",
        abs(I2_num - I2_pred) < 1e-6,
        f"I2_num = {I2_num:.6f}, I2_pred = {I2_pred:.6f}",
    )

    # 3. System 3: Complex conjugate pair of RHP zeros: z = 1 +/- 2j
    # (1 - s/(1 + 2j))*(1 - s/(1 - 2j)) = 1 - 2s/(5) + s^2/5 = 0.2*s^2 - 0.4*s + 1
    # Denominator: (s + 1)^3 = s^3 + 3s^2 + 3s + 1
    # T3(0) = 1
    # T3'(0) = coeff of s in num - coeff of s in den = -0.4 - 3 = -3.4
    # Re(1/z1) + Re(1/z2) = 2 * (1 / (1 + 4)) = 0.4
    # Predicted integral = (pi/2)*(-3.4) + pi*(0.4) = -1.7*pi + 0.4*pi = -1.3*pi
    num3 = [0.2, -0.4, 1.0]
    den3 = [1.0, 3.0, 3.0, 1.0]
    I3_num = numerical_integral(num3, den3)
    I3_pred = -1.3 * np.pi

    c.check(
        "System 3 (complex conjugate RHP zeros) matches formula within 1e-6",
        abs(I3_num - I3_pred) < 1e-6,
        f"I3_num = {I3_num:.6f}, I3_pred = {I3_pred:.6f}",
    )

    # 4. System 4: Zero velocity error T'(0) = 0 with RHP zero
    # Let T4(s) = (1 - s/3) * (1 + s/3) / (s^2 + 2*zeta*w0*s + w0^2) normalized:
    # Set T4(s) = (1 - s^2/9) / (s^2 + s + 1)
    # T4(0) = 1, T4'(0) = 0 - 1 = -1... wait, to make T'(0) = 0:
    # Need linear terms of num and den to match!
    # Num: (1 - s/2)(1 + a*s) = 1 + (a - 0.5)s - 0.5a*s^2
    # Den: (s + 1)^2 = s^2 + 2s + 1 => linear coeff is 2
    # So a - 0.5 = 2 => a = 2.5
    # Then Num = (1 - s/2)(1 + 2.5s) = 1 + 2s - 1.25s^2
    # T4(0) = 1, T4'(0) = 2 - 2 = 0!
    # RHP zero is z = 2. Denominator has poles in LHP at -1.
    # Strictly proper: deg(num)=2, deg(den)=3 => multiply den by (s + 2)
    # Den: (s + 1)^2 * (s + 2) / 2 = 0.5 * (s^2 + 2s + 1)(s + 2) = 0.5(s^3 + 4s^2 + 5s + 2) = 0.5s^3 + 2s^2 + 2.5s + 1
    # Linear coeff of den is 2.5!
    # To match: a - 0.5 = 2.5 => a = 3.0
    # Num = (1 - s/2)(1 + 3s) = 1 + 2.5s - 1.5s^2
    # Then T4'(0) = 2.5 - 2.5 = 0 identically!
    # Den = [0.5, 2.0, 2.5, 1.0]
    # Num = [-1.5, 2.5, 1.0]
    # RHP zero: z = 2 => Re(1/z) = 0.5
    # Since T4'(0) = 0, predicted integral = pi * Re(1/z) = 0.5 * pi
    num4 = [-1.5, 2.5, 1.0]
    den4 = [0.5, 2.0, 2.5, 1.0]
    I4_num = numerical_integral(num4, den4)
    I4_pred = 0.5 * np.pi

    c.check(
        "System 4 with T'(0) = 0 gives simplified integral pi * sum Re(1/z_i) within 1e-6",
        abs(I4_num - I4_pred) < 1e-6,
        f"I4_num = {I4_num:.6f}, I4_pred = {I4_pred:.6f}",
    )

    # 5. Dual ODE simulation of System 2 step response
    A2, B2, C2, D2 = signal.tf2ss(num2, den2)
    t_span = np.linspace(0.0, 15.0, 500)

    def rhs_t2(t: float, x: np.ndarray) -> np.ndarray:
        return A2 @ x + B2.flatten() * 1.0

    sol_rk = integrate.solve_ivp(
        rhs_t2,
        [0.0, 15.0],
        np.zeros(A2.shape[0]),
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_span,
    )
    sol_radau = integrate.solve_ivp(
        rhs_t2,
        [0.0, 15.0],
        np.zeros(A2.shape[0]),
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_span,
    )

    y_rk = (C2 @ sol_rk.y + D2 * 1.0).flatten()
    y_radau = (C2 @ sol_radau.y + D2 * 1.0).flatten()

    dual_diff = np.max(np.abs(y_rk - y_radau))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    c.check(
        "Step response initial undershoot y(0+) = 0 and steady state y(inf) = 1",
        abs(y_rk[0] - 0.0) < 1e-6 and abs(y_rk[-1] - 1.0) < 1e-4,
        f"y(0)={y_rk[0]:.4f}, y(15)={y_rk[-1]:.4f}",
    )

    # 7. Re-check: indentation arc s = eps*e^{i theta}, theta: -pi/2 -> pi/2 (through Re s > 0,
    # counterclockwise) contributes +i*pi*Res F, Res F = T_mp'(0). Test with T_mp = 1/(s+1),
    # F = log(T_mp)/s^2, whose residue at 0 is T_mp'(0) = -1, so the arc integral -> -i*pi.
    eps_arc = 1e-4
    theta = np.linspace(-np.pi / 2.0, np.pi / 2.0, 200001)
    s_arc = eps_arc * np.exp(1j * theta)
    F_arc = np.log(1.0 / (s_arc + 1.0)) / s_arc**2
    arc_int = np.trapezoid(F_arc * 1j * s_arc, theta)
    Tmp_slope = float(sp.diff(1 / (s + 1), s).subs(s, 0))
    c.check(
        "Indentation arc through Re s > 0 contributes +i*pi*T_mp'(0) (counterclockwise half turn)",
        abs(arc_int - 1j * np.pi * Tmp_slope) < 1e-3,
        f"arc integral = {arc_int:.6f}, +i*pi*T_mp'(0) = {1j * np.pi * Tmp_slope:.6f}",
    )

    # 8. Re-check: an RHP zero does not by itself force |T(i w)| > 1.
    # T5(s) = (1 - s/10)/(s + 1)^2: T5(0) = 1, RHP zero z = 10, T5'(0) from sympy.
    T5 = (1 - s / 10) / (s + 1) ** 2
    T5_slope = float(sp.diff(T5, s).subs(s, 0))
    num5 = [-0.1, 1.0]
    den5 = [1.0, 2.0, 1.0]
    I5_num = numerical_integral(num5, den5)
    I5_pred = 0.5 * np.pi * T5_slope + np.pi * (1.0 / 10.0)
    w_dense = np.logspace(-4, 4, 200001)
    T5_mag_max = float(np.max(np.abs(np.polyval(num5, 1j * w_dense) / np.polyval(den5, 1j * w_dense))))
    c.check(
        "Counterexample T = (1 - s/10)/(s+1)^2: integral matches formula, is negative, and |T(i w)| <= 1",
        abs(I5_num - I5_pred) < 1e-6 and I5_pred < 0 and T5_mag_max <= 1.0 + 1e-12,
        f"I5_num = {I5_num:.6f}, I5_pred = {I5_pred:.6f}, max|T5| = {T5_mag_max:.9f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
