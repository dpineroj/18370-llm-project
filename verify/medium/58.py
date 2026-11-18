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


# --- Re-check additions (2026-11-18): fine-grid simulation of v, u, timing claims ---
from scipy.optimize import brentq  # noqa: E402

t_f = np.linspace(0.0, 20.0, 40001)


def simulate(R, aw):
    def f(t, z):
        y, x_I = z
        e = R - y
        v = e + x_I
        u = sat(v)
        return [u, e + (u - v) if aw else e]
    s = integrate.solve_ivp(f, t_span, [0.0, 0.0], t_eval=t_f, rtol=1e-10, atol=1e-12, max_step=0.01)
    y, x_I = s.y
    v = (R - y) + x_I
    return y, x_I, v, sat(v)


fine = {(R, aw): simulate(R, aw) for R in (1, 2, 3) for aw in (False, True)}


def last_time(mask):
    idx = np.where(mask)[0]
    return t_f[idx[-1]] if len(idx) else None


# R = 1: integrator peak time
y1, x1, v1, u1 = fine[(1, False)]
c.check("R=1: x_I peaks at t ~ 1.21 s (value 0.5463)",
        abs(t_f[np.argmax(x1)] - 1.21) < 0.01 and abs(x1.max() - 0.5463) < 1e-3,
        f"t={t_f[np.argmax(x1)]:.4f}, x_I max={x1.max():.5f}")
c.check("R=1: v_max = 1, u_min ~ -0.163", abs(v1.max() - 1) < 1e-6 and abs(u1.min() + 0.163) < 1e-3,
        f"vmax={v1.max():.6f}, umin={u1.min():.5f}")

# Overshoot percentages
for R, aw, os_claim in [(2, False, 52.86), (2, True, 23.34)]:
    yy = fine[(R, aw)][0]
    os_sim = 100 * (yy.max() - R) / R
    c.check(f"R={R} {'AW' if aw else 'ord'}: overshoot {os_claim}%", abs(os_sim - os_claim) < 0.006,
            f"sim={os_sim:.4f}%")

# Anti-windup desaturation times: roots of R - t = e^{-t}
for R in (2, 3):
    t_root = brentq(lambda t: R - t - np.exp(-t), 0.5, R)
    _, xa, va, ua = fine[(R, True)]
    t_sim = last_time(va > 1 + 1e-9)
    c.check(f"R={R} AW: leaves u=1 at root of R-t=e^-t (~{[None, None, 1.841, 2.947][R]})",
            abs(t_sim - t_root) < 2e-3 and abs(t_root - [None, None, 1.841, 2.947][R]) < 1e-3,
            f"root={t_root:.5f}, sim={t_sim:.4f}")

# R = 2 AW values at t = 2
_, xa2, va2, ua2 = fine[(2, True)]
i2 = int(np.argmin(np.abs(t_f - 2.0)))
c.check("R=2 AW: x_I(2) ~ 0.8545, v(2) ~ 0.8652 (not 1 - e^-2 = 0.8647)",
        abs(xa2[i2] - 0.8545) < 2e-4 and abs(va2[i2] - 0.8652) < 2e-4 and abs(xa2[i2] - (1 - np.exp(-2))) > 5e-4,
        f"x_I(2)={xa2[i2]:.5f}, v(2)={va2[i2]:.5f}")

# Ordinary PI: v_max = (R^2+1)/2, desaturation at 1+sqrt(3), 2+2sqrt(2)
for R, t_des_exact in [(2, 1 + np.sqrt(3)), (3, 2 + 2 * np.sqrt(2))]:
    _, xo, vo, uo = fine[(R, False)]
    c.check(f"R={R} ord: v_max = (R^2+1)/2 = {(R**2 + 1) / 2}", abs(vo.max() - (R**2 + 1) / 2) < 1e-4,
            f"vmax={vo.max():.5f}")
    t_sim = last_time(vo > 1 + 1e-9)
    c.check(f"R={R} ord: leaves u=1 at t = {t_des_exact:.4f}", abs(t_sim - t_des_exact) < 2e-3,
            f"sim={t_sim:.4f}")
    _, _, va, _ = fine[(R, True)]
    c.check(f"R={R} AW: v_max = R (at t=0)", abs(va.max() - R) < 1e-6 and np.argmax(va) == 0,
            f"vmax={va.max():.5f}")

# Negative-side control
_, _, vo2, uo2 = fine[(2, False)]
c.check("R=2 ord: u_min ~ -0.578 (no lower saturation)", abs(uo2.min() + 0.578) < 1e-3 and vo2.min() > -1,
        f"umin={uo2.min():.5f}")
_, _, vo3, uo3 = fine[(3, False)]
c.check("R=3 ord: v_min ~ -1.147 at t ~ 6.58, u hits -1",
        abs(vo3.min() + 1.147) < 1.5e-3 and abs(t_f[np.argmin(vo3)] - 6.58) < 0.01 and abs(uo3.min() + 1) < 1e-12,
        f"vmin={vo3.min():.5f} at t={t_f[np.argmin(vo3)]:.3f}, umin={uo3.min():.4f}")
neg = np.where(vo3 < -1)[0]
c.check("R=3 ord: lower saturation for t ~ 6.04..7.13 s",
        abs(t_f[neg[0]] - 6.04) < 0.01 and abs(t_f[neg[-1]] - 7.13) < 0.01,
        f"[{t_f[neg[0]]:.3f}, {t_f[neg[-1]]:.3f}]")
for R, umin_claim in [(2, -0.255), (3, -0.283)]:
    _, _, va, ua = fine[(R, True)]
    c.check(f"R={R} AW: u_min ~ {umin_claim}, lower limit never reached",
            abs(ua.min() - umin_claim) < 1e-3 and va.min() > -1, f"umin={ua.min():.5f}")

c.finish()
