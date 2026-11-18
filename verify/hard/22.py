"""Verification for Hard 22:
Nevanlinna-Pick interpolation:
Nodes s1=1 (w1=2), s2=2 (w2=10) in RHP.
Find smallest gamma and extremal rational interpolant G in S_c.

Checks:
- Pick matrix positive semidefiniteness condition:
  Pi_11 = (gamma^2 - 4)/2 >= 0
  Pi_22 = (gamma^2 - 100)/4 >= 0
  det(Pi) = (gamma^2 - 4)(gamma^2 - 100)/8 - (gamma^2 - 20)^2 / 9 >= 0
- Exact root of det(Pi) = 0: gamma^2 = 308 + 48*sqrt(41)
- Denesting of gamma: gamma = 12 + 2*sqrt(41)
- Pole of extremal interpolant alpha = (sqrt(41) - 3)/4 > 0 (stable LHP pole at -alpha)
- Interpolation check: G(1) = 2.0 exactly
- Interpolation check: G(2) = 10.0 exactly
- H-infinity norm check: |G(jw)| = gamma for all w, ||G||_inf = gamma exactly
- Dual ODE simulation of G(s) step response (RK45 vs Radau at rtol=1e-10, atol=1e-12)
- Negative control: rejecting any gamma < 12 + 2*sqrt(41)
"""

import pathlib
import sys

import numpy as np
import scipy.integrate as integrate
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.22.hard")

# 1. Exact Symbolic Formulation
s1, w1 = sp.Integer(1), sp.Integer(2)
s2, w2 = sp.Integer(2), sp.Integer(10)

x = sp.Symbol("x", positive=True)  # x = gamma^2
Pi11 = (x - w1**2) / (s1 + s1)
Pi22 = (x - w2**2) / (s2 + s2)
Pi12 = (x - w1 * w2) / (s1 + s2)

det_Pi = sp.simplify(Pi11 * Pi22 - Pi12**2)
poly_x = sp.Poly(sp.expand(72 * det_Pi), x)
c.check("det_poly_coeffs", bool(poly_x.all_coeffs() == [1, -616, 400]), "72*det(Pi) = x^2 - 616x + 400")

# Solve x^2 - 616x + 400 = 0
x_roots = sp.solve(poly_x, x)
x_large = sp.simplify(max(x_roots, key=lambda r: float(r)))
c.check("x_large_symbolic", bool(sp.simplify(x_large - (308 + 48 * sp.sqrt(41))) == 0), "x_large = 308 + 48*sqrt(41)")

# Verify denesting: (12 + 2*sqrt(41))^2 = 308 + 48*sqrt(41)
gamma_exact = 12 + 2 * sp.sqrt(41)
c.check("denesting_exact", bool(sp.simplify(sp.expand(gamma_exact**2) - x_large) == 0), "(12 + 2*sqrt(41))^2 = 308 + 48*sqrt(41)")

gamma_val = float(gamma_exact)
c.check("gamma_val_pos", bool(gamma_val > 10.0), f"gamma = {gamma_val:.6f} > 10")

# 2. Extremal interpolant parameters
alpha_sym = (sp.sqrt(41) - 3) / 4
alpha_val = float(alpha_sym)
c.check("alpha_positive", bool(alpha_val > 0.0), f"alpha = {alpha_val:.6f} > 0 (stable pole at -alpha)")

# G(s) = gamma * (s - alpha) / (s + alpha)
# Check G(1) and G(2) symbolically
G1_sym = sp.simplify(gamma_exact * (1 - alpha_sym) / (1 + alpha_sym))
G2_sym = sp.simplify(gamma_exact * (2 - alpha_sym) / (2 + alpha_sym))

c.check("G1_exact_symbolic", bool(G1_sym == 2), f"G(1) = {G1_sym} (expected 2)")
c.check("G2_exact_symbolic", bool(G2_sym == 10), f"G(2) = {G2_sym} (expected 10)")

# 3. Numerical Frequency Response and H-infinity Norm
w_grid = np.logspace(-3, 4, 10000)
# G(jw) = gamma * (jw - alpha) / (jw + alpha)
G_jw = gamma_val * (1j * w_grid - alpha_val) / (1j * w_grid + alpha_val)
mags = np.abs(G_jw)

# All-pass property: |G(jw)| = gamma for all w
max_mag = float(np.max(mags))
min_mag = float(np.min(mags))
c.check(
    "all_pass_flat",
    bool(np.isclose(max_mag, gamma_val, atol=1e-8) and np.isclose(min_mag, gamma_val, atol=1e-8)),
    f"|G(jw)| identically {gamma_val:.6f}",
)
c.check("norm_equals_gamma", bool(np.isclose(max_mag, gamma_val, atol=1e-8)), "||G||_inf = gamma")


# 4. Pick Matrix Positivity at gamma and Negativity below gamma
def pick_matrix(g_in):
    return np.array([
        [(g_in**2 - 4.0) / 2.0, (g_in**2 - 20.0) / 3.0],
        [(g_in**2 - 20.0) / 3.0, (g_in**2 - 100.0) / 4.0],
    ])


eig_at_gamma = np.linalg.eigvalsh(pick_matrix(gamma_val))
c.check("pick_psd_at_gamma", bool(eig_at_gamma[0] >= -1e-8 and eig_at_gamma[1] > 0), f"Pick matrix eigenvalues at gamma: {eig_at_gamma}")

eig_below_gamma = np.linalg.eigvalsh(pick_matrix(gamma_val - 0.01))
c.check(
    "pick_not_psd_below_gamma",
    bool(eig_below_gamma[0] < -1e-3),
    f"Smallest eigenvalue below gamma is negative: {eig_below_gamma[0]:.4e}",
)

# 5. Dual ODE simulation of G(s) step response
# G(s) = gamma * (s - alpha) / (s + alpha) = gamma * (1 - 2*alpha/(s+alpha))
# State space: dx/dt = -alpha*x + u, y = -2*gamma*alpha*x + gamma*u
A_g = np.array([[-alpha_val]])
B_g = np.array([[1.0]])
C_g = np.array([[-2.0 * gamma_val * alpha_val]])
D_g = np.array([[gamma_val]])


def ode_g(t, x):
    u = 1.0
    return A_g @ x + B_g.flatten() * u


t_span = (0.0, 20.0)
t_eval = np.linspace(0.0, 20.0, 1001)
x0 = np.zeros(1)

sol_rk = integrate.solve_ivp(ode_g, t_span, x0, method="RK45", t_eval=t_eval, rtol=1e-10, atol=1e-12)
sol_rad = integrate.solve_ivp(ode_g, t_span, x0, method="Radau", t_eval=t_eval, rtol=1e-10, atol=1e-12)

diff_ode = float(np.max(np.abs(sol_rk.y - sol_rad.y)))
c.check("dual_ode_rk45_radau", bool(diff_ode < 1e-8), f"max_diff = {diff_ode:.2e}")

y_ss = float((C_g @ sol_rad.y[:, -1] + D_g.flatten() * 1.0)[0])
y_ss_theory = -gamma_val  # G(0) = -gamma
c.check("step_settles_to_theory", bool(abs(y_ss - y_ss_theory) < 0.001), f"y_ss = {y_ss:.4f}, expected = {y_ss_theory:.4f}")

# 6. Negative control: gamma = 20 fails Pick condition
eig_20 = np.linalg.eigvalsh(pick_matrix(20.0))
c.check("negative_control_gamma_20", bool(eig_20[0] < 0), f"gamma=20 is not feasible (min eig = {eig_20[0]:.2f})")

c.finish()
