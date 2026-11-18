"""Verify 1.51.medium: Atomic force microscope tapping-mode loop stability.

P(s) = a(1 - e^{-s tau}) / (s tau (s + a)),  unity negative feedback with K > 0.
Express the Nyquist curve and first stability-boundary gain in terms of z = a*tau.
Numerical values for a=1, tau=1.
"""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.51.medium")


# --- Plant transfer function P(jw)
def P_jw(w, a, tau):
    """Evaluate P(j*omega) = a*(1 - exp(-j*w*tau)) / (j*w*tau*(j*w + a))."""
    s = 1j * w
    if abs(w) < 1e-15:
        return 1.0 + 0j
    num = a * (1 - np.exp(-s * tau))
    den = s * tau * (s + a)
    return num / den


def P_jw_normalized(v, z):
    """P in terms of v = w*tau and z = a*tau.
    P(jv/tau) = z * (1 - e^{-jv}) / (jv * (jv + z))
    """
    if abs(v) < 1e-15:
        return 1.0 + 0j
    jv = 1j * v
    num = z * (1 - np.exp(-jv))
    den = jv * (jv + z)
    return num / den


# --- Phase analysis ---
# P(jw) = a * (1 - e^{-jwt}) / (jwt * (jw + a))
# 1 - e^{-jwt} = e^{-jwt/2} * 2j sin(wt/2)   for sin(wt/2) > 0 (i.e., 0 < wt/2 < pi)
# So arg(1 - e^{-jwt}) = -wt/2 + pi/2  for 0 < w < 2pi/t
# arg(jwt) = pi/2
# arg(jw + a) = atan(w/a)  for a > 0, w > 0
# arg(a) = 0
# Total: arg(P) = 0 + (-wt/2 + pi/2) - pi/2 - atan(w/a)
#              = -wt/2 - atan(w/a)
# In normalized variables v = wt, z = at:
# arg(P) = -v/2 - atan(v/z)
# Phase crossover: arg(P) = -pi
# => v/2 + atan(v/z) = pi

a_num, tau_num = 1.0, 1.0
z_num = a_num * tau_num


# --- 1. Verify phase formula
def phase_analytic(v, z):
    """Phase from the analytic formula: -v/2 - atan(v/z)."""
    return -v / 2 - np.arctan(v / z)


v_tests = np.array([0.1, 0.5, 1.0, 2.0, 3.0])  # all < pi so sin(v/2) > 0
max_phase_err = 0.0
for v in v_tests:
    p_val = P_jw_normalized(v, z_num)
    ph_num = np.angle(p_val)
    ph_ana = phase_analytic(v, z_num)
    max_phase_err = max(max_phase_err, abs(ph_num - ph_ana))
c.check("analytic phase formula agrees with direct computation (0 < v < pi)",
        max_phase_err < 1e-10, f"max_err={max_phase_err:.2e}")

# Also check in the range pi < v < 2pi where sin(v/2) > 0 still
# (sin(v/2) > 0 for 0 < v < 2pi, so the formula is valid there too)
# The issue is the branch of arg(1-e^{-jv}):
# 1-e^{-jv} = e^{-jv/2}(e^{jv/2} - e^{-jv/2}) = e^{-jv/2} * 2j sin(v/2)
# For 0 < v < 2pi, sin(v/2) > 0, so arg = -v/2 + pi/2
# Check this directly
v_range2 = np.array([3.5, 4.0, 5.0, 6.0])
max_phase_err2 = 0.0
for v in v_range2:
    p_val = P_jw_normalized(v, z_num)
    ph_num = np.angle(p_val)
    ph_ana = phase_analytic(v, z_num)
    # The analytic formula gives values < -pi for large v. np.angle wraps to (-pi, pi].
    # Bring analytic to same branch
    ph_ana_wrapped = (ph_ana + np.pi) % (2 * np.pi) - np.pi
    max_phase_err2 = max(max_phase_err2, abs(ph_num - ph_ana_wrapped))
