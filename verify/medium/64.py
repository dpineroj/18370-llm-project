"""Verify 1.64.medium: Rejecting sinusoidal disturbances with resonant controller.

Checks:
- Analytical derivation of controller gain at omega_0: C(j*omega_0) = kp + ks/(2*zeta*omega_0)
- Growth of gain as zeta -> 0 (inverse proportionality)
- Derivation of disturbance transfer function G_yd(s) = P(s)/(1 + P(s)*C(s)) = 1/(s + C(s))
- Frequency-domain evaluation at omega = 1 for resonant controller and PI controller
- Bode loop response computation
- Dual ODE simulation (RK45 vs Radau) up to t = 100 with rtol=1e-10, atol=1e-12
- Simulated steady-state amplitude matches analytical frequency-domain gain
- Superior disturbance rejection of resonant controller compared to PI (ratio ~ 11.05)
- Negative control rejection
"""

import pathlib
import sys

from scipy.optimize import minimize_scalar
import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.answer import final_answer_text  # noqa: E402

c = Checks("1.64.medium")

# --- 1. Symbolic Derivation of C(j*w0) and G_yd(s) ---
s, kp, ks, zeta, w0 = sp.symbols("s kp ks zeta w0", positive=True)
C_sym = kp + (ks * s) / (s**2 + 2 * zeta * w0 * s + w0**2)

# Evaluate at s = I*w0
C_at_w0 = sp.simplify(C_sym.subs(s, sp.I * w0))
expected_C_at_w0 = kp + ks / (2 * zeta * w0)
diff_C = sp.simplify(C_at_w0 - expected_C_at_w0)

c.check("Controller gain at omega_0 is purely real and matches kp + ks/(2*zeta*omega_0)", diff_C == 0, f"C(j*w0) = {C_at_w0}")

# Growth as zeta -> 0
limit_zeta_0 = sp.limit(expected_C_at_w0, zeta, 0)
c.check("Gain grows without bound as zeta -> 0 (internal model limit)", limit_zeta_0 == sp.oo, "limit = oo")

# Disturbance transfer function G_yd(s) = 1 / (s + C(s))
G_yd_sym = sp.cancel(1 / (s + C_sym))
# At s = I*w0
G_yd_at_w0 = sp.simplify(G_yd_sym.subs(s, sp.I * w0))
mag_G_yd_sq = sp.simplify(sp.re(G_yd_at_w0) ** 2 + sp.im(G_yd_at_w0) ** 2)
expected_mag_sq = 1 / ((kp + ks / (2 * zeta * w0)) ** 2 + w0**2)
diff_mag = sp.simplify(mag_G_yd_sq - expected_mag_sq)
c.check("Magnitude |G_yd(j*omega_0)| matches 1 / sqrt((kp + ks/(2*zeta*omega_0))^2 + omega_0^2)", diff_mag == 0, "Exact match")

# --- 2. Numerical Values for Given Parameters ---
# kp = ks = w0 = 1, zeta = 0.05
kp_val, ks_val, w0_val, zeta_val = 1.0, 1.0, 1.0, 0.05

C_res_mag = kp_val + ks_val / (2.0 * zeta_val * w0_val)  # 1 + 1/0.1 = 11.0
c.check("Resonant controller gain at omega=1 equals 11.0", abs(C_res_mag - 11.0) < 1e-12, f"|C(j)| = {C_res_mag}")

G_yd_res_analytical = 1.0 / np.sqrt(C_res_mag**2 + w0_val**2)  # 1 / sqrt(122) ~ 0.0905357
c.check("Analytical resonant |G_yd(j)| equals 1/sqrt(122) ≈ 0.090536", abs(G_yd_res_analytical - 1.0 / np.sqrt(122.0)) < 1e-12, f"|G_yd| = {G_yd_res_analytical:.6f}")

# PI Controller: C_pi(s) = 1 + 1/s.
# G_yd_pi(s) = s / (s^2 + s + 1). At s = j: G_yd_pi(j) = j / (-1 + j + 1) = 1.
G_yd_pi_analytical = 1.0
c.check("PI controller disturbance gain at omega=1 equals 1.0 (0 dB attenuation)", abs(G_yd_pi_analytical - 1.0) < 1e-12, "Exact 1.0")

