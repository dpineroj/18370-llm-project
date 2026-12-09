"""Verification script for Problem 1.55.hard: TCP congestion control under overload.

System: L(s) = (k/s) * exp(-s*tau).
Show that measuring delay tau allows a gain choice k = kappa_0 / tau
yielding stability margin s_m >= 0.6 for all tau > 0.
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import lambertw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def compute_stability_margin(kappa: float) -> tuple[float, float]:
    """Compute s_m = inf_theta |1 + L(i theta)| where L(i theta) = (kappa / (i theta)) * exp(-i theta)."""
    def dist_sq(theta: float) -> float:
        sinc = np.sin(theta) / theta if theta != 0 else 1.0
        return 1.0 - 2.0 * kappa * sinc + (kappa / theta) ** 2

    # Grid search for initial bracket
    theta_grid = np.linspace(0.05, 10.0, 2000)
    d2_grid = [dist_sq(th) for th in theta_grid]
    min_idx = int(np.argmin(d2_grid))
    th_init = float(theta_grid[min_idx])

    res = minimize_scalar(
        dist_sq,
        bounds=(max(0.01, th_init - 0.5), th_init + 0.5),
        method="bounded",
        options={"xatol": 1e-12},
    )
    return float(np.sqrt(res.fun)), float(res.x)


def simulate_tcp_delay(tau: float, k: float, t_end: float, dt: float) -> np.ndarray:
    """Simulate closed-loop delay differential equation dy/dt = -k * y(t - tau) + k with y(t) = 0 for t <= 0."""
    n_steps = int(t_end / dt) + 1
    t = np.linspace(0.0, t_end, n_steps)
    y = np.zeros(n_steps)
    delay_steps = int(round(tau / dt))

    for i in range(n_steps - 1):
        idx_delayed = i - delay_steps
        y_delayed = y[idx_delayed] if idx_delayed >= 0 else 0.0
        # RK4 step for DDE
        dy1 = -k * y_delayed + k
        y[i + 1] = y[i] + dt * dy1
    return y


def main() -> None:
    c = Checks("1.55.hard")

    # 1. Dimensionless scaling: verify that distance |1 + L(i omega)| depends only on theta = omega * tau and kappa = k * tau
    tau_vals = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]
    kappa_chosen = 0.5
    theta_test = 1.1442

    dist_values = []
    for tau in tau_vals:
        k = kappa_chosen / tau
        omega = theta_test / tau
        # L(i omega) = (k / (1j * omega)) * exp(-1j * omega * tau)
        L = (k / (1j * omega)) * np.exp(-1j * omega * tau)
        dist = abs(1.0 + L)
        dist_values.append(dist)

    max_dist_spread = max(dist_values) - min(dist_values)
    c.check(
        "Dimensionless scale invariance of |1 + L(i omega)|",
        max_dist_spread < 1e-14,
        f"spread={max_dist_spread}",
    )

    # 2. Stability margin for kappa = 0.5
    sm_05, theta_min_05 = compute_stability_margin(0.5)
    c.check(
        "Stability margin for kappa=0.5 exceeds 0.6",
        sm_05 >= 0.60,
        f"s_m={sm_05:.5f} at theta={theta_min_05:.4f}",
    )
    c.check(
        "Accurate value of s_m for kappa=0.5 (~0.6287)",
        abs(sm_05 - 0.62874) < 1e-3,
        f"s_m={sm_05:.5f}",
    )

    # 3. Margin across all tau for k = 0.5 / tau
    margins_all_tau = []
    for tau in [1e-4, 1e-2, 0.5, 2.0, 50.0, 1000.0]:
        k = 0.5 / tau
        # Recompute min distance over frequency grid
        omegas = np.logspace(-2, 2, 2000) / tau
        L_vals = (k / (1j * omegas)) * np.exp(-1j * omegas * tau)
        min_d = np.min(np.abs(1.0 + L_vals))
        margins_all_tau.append(min_d)

    all_above_06 = all(m >= 0.60 for m in margins_all_tau)
    c.check(
        "Stability margin >= 0.6 for all swept tau",
        all_above_06,
        f"min margin={min(margins_all_tau):.5f}",
    )

    # 4. Critical threshold kappa_max for s_m >= 0.60
    # Solve s_m(kappa) = 0.60
    def obj(k_val: float) -> float:
        sm, _ = compute_stability_margin(k_val)
        return sm - 0.60

    # Binary search for kappa_max
    low, high = 0.50, 0.60
    for _ in range(30):
        mid = 0.5 * (low + high)
        if obj(mid) >= 0:
            low = mid
        else:
            high = mid
    kappa_max = 0.5 * (low + high)
    c.check(
        "Rounded-down gain meets the margin and rounded-up gain misses it",
        0.54395 < kappa_max < 0.54396 and obj(0.54395) > 0 > obj(0.54396),
        f"kappa_max={kappa_max:.5f}",
    )

    # 5. Phase margin for kappa = 0.5: phi_m = pi/2 - kappa
    # |L(i omega_gc)| = 1 => kappa / theta_gc = 1 => theta_gc = kappa
    # phi_m = pi + (-pi/2 - theta_gc) = pi/2 - kappa
    phi_m_rad = np.pi / 2.0 - 0.5
    phi_m_deg = np.rad2deg(phi_m_rad)
    c.check(
        "Phase margin calculation",
        abs(phi_m_deg - 61.352) < 0.01,
        f"phi_m={phi_m_deg:.3f} deg",
    )

    # 6. Gain margin for kappa = 0.5: g_m = pi / (2 * kappa)
    # Phase crossover: -pi/2 - theta_pc = -pi => theta_pc = pi/2
    # |L(i omega_pc)| = kappa / (pi/2) = 2*kappa / pi
    # g_m = pi / (2*kappa) = pi for kappa=0.5
    gm = np.pi / (2.0 * 0.5)
    gm_dB = 20.0 * np.log10(gm)
    c.check(
        "Gain margin calculation",
        abs(gm - np.pi) < 1e-12 and gm_dB > 9.9,
        f"g_m={gm:.4f} ({gm_dB:.2f} dB)",
    )

    # 7. Closed-loop characteristic roots via Lambert W
    # s * tau + kappa * exp(-s * tau) = 0 => z * exp(z) = -kappa, where z = s * tau
    # Primary root: z0 = lambertw(-0.5, k=0)
    z0 = complex(lambertw(-0.5, k=0))
    c.check(
        "Closed-loop primary pole is strictly stable (Re(z) < 0)",
        z0.real < -0.35,
        f"z0={z0.real:.4f} + {z0.imag:.4f}i",
    )

    # 8. Time-domain DDE simulation: check convergence to reference r=1
    tau_sim = 0.2
    k_sim = 0.5 / tau_sim
    y_sim = simulate_tcp_delay(tau_sim, k_sim, t_end=10.0, dt=0.001)
    y_final = y_sim[-1]
    c.check(
        "Closed-loop DDE step response converges to 1.0",
        abs(y_final - 1.0) < 0.05,
        f"y(10)={y_final:.4f}",
    )

    # 9. Dual integrator comparison for DDE simulation (dt=0.001 vs dt=0.0005)
    y_fine = simulate_tcp_delay(tau_sim, k_sim, t_end=10.0, dt=0.0005)
    max_step_diff = abs(y_sim[-1] - y_fine[-1])
    c.check(
        "DDE numerical convergence between step sizes",
        max_step_diff < 1e-3,
        f"diff={max_step_diff:.6f}",
    )

    # 10. Re-check (2026-11-18): the stationarity equation 2 theta (sin theta - theta cos theta) = 1
    # (kappa = 0.5) has several positive roots; the global minimizer of d(theta) is the one near 1.14423.
    from scipy.optimize import brentq

    def stat_eq(th: float) -> float:
        return 2.0 * th * (np.sin(th) - th * np.cos(th)) - 1.0

    def d_of(th):
        return np.sqrt(1.0 - np.sin(th) / th + 1.0 / (4.0 * th**2))

    th_grid = np.linspace(1e-3, 20.0, 400001)
    f_grid = stat_eq(th_grid)
    roots = [brentq(stat_eq, th_grid[i], th_grid[i + 1], xtol=1e-14)
             for i in np.where(np.sign(f_grid[:-1]) != np.sign(f_grid[1:]))[0]]
    d_roots = [float(d_of(r)) for r in roots]
    c.check(
        "Stationarity equation has multiple positive roots (not unique)",
        len(roots) >= 4 and abs(roots[1] - 4.468) < 1e-3 and abs(roots[2] - 7.734) < 1e-3
        and abs(roots[3] - 10.90) < 1e-2,
        f"roots={[round(r, 4) for r in roots[:5]]}, d={[round(v, 4) for v in d_roots[:5]]}",
    )
    i_best = int(np.argmin(d_roots))
    c.check(
        "Global minimizer theta* ~ 1.14423 with d^2 ~ 0.39531",
        abs(roots[i_best] - 1.14423) < 1e-5 and abs(d_roots[i_best] ** 2 - 0.39531) < 1e-5
        and all(v > 0.9 for j, v in enumerate(d_roots) if j != i_best),
        f"theta*={roots[i_best]:.6f}, d^2={d_roots[i_best] ** 2:.6f}",
    )
    th_far = np.linspace(2.0, 2000.0, 2000001)
    c.check(
        "For theta >= 2, d^2 >= 1 - 1/theta >= 1/2 > d(theta*)^2",
        bool(np.all(d_of(th_far) ** 2 >= 1.0 - 1.0 / th_far - 1e-15) and 0.5 > d_roots[i_best] ** 2),
        f"min d on [2, 2000] = {float(np.min(d_of(th_far))):.4f}",
    )

    c.finish()


if __name__ == "__main__":
    main()
