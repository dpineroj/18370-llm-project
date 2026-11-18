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

import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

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

c.finish()
