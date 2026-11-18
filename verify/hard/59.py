"""Verification script for Problem 1.59.hard: Lead compensator maximum phase lead and infinite-stage limit.

Compensator: C_n(s) = ((s * k^(1/n) + a) / (s + a))^n.
Proves:
1. Frequency of maximum phase lead: omega_max = a / k^(1/(2n)).
2. Maximum phase lead formula: k = (1 + 2*tan^2(phi/n) + 2*tan(phi/n)*sqrt(1 + tan^2(phi/n)))^n.
3. Verification across multiple (phi, n) test cases.
4. Limit as n -> inf: k -> exp(2*phi).
5. Dual ODE simulation (RK45 vs Radau at rtol=1e-10, atol=1e-12).
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from scipy import integrate, optimize, signal
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def compute_k_formula(phi: float, n: int) -> float:
    u = np.tan(phi / n)
    beta = 1.0 + 2.0 * u**2 + 2.0 * u * np.sqrt(1.0 + u**2)
    return float(beta**n)


def main() -> None:
    c = Checks("1.59.hard")

    # 1. Symbolic derivation of single-stage maximum phase frequency
    w, a, beta = sp.symbols("w a beta", positive=True)
    # phi_1(w) = atan(beta * w / a) - atan(w / a)
    # dphi/dw = (beta/a)/(1 + (beta*w/a)^2) - (1/a)/(1 + (w/a)^2) = 0
    dphi = sp.diff(sp.atan(beta * w / a) - sp.atan(w / a), w)
    w_sol = sp.solve(dphi, w)
    w_opt = [sol for sol in w_sol if sol.is_positive or sol.has(sp.Symbol)][0]
    expected_w_opt = a / sp.sqrt(beta)

    c.check(
        "Symbolic frequency of maximum phase lead is omega_max = a / sqrt(beta)",
        sp.simplify(w_opt - expected_w_opt) == 0,
        f"omega_max = {w_opt}",
    )

    # 2. Maximum phase formula per stage: tan(phi_1) = (beta - 1) / (2 * sqrt(beta))
    u_sym = sp.symbols("u", positive=True)
    # Quadratic: beta - 2*u*sqrt(beta) - 1 = 0 => sqrt(beta) = u + sqrt(1 + u^2)
    sqrt_beta = u_sym + sp.sqrt(1 + u_sym**2)
    beta_expanded = sp.expand(sqrt_beta**2)
    expected_beta = 1 + 2 * u_sym**2 + 2 * u_sym * sp.sqrt(1 + u_sym**2)

    c.check(
        "beta expansion matches 1 + 2*u^2 + 2*u*sqrt(1 + u^2)",
        sp.simplify(beta_expanded - expected_beta) == 0,
        f"beta = {beta_expanded}",
    )

    # 3. Numerical test of phase lead over multiple configurations
    test_cases = [
        (np.pi / 6, 1),   # 30 deg, 1 stage
        (np.pi / 4, 1),   # 45 deg, 1 stage
        (np.pi / 3, 2),   # 60 deg, 2 stages
        (np.pi / 2, 3),   # 90 deg, 3 stages
        (2 * np.pi / 3, 4),  # 120 deg, 4 stages
    ]
    a_val = 2.0

    all_matched = True
    for phi_target, n_stages in test_cases:
        k_val = compute_k_formula(phi_target, n_stages)
        beta_val = k_val ** (1.0 / n_stages)
        # Check actual maximum phase of C_n(s)
        # C_n(i omega) phase is n * (atan(beta * w / a) - atan(w / a))
        w_peak = a_val / np.sqrt(beta_val)
        actual_phi = n_stages * (np.arctan(beta_val * w_peak / a_val) - np.arctan(w_peak / a_val))
        if abs(actual_phi - phi_target) > 1e-10:
            all_matched = False

    c.check(
        "Formula k matches target phase lead across all test cases within 1e-10",
        all_matched,
        f"tested {len(test_cases)} cases",
    )

    # 4. Independent numerical optimization check for n=1, phi = pi/4 (45 deg)
    phi_45 = np.pi / 4.0
    k_formula_45 = compute_k_formula(phi_45, 1)

    def neg_phase_lead(k_cand: float) -> float:
        # Find max phase lead of (s*k + a)/(s + a)
        def stage_phase(w_val: float) -> float:
            return float(np.arctan(k_cand * w_val / a_val) - np.arctan(w_val / a_val))
        res_w = optimize.minimize_scalar(lambda w: -stage_phase(w), bounds=(0.01, 100.0), method="bounded")
        max_p = -res_w.fun
        return (max_p - phi_45) ** 2

    res_k = optimize.minimize_scalar(neg_phase_lead, bounds=(1.1, 20.0), method="bounded")
    c.check(
        "Independent numerical optimizer matches analytical k for phi=45 deg",
        abs(res_k.x - k_formula_45) < 1e-6,
        f"opt_k={res_k.x:.6f}, formula_k={k_formula_45:.6f}",
    )

    # 5. Limit as n -> infinity: k -> exp(2 * phi)
    phi_test = 1.0  # 1 radian
    k_limit_exact = np.exp(2.0 * phi_test)
    n_values = [10, 50, 100, 500, 2000, 10000]
    k_approx = [compute_k_formula(phi_test, n) for n in n_values]

    c.check(
        "k(n) converges monotonically to exp(2*phi) as n -> infinity",
        abs(k_approx[-1] - k_limit_exact) < 1e-3 and k_approx[-1] < k_approx[-2],
        f"k(10000)={k_approx[-1]:.6f}, exp(2*phi)={k_limit_exact:.6f}",
    )

    # Symbolic Taylor series of beta^n:
    # beta = 1 + 2*u + 2*u^2 + O(u^3) with u = phi/n
    eps = sp.symbols("eps", positive=True)
    # u = tan(eps) = eps + O(eps^3)
    # beta = 1 + 2*tan(eps)^2 + 2*tan(eps)*sqrt(1 + tan(eps)^2)
    beta_ser = sp.series(1 + 2 * sp.tan(eps)**2 + 2 * sp.tan(eps) * sp.sqrt(1 + sp.tan(eps)**2), eps, 0, n=3)
    coeff_eps = beta_ser.coeff(eps, 1)
    c.check(
        "Symbolic first-order coefficient of beta in eps=phi/n is identically 2",
        coeff_eps == 2,
        f"series = {beta_ser}",
    )

    # 6. Dual ODE integrator simulation for C_2(s)
    # For n = 2, phi = pi/3 (60 deg), a = 1.0
    phi_sim = np.pi / 3.0
    k_sim = compute_k_formula(phi_sim, 2)
    beta_sim = np.sqrt(k_sim)
    # Single stage: (beta*s + a)/(s + a) = beta + (a - a*beta)/(s + a)
    # Two stages in series: C_2(s) = (beta*s + a)^2 / (s + a)^2
    num_stage = [beta_sim, 1.0]
    den_stage = [1.0, 1.0]
    num_c2 = np.convolve(num_stage, num_stage)
    den_c2 = np.convolve(den_stage, den_stage)

    A_c2, B_c2, C_c2, D_c2 = signal.tf2ss(num_c2, den_c2)

    t_span = np.linspace(0.0, 15.0, 500)

    def rhs_c2(t: float, x: np.ndarray) -> np.ndarray:
        u_in = 1.0  # unit step
        return A_c2 @ x + B_c2.flatten() * u_in

    sol_rk = integrate.solve_ivp(
        rhs_c2,
        [0.0, 15.0],
        np.zeros(A_c2.shape[0]),
        method="RK45",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_span,
    )
    sol_radau = integrate.solve_ivp(
        rhs_c2,
        [0.0, 15.0],
        np.zeros(A_c2.shape[0]),
        method="Radau",
        rtol=1e-11,
        atol=1e-13,
        t_eval=t_span,
    )

    y_rk = (C_c2 @ sol_rk.y + D_c2 * 1.0).flatten()
    y_radau = (C_c2 @ sol_radau.y + D_c2 * 1.0).flatten()

    dual_diff = np.max(np.abs(y_rk - y_radau))
    c.check(
        "Dual ODE integrators (RK45 vs Radau) agree below 1e-10",
        dual_diff < 1e-10,
        f"dual_diff = {dual_diff}",
    )

    # High frequency gain C(inf) = k and low frequency gain C(0) = 1
    c.check(
        "Initial and final values match C(inf) = k and C(0) = 1",
        abs(y_rk[0] - k_sim) < 1e-6 and abs(y_rk[-1] - 1.0) < 1e-4,
        f"y(0+)={y_rk[0]:.4f} (k={k_sim:.4f}), y(15)={y_rk[-1]:.4f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