c.check("analytic phase formula agrees (pi < v < 2pi, with wrapping)",
        max_phase_err2 < 1e-10, f"max_err={max_phase_err2:.2e}")


# --- 2. Phase crossover: v/2 + atan(v/z) = pi
def pc_equation(v, z):
    return v / 2 + np.arctan(v / z) - np.pi


# At v=0: 0 + 0 - pi = -pi < 0
# At v=2pi: pi + atan(2pi) - pi = atan(2pi) > 0
# So there's a root in (0, 2pi)
c.check("pc_equation changes sign on (0, 2pi)", pc_equation(0.01, z_num) < 0 < pc_equation(2 * np.pi, z_num),
        f"f(0.01)={pc_equation(0.01, z_num):.4f}, f(2pi)={pc_equation(2*np.pi, z_num):.4f}")

v_pc = brentq(pc_equation, 0.01, 2 * np.pi, args=(z_num,), xtol=1e-14)
w_pc = v_pc / tau_num
c.check("phase crossover found", v_pc > 0, f"v_pc = {v_pc:.10f}")
c.check("phase crossover satisfies v/2 + atan(v/z) = pi",
        abs(pc_equation(v_pc, z_num)) < 1e-12, f"residual = {pc_equation(v_pc, z_num):.2e}")


# --- 3. Verify phase at crossover equals -pi
ph_at_pc = np.angle(P_jw(w_pc, a_num, tau_num))
c.check("phase at w_pc is -pi", abs(ph_at_pc + np.pi) < 1e-8, f"phase = {ph_at_pc:.10f}")


# --- 4. Magnitude at phase crossover
P_at_pc = P_jw(w_pc, a_num, tau_num)
mag_at_pc = abs(P_at_pc)
c.check("P(jw_pc) is on negative real axis", abs(P_at_pc.imag) < 1e-8 * mag_at_pc,
        f"P = {P_at_pc}")
c.check("P(jw_pc) is real and negative", P_at_pc.real < 0, f"real = {P_at_pc.real:.10f}")

# Magnitude formula: |P| = z * 2|sin(v/2)| / (v * sqrt(v^2 + z^2))
mag_formula = z_num * 2 * abs(np.sin(v_pc / 2)) / (v_pc * np.sqrt(v_pc**2 + z_num**2))
c.check("magnitude formula agrees", abs(mag_formula - mag_at_pc) < 1e-10,
        f"formula={mag_formula:.10f}, direct={mag_at_pc:.10f}")


# --- 5. Critical gain K_max = 1/|P(jw_pc)|
K_max = 1.0 / mag_at_pc
K_max_formula = v_pc * np.sqrt(v_pc**2 + z_num**2) / (z_num * 2 * abs(np.sin(v_pc / 2)))
c.check("K_max formulas agree", abs(K_max - K_max_formula) < 1e-10,
        f"direct={K_max:.10f}, formula={K_max_formula:.10f}")
c.check("K_max > 0", K_max > 0, f"K_max = {K_max:.10f}")


# --- 6. Verify closed-loop stability boundary
# At K = K_max: 1 + K_max * P(jw_pc) = 0
c.check("|1 + K_max * P(jw_pc)| ≈ 0", abs(1 + K_max * P_at_pc) < 1e-8,
        f"|1+KP| = {abs(1 + K_max * P_at_pc):.2e}")


# --- 7. Parametric forms agree
P_norm = P_jw_normalized(v_pc, z_num)
c.check("normalized and direct P agree at crossover", abs(P_norm - P_at_pc) < 1e-12,
        f"diff = {abs(P_norm - P_at_pc):.2e}")


# --- 8. DC gain check
p_dc = P_jw(0, a_num, tau_num)
c.check("P(0) = 1", abs(p_dc - 1.0) < 1e-12, f"P(0) = {p_dc}")


# --- 9. High frequency: |P(jw)| -> 0
p_high = P_jw(100, a_num, tau_num)
c.check("|P(j*100)| < 0.01", abs(p_high) < 0.01, f"|P| = {abs(p_high):.6f}")


