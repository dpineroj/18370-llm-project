"""Verification script for Problem 1.57.hard: Windup protection by conditional integration.

System:
dx1/dt = u, u = sat_1(e + x2), e = r - x1.
dx2/dt = e if |e| < 1 else 0.
Under constant reference r, coordinates (e, x2):
de/dt = -sat_1(e + x2)
dx2/dt = e if |e| < 1 else 0.

Verifies:
1. Linearized stability of the origin (stable focus).
2. Spurious non-isolated equilibrium sets on rays e + x2 = 0 with |e| >= 1.
3. Analytical solutions in unsaturated exterior strip.
4. Divergent trajectory modes (|e| -> inf).
5. Basin of attraction trapping to spurious equilibria.
6. Dual ODE integrator comparison (RK45 vs Radau).
7. Phase portrait plot generation.
"""

from __future__ import annotations

import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import integrate  # noqa: E402

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402


def dynamics(t: float, state: np.ndarray) -> np.ndarray:
    e, x2 = state[0], state[1]
    u = np.clip(e + x2, -1.0, 1.0)
    de = -u
    dx2 = e if abs(e) < 1.0 else 0.0
    return np.array([de, dx2])


def main() -> None:
    c = Checks("1.57.hard")

    # 1. Linear dynamics around origin
    # In interior unsat region: de/dt = -e - x2, dx2/dt = e
    A = np.array([[-1.0, -1.0], [1.0, 0.0]])
    eigvals = np.linalg.eigvals(A)
    # Roots of s^2 + s + 1 = 0: -0.5 +/- i * sqrt(3)/2
    c.check(
        "Origin linearized eigenvalues are -0.5 +/- i*sqrt(3)/2",
        all(abs(ev.real - (-0.5)) < 1e-12 for ev in eigvals)
        and all(abs(abs(ev.imag) - np.sqrt(3.0) / 2.0) < 1e-12 for ev in eigvals),
        f"eigvals = {eigvals}",
    )

    # 2. Spurious equilibrium verification
    # Along e + x2 = 0 for |e| >= 1, both de/dt = 0 and dx2/dt = 0
    test_e_eq = np.array([1.0, 1.5, 2.0, 5.0, -1.0, -2.5, -4.0])
    max_deriv_norm = 0.0
    for e_val in test_e_eq:
        deriv = dynamics(0.0, np.array([e_val, -e_val]))
        norm = np.linalg.norm(deriv)
        if norm > max_deriv_norm:
            max_deriv_norm = norm

    c.check(
        "Rays e + x2 = 0 with |e| >= 1 are non-isolated equilibrium sets",
        max_deriv_norm < 1e-14,
        f"max deriv norm = {max_deriv_norm}",
    )

    # 3. Analytical convergence in unsaturated exterior region
    # For e(0) >= 1 and -e(0) - 1 < x2(0) < 1 - e(0):
    # e(t) = (e(0) + x2) * exp(-t) - x2, x2(t) = x2(0)
    # Final equilibrium is (-x2(0), x2(0))
    e0, x20 = 2.0, -1.5
    t_span = np.linspace(0.0, 15.0, 200)
    sol_ext = integrate.solve_ivp(
        dynamics,
        [0.0, 15.0],
        [e0, x20],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_span,
    )
    e_analytic = (e0 + x20) * np.exp(-t_span) - x20
    max_ana_diff = np.max(np.abs(sol_ext.y[0] - e_analytic))
    x2_const_diff = np.max(np.abs(sol_ext.y[1] - x20))

    c.check(
        "Exterior horizontal trajectory matches analytical exponential decay",
        max_ana_diff < 1e-9 and x2_const_diff < 1e-12,
        f"diff={max_ana_diff}, x2_drift={x2_const_diff}",
    )
    c.check(
        "Trajectory converges to spurious equilibrium (1.5, -1.5)",
        abs(sol_ext.y[0, -1] - 1.5) < 1e-4 and abs(sol_ext.y[1, -1] - (-1.5)) < 1e-12,
        f"final=({sol_ext.y[0, -1]:.4f}, {sol_ext.y[1, -1]:.4f})",
    )

    # 4. Global attraction to spurious equilibrium for x2 <= -1 and e >= 1
    # Even if initially saturated at u = -1 (e + x2 < -1), de/dt = +1 increases e until
    # e + x2 >= -1, entering the unsaturated strip and converging to (-x2, x2) = (4.0, -4.0).
    sol_sat_conv = integrate.solve_ivp(
        dynamics,
        [0.0, 15.0],
        [2.0, -4.0],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
    )
    c.check(
        "Trajectory initially saturated at u=-1 enters linear band and converges to (4.0, -4.0)",
        abs(sol_sat_conv.y[0, -1] - 4.0) < 1e-4 and abs(sol_sat_conv.y[1, -1] - (-4.0)) < 1e-12,
        f"final = ({sol_sat_conv.y[0, -1]:.4f}, {sol_sat_conv.y[1, -1]:.4f})",
    )

    # 5. Local basin vs spurious trap from within interior band
    # From (0.5, 0.5): converges to (0, 0)
    sol_local = integrate.solve_ivp(
        dynamics,
        [0.0, 25.0],
        [0.5, 0.5],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
    )
    c.check(
        "Small perturbation converges to origin (0, 0)",
        np.linalg.norm(sol_local.y[:, -1]) < 1e-4,
        f"final norm={np.linalg.norm(sol_local.y[:, -1]):.6f}",
    )

    # From (0.0, 2.0): exits |e| < 1 and converges to false equilibrium (-1.3827, 1.3827)
    sol_trap = integrate.solve_ivp(
        dynamics,
        [0.0, 25.0],
        [0.0, 2.0],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
    )
    final_e_trap = sol_trap.y[0, -1]
    final_x2_trap = sol_trap.y[1, -1]
    c.check(
        "Medium initial integrator offset gets trapped on false equilibrium line",
        abs(final_e_trap + final_x2_trap) < 1e-4 and abs(final_e_trap) > 1.0,
        f"final = ({final_e_trap:.4f}, {final_x2_trap:.4f})",
    )

    # 6. Dual ODE integrators: RK45 vs Radau on smooth local convergence
    t_eval_dual = np.linspace(0.0, 15.0, 300)
    sol_rk = integrate.solve_ivp(
        dynamics,
        [0.0, 15.0],
        [0.4, 0.2],
        method="RK45",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_eval_dual,
    )
    sol_radau = integrate.solve_ivp(
        dynamics,
        [0.0, 15.0],
        [0.4, 0.2],
        method="Radau",
        rtol=1e-10,
        atol=1e-12,
        t_eval=t_eval_dual,
    )
    dual_diff = np.max(np.abs(sol_rk.y - sol_radau.y))
    c.check(
        "Dual ODE integrators agree on interior spiral (diff < 1e-8)",
        dual_diff < 1e-8,
        f"dual_diff = {dual_diff}",
    )

    # 7. Generate phase portrait figure
    fig, ax = plt.subplots(figsize=(8, 7))

    e_grid, x2_grid = np.meshgrid(np.linspace(-3.5, 3.5, 25), np.linspace(-3.5, 3.5, 25))
    de_grid = np.zeros_like(e_grid)
    dx2_grid = np.zeros_like(x2_grid)

    for i in range(e_grid.shape[0]):
        for j in range(e_grid.shape[1]):
            pt = np.array([e_grid[i, j], x2_grid[i, j]])
            der = dynamics(0.0, pt)
            de_grid[i, j] = der[0]
            dx2_grid[i, j] = der[1]

    # Streamplot
    ax.streamplot(e_grid, x2_grid, de_grid, dx2_grid, color="gray", density=1.2, linewidth=0.8)

    # Plot switching lines and equilibrium sets
    ax.axvline(1.0, color="blue", linestyle="--", alpha=0.7, label="|e| = 1 boundaries")
    ax.axvline(-1.0, color="blue", linestyle="--", alpha=0.7)

    # False equilibrium rays
    e_pos_ray = np.linspace(1.0, 3.5, 100)
    ax.plot(e_pos_ray, -e_pos_ray, "r-", linewidth=2.5, label="Spurious equilibria (e + x2 = 0, |e| >= 1)")
    e_neg_ray = np.linspace(-3.5, -1.0, 100)
    ax.plot(e_neg_ray, -e_neg_ray, "r-", linewidth=2.5)

    # Origin
    ax.plot(0, 0, "go", markersize=8, label="Intended equilibrium (0, 0)")

    # Sample trajectories
    trajectories = [
        [0.5, 0.5],
        [0.0, 2.0],
        [2.0, -1.5],
        [2.5, 0.5],
        [-2.0, 1.5],
        [1.5, -3.0],
    ]
    colors = ["darkgreen", "purple", "orange", "cyan", "brown", "magenta"]
    for ic, col in zip(trajectories, colors, strict=True):
        sol = integrate.solve_ivp(dynamics, [0, 20], ic, method="RK45", rtol=1e-8, atol=1e-10, t_eval=np.linspace(0, 20, 400))
        ax.plot(sol.y[0], sol.y[1], color=col, linewidth=1.5, label=f"IC {ic}")
        ax.plot(ic[0], ic[1], "o", color=col, markersize=5)

    ax.set_xlim([-3.5, 3.5])
    ax.set_ylim([-3.5, 3.5])
    ax.set_xlabel("Tracking Error $e = r - x_1$")
    ax.set_ylabel("Integrator State $x_2$")
    ax.set_title("Phase Portrait: PI Control with Conditional Integration")
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(True, alpha=0.3)

    plot_path = pathlib.Path(__file__).resolve().parent / "plots" / "57_phase_portrait.png"
    fig.savefig(plot_path, dpi=200, bbox_inches="tight")
    plt.close(fig)

    c.check(
        "Phase portrait plot file generated successfully",
        plot_path.exists() and plot_path.stat().st_size > 1000,
        f"file size = {plot_path.stat().st_size} bytes",
    )

    # Re-check (2026-11-18): spiral direction and shape of the basin of the origin.
    sol_dir = integrate.solve_ivp(dynamics, (0.0, 3.0), [0.1, 0.0], max_step=0.01, rtol=1e-10, atol=1e-12)
    ang = np.unwrap(np.arctan2(sol_dir.y[1], sol_dir.y[0]))
    f_at = dynamics(0.0, np.array([0.1, 0.0]))
    c.check(
        "Spiral around origin is counterclockwise in (e, x2)",
        bool(ang[-1] - ang[0] > 1.0 and f_at[0] < 0 and f_at[1] > 0),
        f"field at (0.1,0) = {f_at}, angle change over 3 s = {ang[-1] - ang[0]:.3f} rad",
    )

    def final_state(ic, t_end=120.0):
        sol = integrate.solve_ivp(dynamics, (0.0, t_end), ic, max_step=0.01, rtol=1e-9, atol=1e-11)
        return sol.y[:, -1]

    far_ics = [(10.0, 0.0), (10.0, 0.9), (10.0, -0.9), (-10.0, 0.5)]
    far_final = [float(np.linalg.norm(final_state(ic))) for ic in far_ics]
    c.check(
        "Basin is unbounded in e: (10,0), (10,+-0.9), (-10,0.5) converge to origin",
        all(v < 1e-6 for v in far_final),
        f"final norms = {far_final}",
    )

    lo, hi = 1.5, 2.0
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        if np.linalg.norm(final_state((0.0, mid), t_end=60.0)) < 1e-3:
            lo = mid
        else:
            hi = mid
    c.check(
        "Basin limited in x2: threshold on e = 0 is about |x2| = 1.879",
        bool(abs(0.5 * (lo + hi) - 1.879) < 0.005),
        f"threshold in [{lo:.4f}, {hi:.4f}]",
    )

    c.finish()


if __name__ == "__main__":
    main()