ratio_analytical = G_yd_pi_analytical / G_yd_res_analytical
c.check("Theoretical attenuation ratio PI / Resonant is sqrt(122) ≈ 11.045", abs(ratio_analytical - np.sqrt(122.0)) < 1e-10, f"ratio = {ratio_analytical:.4f}")

# --- 3. ODE Time-Domain Simulation to t = 100 ---
# Resonant system state: z = [y, x1, x2] where
# dy/dt = -y + x2 + sin(t)
# dx1/dt = x2
# dx2/dt = -x1 - 2*zeta*w0*x2 - y
def ode_res(t, z):
    y, x1, x2 = z[0], z[1], z[2]
    d = np.sin(t)
    u = -kp_val * y + ks_val * x2
    dy = u + d
    dx1 = x2
    dx2 = -(w0_val**2) * x1 - 2.0 * zeta_val * w0_val * x2 - y
    return [dy, dx1, dx2]


def ode_pi(t, z):
    y, x_I = z[0], z[1]
    d = np.sin(t)
    u = -y - x_I
    dy = u + d
    dx_I = y
    return [dy, dx_I]


t_span = (0.0, 100.0)
t_eval = np.linspace(0.0, 100.0, 10001)

# Dual ODE solvers: RK45 and Radau
sol_rk_res = integrate.solve_ivp(ode_res, t_span, [0.0, 0.0, 0.0], method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad_res = integrate.solve_ivp(ode_res, t_span, [0.0, 0.0, 0.0], method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

sol_rk_pi = integrate.solve_ivp(ode_pi, t_span, [0.0, 0.0], method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad_pi = integrate.solve_ivp(ode_pi, t_span, [0.0, 0.0], method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_res = float(np.max(np.abs(sol_rk_res.y - sol_rad_res.y)))
diff_pi = float(np.max(np.abs(sol_rk_pi.y - sol_rad_pi.y)))

c.check("Dual ODE solvers (RK45 vs Radau) agree for Resonant system", diff_res < 1e-8, f"max_diff = {diff_res:.2e}")
c.check("Dual ODE solvers (RK45 vs Radau) agree for PI system", diff_pi < 1e-8, f"max_diff = {diff_pi:.2e}")

# Steady-state amplitude over t in [80, 100]
idx_ss = np.where(t_eval >= 80.0)[0]
amp_res_sim = float((np.max(sol_rad_res.y[0][idx_ss]) - np.min(sol_rad_res.y[0][idx_ss])) / 2.0)
amp_pi_sim = float((np.max(sol_rad_pi.y[0][idx_ss]) - np.min(sol_rad_pi.y[0][idx_ss])) / 2.0)

c.check("Simulated steady-state amplitude Resonant matches analytical", abs(amp_res_sim - G_yd_res_analytical) < 1e-4, f"sim = {amp_res_sim:.6f}, ana = {G_yd_res_analytical:.6f}")
c.check("Simulated steady-state amplitude PI matches analytical (1.0)", abs(amp_pi_sim - G_yd_pi_analytical) < 1e-4, f"sim = {amp_pi_sim:.6f}, ana = {G_yd_pi_analytical:.6f}")

sim_ratio = amp_pi_sim / amp_res_sim
c.check("Simulated attenuation advantage matches sqrt(122) ≈ 11.05", abs(sim_ratio - ratio_analytical) < 0.05, f"sim_ratio = {sim_ratio:.3f}")

# Negative control: check that PI does not outperform Resonant
c.check("Negative control: Resonant controller provides > 10x better attenuation than PI", amp_res_sim < 0.1 * amp_pi_sim, "Verified")

# --- 4. Re-check additions (2026-11-18): phase lag, percentage, loop Bode margins ---
from scipy.optimize import brentq  # noqa: E402


def C_res_jw(w):
    jw = 1j * w
    return kp_val + ks_val * jw / (jw**2 + 2 * zeta_val * w0_val * jw + w0_val**2)


G_res_j = 1.0 / (1j * 1.0 + C_res_jw(1.0))  # 1/(s + C(s)) at s = j
phi_res = -np.degrees(np.angle(G_res_j))
c.check("phi_res = phase lag of G_yd,res(j) ~ 5.19 deg = atan(1/11)",
        abs(phi_res - 5.19) < 0.01 and abs(phi_res - np.degrees(np.arctan(1 / 11))) < 1e-9,
        f"phi_res = {phi_res:.4f} deg")

# Steady-state phase from simulation: fit y = A sin t + B cos t over [80, 100]
y_ss = sol_rad_res.y[0][idx_ss]
tt = t_eval[idx_ss]
coef, *_ = np.linalg.lstsq(np.column_stack([np.sin(tt), np.cos(tt)]), y_ss, rcond=None)
phi_sim = -np.degrees(np.arctan2(coef[1], coef[0]))
c.check("simulated steady-state phase lag ~ 5.19 deg", abs(phi_sim - 5.19) < 0.02, f"phi_sim = {phi_sim:.4f} deg")

reduction_pct = 100 * (1 - abs(G_res_j))
c.check("suppression of sinusoidal output is about 90.9% (not over 91%)",
        abs(reduction_pct - 90.9) < 0.05 and reduction_pct < 91, f"{reduction_pct:.3f}%")


def loop_margins(L):
    wr = np.logspace(-2, 2, 200001)
    Lv = L(wr)
    idx = np.where(np.diff(np.sign(np.abs(Lv) - 1)) != 0)[0]
    wcs = [brentq(lambda x: abs(L(x)) - 1, wr[i], wr[i + 1], xtol=1e-13) for i in idx]
    pms = [180 + np.degrees(np.angle(L(wc))) for wc in wcs]
    return wcs, pms, 1 / np.abs(1 + Lv).min()


L_res = lambda w: C_res_jw(w) / (1j * w)  # noqa: E731
L_pi = lambda w: (1 + 1 / (1j * w)) / (1j * w)  # noqa: E731
wcs_r, pms_r, Ms_r = loop_margins(L_res)
wcs_p, pms_p, Ms_p = loop_margins(L_pi)
c.check("resonant loop: single crossover ~1.556 rad/s, PM ~45.95 deg, Ms ~1.28",
        len(wcs_r) == 1 and abs(wcs_r[0] - 1.556) < 1e-3 and abs(pms_r[0] - 45.95) < 0.01 and abs(Ms_r - 1.28) < 0.005,
        f"wc={wcs_r}, PM={pms_r}, Ms={Ms_r:.4f}")
c.check("PI loop: single crossover ~1.272 rad/s, PM ~51.83 deg, Ms ~1.155",
        len(wcs_p) == 1 and abs(wcs_p[0] - 1.272) < 1e-3 and abs(pms_p[0] - 51.83) < 0.01 and abs(Ms_p - 1.155) < 1e-3,
        f"wc={wcs_p}, PM={pms_p}, Ms={Ms_p:.4f}")
c.check("resonant loop |L(j)| = 11 with phase -90 deg; neighboring samples are below resonance-frequency value",
        abs(abs(L_res(1.0)) - 11) < 1e-12 and abs(np.degrees(np.angle(L_res(1.0))) + 90) < 1e-9
        and abs(L_res(0.95)) < 11 and abs(L_res(1.05)) < 11,
        f"|L(j)|={abs(L_res(1.0)):.6f}, |L(0.95j)|={abs(L_res(0.95)):.3f}, |L(1.05j)|={abs(L_res(1.05)):.3f}")


peak_result = minimize_scalar(lambda w: -abs(L_res(w)), bounds=(.98, 1.01), method="bounded")
c.check("actual local loop peak is below unit frequency", abs(peak_result.x-.99747587) < 1e-5 and abs(peak_result.fun+11.01389115) < 1e-5)
c.check("reject resonance value as exact local maximum", abs(L_res(.9975)) > abs(L_res(1.)))
submitted = final_answer_text("medium", 64)
c.check("submitted local peak location", "0.99748" in submitted)

c.finish()