# --- 10. Check that K < K_max is stable (sensitivity bounded away from 0)
def min_sensitivity(K, a, tau, w_range):
    return min(abs(1 + K * P_jw(w, a, tau)) for w in w_range)


w_dense = np.concatenate([np.linspace(0.001, 20, 20000), np.linspace(20, 100, 5000)])
min_S_below = min_sensitivity(0.9 * K_max, a_num, tau_num, w_dense)
c.check("sensitivity bounded for K = 0.9*K_max", min_S_below > 0.01,
        f"min|1+KP| = {min_S_below:.6f}")


# --- 11. Negative control: perturb z and check crossover moves
z_alt = 2.0
v_pc_alt = brentq(pc_equation, 0.01, 2 * np.pi, args=(z_alt,), xtol=1e-14)
c.check("changing z moves the phase crossover", abs(v_pc_alt - v_pc) > 0.1,
        f"v_pc(z=1)={v_pc:.4f}, v_pc(z=2)={v_pc_alt:.4f}")


# --- 12. Second parametric check with different a and tau but same z
a2, tau2 = 2.0, 0.5  # z = 1 still
w_pc2 = v_pc / tau2  # w = v/tau
P2 = P_jw(w_pc2, a2, tau2)
c.check("same z gives same phase crossover in normalized freq",
        abs(np.angle(P2) + np.pi) < 1e-8, f"phase = {np.angle(P2):.10f}")
c.check("same z gives same critical gain",
        abs(1.0 / abs(P2) - K_max) < 1e-8, f"K_max = {1.0/abs(P2):.10f}")


# --- 13. Later Nyquist behaviour (a = tau = 1): loops through origin at w = 2 pi k,
# later negative-real-axis crossings closer to origin than the first one.
for k in (1, 2, 3):
    pk = P_jw(2 * np.pi * k, a_num, tau_num)
    c.check(f"P(j 2 pi {k}) = 0 (curve passes through origin)", abs(pk) < 1e-12,
            f"|P| = {abs(pk):.2e}")

w_grid = np.linspace(2 * np.pi + 1e-6, 6 * np.pi - 1e-6, 200001)
im_vals = np.array([P_jw(w, a_num, tau_num).imag for w in w_grid])
later = []
for i in np.where(np.diff(np.sign(im_vals)) != 0)[0]:
    wr = brentq(lambda x: P_jw(x, a_num, tau_num).imag, w_grid[i], w_grid[i + 1], xtol=1e-14)
    pr = P_jw(wr, a_num, tau_num).real
    if pr < -1e-9:
        later.append((wr, pr))
c.check("two later negative-real-axis crossings in (2pi, 6pi)", len(later) == 2, f"{later}")
if len(later) == 2:
    (w2, p2), (w3, p3) = later
    c.check("second crossing at w ~ 9.632, P ~ -0.0213",
            abs(w2 - 9.632) < 1e-3 and abs(p2 + 0.0213) < 5e-5, f"w={w2:.5f}, P={p2:.6f}")
    c.check("third crossing at w ~ 15.83, P ~ -0.0079",
            abs(w3 - 15.83) < 5e-3 and abs(p3 + 0.0079) < 5e-5, f"w={w3:.5f}, P={p3:.6f}")
    c.check("later crossings closer to origin than first (first sets K_max)",
            max(abs(p2), abs(p3)) < mag_at_pc, f"|P2|={abs(p2):.4f}, |P1|={mag_at_pc:.4f}")


# --- Report
print("\nNumerical results for a=1, tau=1 (z=1):")
print(f"  Phase crossover frequency: w_pc = {w_pc:.10f} rad/s")
print(f"  Normalized phase crossover: v_pc = {v_pc:.10f}")
print(f"  |P(jw_pc)| = {mag_at_pc:.10f}")
print(f"  Critical gain K_max = {K_max:.10f}")
print("  Phase crossover equation: v/2 + atan(v/z) = pi")
print("  K_max = v_pc sqrt(v_pc^2 + z^2) / (2z sin(v_pc/2))")


c.finish()
