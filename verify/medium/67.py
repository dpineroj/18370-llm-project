"""Verify 1.67.medium: Rational approximation of fractional-order loop s^(-3/2).

Checks:
- Design of proper rational controller C(s) with stable real poles via integral quadrature of s^(-1/2)
- Degree of numerator and denominator of C(s) (proper rational, deg 10)
- Magnitude error | |L(jw)| / w^(-1.5) - 1 | < 0.05 (within 5%) over 0.01 <= w <= 100 rad/s
- Phase error | arg L(jw) - (-135 deg) | < 5.0 deg over 0.01 <= w <= 100 rad/s
- Frequency response of perturbed plant k*P(s) for k in [0.1, 10]:
  * Gain crossover frequency scales as k^(2/3)
  * Phase margin remains approximately constant (~45 deg, iso-damping property)
- Negative control rejection
"""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.67.medium")

# --- 1. Quadrature Construction of Controller ---
# Target fractional element: s^(-1/2) = (2/pi) int_0^oo dt / (s + t^2)
# Using substitution t = exp(x), dt = exp(x) dx:
# s^(-1/2) = (2/pi) int_{-oo}^oo exp(x) / (s + exp(2x)) dx
# Discretized with N = 10 points over [-5, 5]:
N = 10
x = np.linspace(-5.0, 5.0, N)
dx = x[1] - x[0]
poles = np.exp(2.0 * x)
weights = (2.0 / np.pi) * np.exp(x) * dx

# Check poles are stable real (strictly positive p_k => poles at -p_k in OLHP)
c.check("All quadrature poles p_k are positive real (stable poles in OLHP)", bool(np.all(poles > 0)), f"p_min = {np.min(poles):.2e}, p_max = {np.max(poles):.2e}")

# Polynomial construction of H(s) = sum w_k / (s + p_k) = N_H(s) / D_H(s)
D_H = np.poly1d([1.0])
for pk in poles:
    D_H = D_H * np.poly1d([1.0, pk])

N_H = np.poly1d([0.0])
for k in range(N):
    term = np.poly1d([weights[k]])
    for j in range(N):
        if j != k:
            term = term * np.poly1d([1.0, poles[j]])
    N_H = N_H + term

# Controller: C(s) = (s + 1) * H(s) = (s + 1) * N_H(s) / D_H(s)
N_c = np.poly1d([1.0, 1.0]) * N_H
D_c = D_H

deg_num = N_c.order
deg_den = D_c.order
c.check("Controller C(s) is proper rational (deg_num <= deg_den)", deg_num <= deg_den, f"deg_num = {deg_num}, deg_den = {deg_den}")
c.check("Controller C(s) has degree 10", deg_den == 10, f"degree = {deg_den}")


# --- 2. Numerical Frequency Response and Error Verification ---
# Frequency grid over 0.01 <= w <= 100 rad/s
w_mesh = np.geomspace(0.01, 100.0, 2000)
s_mesh = 1j * w_mesh

# Target loop: L_target(jw) = (jw)^(-1.5) = w^(-1.5) * exp(-j * 3*pi/4)
L_target_mag = w_mesh ** (-1.5)
target_phase_deg = -135.0

# Actual loop: L(s) = P(s) * C(s) = (1 / (s * (s + 1))) * (s + 1) * H(s) = H(s) / s
# Evaluate H(jw) directly from partial fractions for numerical stability
H_mesh = np.zeros_like(s_mesh, dtype=complex)
for wk, pk in zip(weights, poles):
    H_mesh += wk / (s_mesh + pk)

L_actual = H_mesh / s_mesh
L_actual_mag = np.abs(L_actual)
L_actual_phase_deg = np.angle(L_actual, deg=True)

# Relative magnitude error: | |L| / |L_target| - 1 |
rel_mag_err = np.abs(L_actual_mag / L_target_mag - 1.0)
max_rel_mag_err_pct = float(np.max(rel_mag_err) * 100.0)

# Absolute phase error: | phase - (-135 deg) |
phase_err_deg = np.abs(L_actual_phase_deg - target_phase_deg)
max_phase_err_deg = float(np.max(phase_err_deg))

c.check("Maximum magnitude error is strictly within 5% over [0.01, 100] rad/s", max_rel_mag_err_pct < 5.0, f"max_mag_err = {max_rel_mag_err_pct:.2f}%")
c.check("Maximum phase error is strictly within 5 degrees over [0.01, 100] rad/s", max_phase_err_deg < 5.0, f"max_phase_err = {max_phase_err_deg:.2f} deg")


# --- 3. Plant Gain Variation Analysis: k in [0.1, 10] ---
# For L_k(jw) = k * L(jw):
# Crossover frequency scales as w_gc ~ k^(2/3)
# Phase margin PM = 180 + arg L(jw_gc) ~ 180 - 135 = 45 deg (iso-damping)

k_values = [0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]
pms = []
wgcs = []

for k in k_values:
    Lk_mag = k * L_actual_mag
    idx_gc = int(np.argmin(np.abs(Lk_mag - 1.0)))
    w_gc = float(w_mesh[idx_gc])
    pm = float(180.0 + L_actual_phase_deg[idx_gc])
    wgcs.append(w_gc)
    pms.append(pm)
    expected_wgc = k ** (2.0 / 3.0)
    c.check(f"k = {k:4.1f}: w_gc ≈ {w_gc:.3f} rad/s matches k^(2/3) = {expected_wgc:.3f}", abs(w_gc - expected_wgc) / expected_wgc < 0.05, f"w_gc = {w_gc:.3f}")

# Verify that Phase Margin stays within 45 +- 3 deg across all k in [0.1, 10]
min_pm, max_pm = min(pms), max(pms)
c.check("Phase margin remains nearly constant (~45 deg) for all k in [0.1, 10] (iso-damping)", bool((min_pm > 42.0) and (max_pm < 48.0)), f"PM in [{min_pm:.2f}, {max_pm:.2f}] deg")


# --- 4. Negative Controls ---
# Uncompensated plant P(s) = 1/(s(s+1)) fails the fractional target
P_mag = np.abs(1.0 / (s_mesh * (s_mesh + 1.0)))
uncomp_mag_err = float(np.max(np.abs(P_mag / L_target_mag - 1.0)))
c.check("Negative control: Uncompensated plant fails magnitude specification (> 50% error)", uncomp_mag_err > 0.5, f"error = {uncomp_mag_err*100:.1f}%")

c.finish()
