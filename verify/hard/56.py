"""Verification script for Problem 1.56.hard: Padé approximation to time delay.

G1(s) = exp(-s*tau), G2(s) = (1 - s*tau/2) / (1 + s*tau/2).
Compares magnitudes, unwrapped phases, Taylor expansion, phase error term tau^3/12 * omega^3,
pole/zero locations, and nonminimum-phase step response undershoot.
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
    c = Checks("1.56.hard")

    tau_sym, omega_sym = sp.symbols("tau omega", positive=True)
    s_sym = sp.symbols("s")

    # 1. Exact magnitude comparison on imaginary axis
    # |G1(i omega)| = |exp(-i omega tau)| = 1
    # |G2(i omega)| = |(1 - i omega tau / 2) / (1 + i omega tau / 2)|
    G2_s = (1 - s_sym * tau_sym / 2) / (1 + s_sym * tau_sym / 2)
    G2_iw = (1 - sp.I * omega_sym * tau_sym / 2) / (1 + sp.I * omega_sym * tau_sym / 2)
    mag2_sq = sp.simplify(sp.re(G2_iw)**2 + sp.im(G2_iw)**2)

    c.check(
        "Symbolic magnitude squared of G2(i omega) is identically 1",
        mag2_sq == 1,
        f"|G2(i omega)|^2 = {mag2_sq}",
    )

    # Numerical sweep for |G1| and |G2| across frequencies
    tau_val = 1.5
    omegas = np.logspace(-3, 3, 500)
    mag1 = np.abs(np.exp(-1j * omegas * tau_val))
    mag2 = np.abs((1.0 - 1j * omegas * tau_val / 2.0) / (1.0 + 1j * omegas * tau_val / 2.0))

    max_mag1_err = np.max(np.abs(mag1 - 1.0))
    max_mag2_err = np.max(np.abs(mag2 - 1.0))
    c.check(
        "Numerical magnitudes are identically 1 across wide frequency sweep",
        max_mag1_err < 1e-14 and max_mag2_err < 1e-14,
        f"err1={max_mag1_err}, err2={max_mag2_err}",
    )

    # 2. All-pass property G2(s) * G2(-s) = 1
    all_pass = sp.simplify(G2_s * G2_s.subs(s_sym, -s_sym))
    c.check(
        "G2(s) satisfies all-pass algebraic identity G2(s)*G2(-s) = 1",
        all_pass == 1,
        f"G2(s)*G2(-s) = {all_pass}",
    )

    # 3. Phase Taylor expansion of G2(i omega)
    # phi2(omega) = -2 * arctan(omega * tau / 2)
    phi2_series = sp.series(-2 * sp.atan(omega_sym * tau_sym / 2), omega_sym, 0, n=6)
    coeff_w1 = phi2_series.coeff(omega_sym, 1)
    coeff_w3 = phi2_series.coeff(omega_sym, 3)
    coeff_w5 = phi2_series.coeff(omega_sym, 5)

    c.check(
        "First-order phase coefficient matches pure delay -tau",
        sp.simplify(coeff_w1 - (-tau_sym)) == 0,
        f"coeff(omega^1) = {coeff_w1}",
    )

    expected_w3 = tau_sym**3 / 12
    c.check(
        "First nonzero phase error term is +tau^3/12 * omega^3",
        sp.simplify(coeff_w3 - expected_w3) == 0,
        f"coeff(omega^3) = {coeff_w3}",
    )

    # 4. Numerical validation of phase error term
    # For small omega, (phi2 - phi1) / (tau^3/12 * omega^3) -> 1
    w_small = 1e-4
    phi1_val = -w_small * tau_val
    phi2_val = -2.0 * np.arctan(w_small * tau_val / 2.0)
    actual_diff = phi2_val - phi1_val
    pred_diff = (tau_val**3 / 12.0) * (w_small**3)
    ratio = actual_diff / pred_diff
    c.check(
        "Numerical phase error matches +tau^3/12 * omega^3 in low-frequency limit",
        abs(ratio - 1.0) < 1e-6,
        f"ratio={ratio:.8f}",
    )

    # 5. Pole and zero locations of G2(s)
    num = sp.numer(G2_s)
    den = sp.denom(G2_s)
    zeros = sp.solve(num, s_sym)
    poles = sp.solve(den, s_sym)

    c.check(
        "Zero of G2(s) is in RHP at +2/tau",
        len(zeros) == 1 and sp.simplify(zeros[0] - 2 / tau_sym) == 0,
        f"zero = {zeros[0]}",
    )
    c.check(
        "Pole of G2(s) is in LHP at -2/tau",
        len(poles) == 1 and sp.simplify(poles[0] - (-2 / tau_sym)) == 0,
        f"pole = {poles[0]}",
    )

    # 6. Step response of G2(s) showing initial undershoot y(0+) = -1
    # G2(s) = (1 - s*tau/2)/(1 + s*tau/2) = -1 + 2 / (1 + s*tau/2)
    # Inverse Laplace of G2(s)/s is y2(t) = 1 - 2*exp(-2t/tau) for t >= 0
    t_span = np.linspace(0, 5.0 * tau_val, 1000)
    y_analytic = 1.0 - 2.0 * np.exp(-2.0 * t_span / tau_val)

    c.check(
        "G2(s) step response exhibits initial undershoot y(0+) = -1",
        abs(y_analytic[0] - (-1.0)) < 1e-12,
        f"y(0)={y_analytic[0]}",
    )

    # 7. Dual ODE integration: state-space realization of G2(s)
    # State-space:
    # G2(s) = -1 + 2 / (1 + s*tau/2) = -1 + (4/tau) / (s + 2/tau)
    # Let dx/dt = -(2/tau)*x + (4/tau)*u, y = x - u
    a_val = -2.0 / tau_val
    b_val = 4.0 / tau_val
    c_val = 1.0
    d_val = -1.0

    def rhs(t: float, x: np.ndarray) -> np.ndarray:
        u = 1.0  # unit step
        return np.array([a_val * x[0] + b_val * u])

    sol_rk = integrate.solve_ivp(
        rhs,
        [0.0, 5.0 * tau_val],
        [0.0],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_span,
    )
    sol_radau = integrate.solve_ivp(
        rhs,
        [0.0, 5.0 * tau_val],
        [0.0],
        method="Radau",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_span,
    )

    y_rk = c_val * sol_rk.y[0] + d_val * 1.0
    y_radau = c_val * sol_radau.y[0] + d_val * 1.0

    dual_diff = np.max(np.abs(y_rk - y_radau))
    analytic_diff = np.max(np.abs(y_rk - y_analytic))

    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff={dual_diff}",
    )
    c.check(
        "Numerical simulation matches analytical step response",
        analytic_diff < 1e-9,
        f"analytic_diff={analytic_diff}",
    )

    # Re-check (2026-11-18): high-frequency phase comparison, phase-error figures,
    # pure-delay step response (no undershoot), and the all-pass factor phase identity.
    w_hf = np.logspace(-3, 4, 70001)
    ph2_unwrapped = np.unwrap(np.angle((1.0 - 1j * w_hf * tau_val / 2.0) / (1.0 + 1j * w_hf * tau_val / 2.0)))
    w_lin = np.linspace(0.0, 2000.0, 400001)  # fine linear grid so unwrapping exp(-i w tau) is valid
    ph1_unwrapped = np.unwrap(np.angle(np.exp(-1j * w_lin * tau_val)))
    c.check(
        "Unwrapped phase of G2 tends to -pi; phase of G1 decreases without bound",
        abs(ph2_unwrapped[-1] + np.pi) < 1e-3 and ph2_unwrapped.min() > -np.pi
        and abs(ph1_unwrapped[-1] + w_lin[-1] * tau_val) < 1e-6 and ph1_unwrapped[-1] < -2000.0,
        f"arg G2(w=1e4)={ph2_unwrapped[-1]:.6f}, arg G1(w=2000)={ph1_unwrapped[-1]:.1f}",
    )
    claimed_err_deg = {0.5: 0.6, 1.0: 4.2, 2.0: 24.6, np.pi: 65.0}
    errs_deg = {}
    for x_val, claimed in claimed_err_deg.items():
        w_x = x_val / tau_val
        g2 = (1.0 - 1j * w_x * tau_val / 2.0) / (1.0 + 1j * w_x * tau_val / 2.0)
        # principal angle of G2 is the unwrapped one for omega*tau/2 finite (phase in (-pi, 0))
        errs_deg[x_val] = float(np.degrees(np.angle(g2) - (-w_x * tau_val)))
    c.check(
        "Phase error at omega*tau = 0.5, 1, 2, pi is about 0.6, 4.2, 24.6, 65 deg",
        all(abs(errs_deg[x] - claimed_err_deg[x]) < 0.05 * max(1.0, claimed_err_deg[x]) for x in claimed_err_deg),
        f"errors (deg) = {errs_deg}",
    )
    t_sym = sp.symbols("t", positive=True)
    y1_step = sp.inverse_laplace_transform(sp.exp(-s_sym * tau_sym) / s_sym, s_sym, t_sym)
    c.check(
        "Pure-delay step response is Heaviside(t - tau): no undershoot",
        sp.simplify(y1_step - sp.Heaviside(t_sym - tau_sym)) == 0,
        f"y1(t) = {y1_step}",
    )
    z_sym = 2 / tau_sym
    A_iw = (sp.I * omega_sym - z_sym) / (sp.I * omega_sym + z_sym)
    G2_minus_A = sp.simplify(G2_s + ((s_sym - z_sym) / (s_sym + z_sym)))
    w_chk = np.array([0.1, 1.0, 7.0])
    A_num = sp.lambdify(omega_sym, A_iw.subs(tau_sym, tau_val), "numpy")(w_chk)
    z_num = 2.0 / tau_val
    c.check(
        "All-pass factor (s - z)/(s + z) has phase 2 arctan(z/omega), and G2 = -(s - z)/(s + z)",
        G2_minus_A == 0 and np.allclose(np.angle(A_num), 2.0 * np.arctan(z_num / w_chk), atol=1e-12),
        f"G2 + A = {G2_minus_A}, angles = {np.angle(A_num)}",
    )

    c.finish()


if __name__ == "__main__":
    main()
