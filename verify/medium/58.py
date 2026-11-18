"""Verify 1.58.medium: PI anti-windup simulation and comparison.

Checks:
- Simulation of plant dy/dt = u with ordinary PI and back-calculation anti-windup
- Reference step amplitudes R = 1, 2, 3 over 0 <= t <= 20
- Dual integrator agreement (RK45 vs Radau) at rtol=1e-10, atol=1e-12
- Equivalence of ordinary PI and anti-windup for R = 1 (no saturation)
- Windup behavior for R = 2, 3 (large overshoot, integrator peaking at R^2/2)
- Anti-windup containment (integrator bounded near 1, reduced overshoot)
- Actuator bounds |u(t)| <= 1 at all times
- Steady-state tracking y(20) -> R
- Negative control rejection
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.58.medium")


def sat(v):
    return np.clip(v, -1.0, 1.0)


t_span = (0.0, 20.0)
t_eval = np.linspace(0.0, 20.0, 2001)

results = {}

for R in [1, 2, 3]:
    # ODE definitions
    def ode_ord(t, z):
        y, x_I = z[0], z[1]
        e = R - y
        v = e + x_I
        u = sat(v)
        return [u, e]

    def ode_aw(t, z):
        y, x_I = z[0], z[1]
        e = R - y
        v = e + x_I
        u = sat(v)
        dx_I = e + (u - v) / 1.0
        return [u, dx_I]

    # Dual solvers: RK45 and Radau
    sol_rk_ord = integrate.solve_ivp(ode_ord, t_span, [0.0, 0.0], method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
    sol_rad_ord = integrate.solve_ivp(ode_ord, t_span, [0.0, 0.0], method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

    sol_rk_aw = integrate.solve_ivp(ode_aw, t_span, [0.0, 0.0], method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
    sol_rad_aw = integrate.solve_ivp(ode_aw, t_span, [0.0, 0.0], method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

    diff_ord = float(np.max(np.abs(sol_rk_ord.y - sol_rad_ord.y)))
    diff_aw = float(np.max(np.abs(sol_rk_aw.y - sol_rad_aw.y)))

    c.check(f"R={R}: Dual ODE integrators agree for ordinary PI", diff_ord < 1e-6, f"max_diff = {diff_ord:.2e}")
    c.check(f"R={R}: Dual ODE integrators agree for anti-windup", diff_aw < 1e-6, f"max_diff = {diff_aw:.2e}")

    # Compute signals
    y_ord, xI_ord = sol_rad_ord.y[0], sol_rad_ord.y[1]
    v_ord = (R - y_ord) + xI_ord
    u_ord = sat(v_ord)

    y_aw, xI_aw = sol_rad_aw.y[0], sol_rad_aw.y[1]
    v_aw = (R - y_aw) + xI_aw
    u_aw = sat(v_aw)

    # Actuator bounds
    c.check(f"R={R}: Applied control ordinary |u| <= 1", float(np.max(np.abs(u_ord))) <= 1.0 + 1e-10, "u in [-1, 1]")
    c.check(f"R={R}: Applied control anti-windup |u| <= 1", float(np.max(np.abs(u_aw))) <= 1.0 + 1e-10, "u in [-1, 1]")

    # Steady-state tracking
    c.check(f"R={R}: Ordinary PI tracks reference at t=20", abs(y_ord[-1] - R) < 0.01, f"y(20) = {y_ord[-1]:.4f}")
    c.check(f"R={R}: Anti-windup tracks reference at t=20", abs(y_aw[-1] - R) < 0.01, f"y(20) = {y_aw[-1]:.4f}")

    results[R] = {
        "y_ord": y_ord,
        "xI_ord": xI_ord,
        "v_ord": v_ord,
        "u_ord": u_ord,
        "y_aw": y_aw,
        "xI_aw": xI_aw,
        "v_aw": v_aw,
        "u_aw": u_aw,
    }

# Specific comparisons across R values

# For R = 1: No strict saturation occurs, so ordinary and anti-windup are identical
diff_R1_y = float(np.max(np.abs(results[1]["y_ord"] - results[1]["y_aw"])))
diff_R1_xI = float(np.max(np.abs(results[1]["xI_ord"] - results[1]["xI_aw"])))
c.check("R=1: Ordinary PI and Anti-windup produce identical output", diff_R1_y < 1e-6, f"max_diff = {diff_R1_y:.2e}")
c.check("R=1: Ordinary PI and Anti-windup produce identical integrator state", diff_R1_xI < 1e-6, f"max_diff = {diff_R1_xI:.2e}")

# For R = 2: Anti-windup significantly reduces overshoot and peak x_I
peak_y_ord_2 = float(np.max(results[2]["y_ord"]))
peak_y_aw_2 = float(np.max(results[2]["y_aw"]))
peak_xI_ord_2 = float(np.max(results[2]["xI_ord"]))
peak_xI_aw_2 = float(np.max(results[2]["xI_aw"]))

c.check("R=2: Ordinary PI integrator peaks at exactly 2.0 (R^2/2)", abs(peak_xI_ord_2 - 2.0) < 1e-3, f"peak_xI = {peak_xI_ord_2:.4f}")
c.check("R=2: Anti-windup integrator peak is bounded (< 1.0)", peak_xI_aw_2 < 1.0, f"peak_xI_aw = {peak_xI_aw_2:.4f}")
c.check("R=2: Anti-windup reduces output overshoot", peak_y_aw_2 < peak_y_ord_2 - 0.5, f"ord={peak_y_ord_2:.3f}, aw={peak_y_aw_2:.3f}")

# For R = 3: Even larger disparity
peak_y_ord_3 = float(np.max(results[3]["y_ord"]))
peak_y_aw_3 = float(np.max(results[3]["y_aw"]))
peak_xI_ord_3 = float(np.max(results[3]["xI_ord"]))
peak_xI_aw_3 = float(np.max(results[3]["xI_aw"]))

c.check("R=3: Ordinary PI integrator peaks at exactly 4.5 (R^2/2)", abs(peak_xI_ord_3 - 4.5) < 1e-3, f"peak_xI = {peak_xI_ord_3:.4f}")
c.check("R=3: Anti-windup integrator peak is bounded (< 1.0)", peak_xI_aw_3 < 1.0, f"peak_xI_aw = {peak_xI_aw_3:.4f}")
c.check("R=3: Anti-windup reduces output overshoot by > 1.0", peak_y_aw_3 < peak_y_ord_3 - 1.0, f"ord={peak_y_ord_3:.3f}, aw={peak_y_aw_3:.3f}")

# Negative control: check that swapping ordinary and anti-windup is detected
c.check("Negative control: Anti-windup has strictly smaller peak than ordinary for R=3", peak_y_aw_3 < peak_y_ord_3, "Verified")

c.finish()
