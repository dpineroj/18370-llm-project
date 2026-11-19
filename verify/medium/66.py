"""Verify 1.66.medium: Stability-margin guarantees from M_s = ||S||_inf = 2.

Shows PM >= 2*arcsin(1/4) and stability of kL for 2/3 < k < 2.
"""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq as bq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.66.medium")


# --- 1. Phase margin bound: PM >= 2*arcsin(1/4) ---
# At gain crossover |L(jw)| = 1, so L = exp(j*phi).
# |1 + L| = |1 + exp(j*phi)| = 2|cos(phi/2)|.
# Since |S| = 1/|1+L| <= M_s = 2, we have |1+L| >= 1/2.
# So 2|cos(phi/2)| >= 1/2, |cos(phi/2)| >= 1/4.
# PM = pi + phi >= pi - 2*arccos(1/4) = 2*arcsin(1/4).

pm_bound = 2 * np.arcsin(0.25)
pm_bound_deg = np.degrees(pm_bound)
c.check("PM bound = 2*arcsin(1/4) ≈ 28.96 deg", abs(pm_bound_deg - 28.955) < 0.01,
        f"PM_min = {pm_bound_deg:.4f} deg")

# Verify the identity: pi - 2*arccos(1/4) = 2*arcsin(1/4)
trig_identity_residual = np.pi - 2 * np.arccos(0.25) - 2 * np.arcsin(0.25)
c.check("pi - 2*arccos(1/4) = 2*arcsin(1/4)",
        abs(trig_identity_residual) < 1e-14,
        f"diff = {abs(trig_identity_residual):.2e}")

# Check: at the bound, |1 + exp(j*phi)| = 1/2
phi_min = -(np.pi - pm_bound)  # = -pi + 2*arcsin(1/4) = -2*arccos(1/4)
S_at_bound = abs(1 + np.exp(1j * phi_min))
c.check("|1+exp(j*phi_min)| = 1/2 at the bound", abs(S_at_bound - 0.5) < 1e-10,
        f"|1+L| = {S_at_bound:.10f}")

# If phi > phi_min, then |1+exp(j*phi)| > 1/2 (PM is achievable)
phi_better = phi_min + 0.1
S_better = abs(1 + np.exp(1j * phi_better))
c.check("|1+L| > 1/2 for PM > PM_min", S_better > 0.5,
        f"|1+L| = {S_better:.6f} at phi = {np.degrees(phi_better):.2f}")


# --- 2. Gain margin: kL stable for 2/3 < k < 2 ---
# The perturbation kL corresponds to replacing L by kL, with S_k = 1/(1+kL).
# Write 1 + kL = 1 + L + (k-1)L = (1+L)(1 + (k-1)L/(1+L)) = (1+L)(1 + (k-1)T)
# where T = L/(1+L) is the complementary sensitivity.
# Since ||S|| = 2, ||T|| = ||1-S|| <= 1 + ||S|| (but need better bound).
#
# Alternative: Use small-gain theorem.
# We have the perturbed loop L_k = kL = L + (k-1)L.
# 1 + kL = (1+L) + (k-1)L = (1+L)(1 + (k-1)L*S)
# = (1+L)(1 + (k-1)*T)
# where T = LS.
# ||T|| = ||L/(1+L)|| and from ||S|| = 2, we have ||1 - T|| = ||S|| = 2.
# But ||T|| can be up to 1 + ||S|| = 3... need ||T|| exactly.
#
# Actually, |T(jw)| = |L(jw)|/|1+L(jw)| and |S(jw)| = 1/|1+L(jw)|.
# |S| + |T| >= |S + T| = |S + 1 - S| = 1, and |T| = |1-S| <= 1 + |S|.
# Since |S| <= 2, |T| <= 1 + 2 = 3 is loose.
# Better: |S|^2 + |T|^2 + 2*Re(S*T_bar) = |S+T|^2 = 1, so there's a constraint.
# Actually S + T = 1, so |T| = |1-S|. If |S| <= 2, then |T| <= 3.
#
# For the small-gain approach on 1 + (k-1)T:
# If |k-1| * ||T||_inf < 1, stability is preserved.
# Need |k-1| < 1/||T||_inf.
#
# But we can use a different formulation. Consider 1+kL = 1+L+(k-1)L.
# 1+kL = (1+L)[1 + (k-1) L/(1+L)] = (1+L)[1 + (k-1)T].
# Since 1+L is nonzero on the imaginary axis (loop is well-posed and stable),
# stability of 1+kL requires 1+(k-1)T != 0 on the imaginary axis,
# guaranteed by |k-1| * |T| < 1 for all omega.
#
# From M_s = 2: ||S||_inf = 2, so the Nyquist plot of L does not enter
# the disk of radius 1/2 centered at -1. This means:
# |1 + L(jw)| >= 1/M_s = 1/2 for all w.
#
# The gain k replaces -1 with -1/k as the critical point.
# The Nyquist plot of L does not enter B(−1, 1/2).
# For kL, the critical point is −1, so we need B(−1/k, 1/(2k)) to not be entered.
# Actually, 1+kL = k(1/k + L), so the zeros of 1+kL are where L = -1/k.
# The sensitivity of kL is S_k = 1/(1+kL).
# |S_k| = 1/|1+kL|. We need this bounded.
#
# Direct approach: |1+kL| = |1+L+(k-1)L| >= |1+L| - |k-1|*|L|
# This isn't tight enough.
#
# Better: use the fact that |1+L| >= 1/2 for all w.
# For k > 0: 1+kL = 1+L+(k-1)L.
# If k < 1: 1+kL = k(L+1/k). The critical gain is 1/k > 1.
# The Nyquist curve of L must encircle -1/k. Since |1+L| >= 1/2,
# the curve stays at least 1/2 away from -1.
# For encirclement of -1/k, we need the Nyquist curve to pass -1/k on the real axis.
# Since L stays outside B(-1, 1/2), it stays outside the interval [-1.5, -0.5].
# So 1+kL = 0 requires L = -1/k.
# If -1/k < -3/2 (k < 2/3) or -1/k > -1/2 (k > 2), L might reach -1/k.
# If -3/2 < -1/k < -1/2, i.e., 2/3 < k < 2, then -1/k is inside the exclusion interval,
# so 1+kL != 0. But we need more: Nyquist argument continuity.

# Let's verify numerically with example loops that have M_s = 2.

# Example 1: L(s) = w0^2/(s(s+2*zeta*w0)) with specific zeta
# For L = 1/(s(s+1)), |S|_inf might not be exactly 2. Let me construct one.

# A loop with M_s exactly 2: S = 1/(1+L) with ||S||_inf = 2.
# |S(jw)| reaches 2 at some w*. At that w*, |1+L(jw*)| = 1/2.

# Simple example: L(s) = K/(s+a) with appropriate K, a.
# S = (s+a)/(s+a+K). |S(jw)| = |jw+a|/|jw+a+K| = sqrt(w^2+a^2)/sqrt(w^2+(a+K)^2).
# Max of |S| is at w=0: |S(0)| = a/(a+K) < 1 for K > 0. Monotonic in w,
# approaching 1 as w->inf. So ||S||_inf = 1 for minimum-phase first-order. Not useful.

# Try L = K*w0^2/(s(s+2*zeta*w0)).
# Then |S(jw)| = |s^2 + 2*zeta*w0*s|/|s^2 + 2*zeta*w0*s + K*w0^2| at s=jw.
# Peak of |S| at the resonance. For ||S||_inf = 2 we need specific K, zeta.

# Actually, for the proof, we don't need a specific example. The proof is universal.
# Let me verify the algebraic steps numerically.

# The key fact: on the unit circle |L|=1, L = exp(j*phi).
# |1+exp(j*phi)| = 2|cos(phi/2)|.
# PM = pi + phi, so phi = PM - pi.
# |1+exp(j*(PM-pi))| = 2|cos((PM-pi)/2)| = 2|cos(pi/2 - PM/2)| = 2|sin(PM/2)|.
# So the constraint |1+L| >= 1/2 at the gain crossover gives:
# 2*sin(PM/2) >= 1/2 (PM > 0)
# sin(PM/2) >= 1/4
# PM/2 >= arcsin(1/4)
# PM >= 2*arcsin(1/4).

# Check this algebraic step
c.check("2*sin(PM/2) = |1+exp(j*(PM-pi))| identity",
        abs(2 * np.sin(pm_bound / 2) - 0.5) < 1e-14,
        f"2*sin(PM/2) = {2*np.sin(pm_bound/2):.10f}")

# At PM = 2*arcsin(1/4): sin(PM/2) = sin(arcsin(1/4)) = 1/4
c.check("sin(PM_min/2) = 1/4", abs(np.sin(pm_bound / 2) - 0.25) < 1e-14,
        f"sin = {np.sin(pm_bound/2):.14f}")


# --- 3. Gain interval: 2/3 < k < 2 ---
# Replacing L by kL: 1+kL = 0 at L = -1/k.
# The exclusion disk B(-1, 1/2) means no L(jw) has |L(jw)+1| < 1/2.
# So no L(jw) lies in (-3/2, -1/2) on the real axis.
# (More precisely, B(-1, 1/2) in the complex plane.)
# If -1/k is in this disk, i.e., |-1/k + 1| < 1/2, i.e., |1-1/k| < 1/2,
# i.e., |k-1|/|k| < 1/2, then L never reaches -1/k and 1+kL never vanishes.

# |k-1|/k < 1/2 for k > 0:
# Case k > 1: (k-1)/k < 1/2 => k-1 < k/2 => k < 2.
# Case k < 1: (1-k)/k < 1/2 => 1-k < k/2 => 1 < 3k/2 => k > 2/3.
# So for 2/3 < k < 2, -1/k lies inside B(-1, 1/2).

def gain_disk_distance(k):
    return abs(-1 / k + 1)


# Verify: at k=2/3, |-1/k + 1| = |-3/2 + 1| = 1/2 (boundary)
k_low_boundary = 2 / 3
k_high_boundary = 2
k_nominal = 1
k_inside_low = 0.9
k_inside_high = 1.5
k_outside_low = 0.5
k_outside_high = 3
c.check("k=2/3: -1/k = -3/2 is on the boundary of B(-1,1/2)",
        abs(gain_disk_distance(k_low_boundary) - 0.5) < 1e-14, f"dist = {gain_disk_distance(k_low_boundary):.10f}")

# At k=2, |-1/k + 1| = |-1/2 + 1| = 1/2 (boundary)
c.check("k=2: -1/k = -1/2 is on the boundary of B(-1,1/2)",
        abs(gain_disk_distance(k_high_boundary) - 0.5) < 1e-14, f"dist = {gain_disk_distance(k_high_boundary):.10f}")

# At k=1 (nominal), |-1/k + 1| = 0 < 1/2 (interior)
c.check("k=1: -1/k = -1 is center of exclusion disk",
        gain_disk_distance(k_nominal) < 1e-14, f"dist = {gain_disk_distance(k_nominal):.10f}")

# At k=0.9 (inside interval), point -1/k is inside disk
c.check("k=0.9: -1/k inside B(-1,1/2)", gain_disk_distance(k_inside_low) < 0.5,
        f"dist = {gain_disk_distance(k_inside_low):.6f}")

# At k=1.5 (inside interval), point -1/k is inside disk
c.check("k=1.5: -1/k inside B(-1,1/2)", gain_disk_distance(k_inside_high) < 0.5,
        f"dist = {gain_disk_distance(k_inside_high):.6f}")

# At k=0.5 (outside interval), point -1/k is outside disk
c.check("k=0.5: -1/k outside B(-1,1/2)", gain_disk_distance(k_outside_low) > 0.5,
        f"dist = {gain_disk_distance(k_outside_low):.6f}")

# At k=3 (outside interval), point -1/k is outside disk
c.check("k=3: -1/k outside B(-1,1/2)", gain_disk_distance(k_outside_high) > 0.5,
        f"dist = {gain_disk_distance(k_outside_high):.6f}")


# --- 4. Why endpoints are excluded ---
# At k=2/3 or k=2, -1/k is exactly on the boundary of B(-1,1/2).
# The small-gain theorem requires STRICT inequality ||delta||_inf * ||T||_inf < 1
# (or equivalently, L never reaching -1/k). Since M_s = sup and might be achieved
# at some frequency, the Nyquist plot might touch the exclusion circle boundary.
# At the endpoints, L(jw) might equal -1/k (on the boundary), making 1+kL = 0.
# This would make the closed loop unstable or marginally stable.
# The theorem guarantees INTERNAL stability only for the open interval.

c.check("endpoint excluded: at k=2/3, -1/k is on disk boundary (may be touched)",
        abs(gain_disk_distance(k_low_boundary) - 0.5) < 1e-14,
        "boundary point can be reached by Nyquist curve")
c.check("endpoint excluded: at k=2, -1/k is on disk boundary (may be touched)",
        abs(gain_disk_distance(k_high_boundary) - 0.5) < 1e-14,
        "boundary point can be reached by Nyquist curve")


# --- 5. Numerical verification with a specific example ---
# Construct a loop with M_s = 2 and verify the margins.
# Use L(s) = K/(s(s/wn + 2*zeta)) and tune for M_s = 2.
# For a second-order system: S = s^2 + 2*z*wn*s / (s^2 + 2*z*wn*s + K*wn^2)
# Peak |S| at resonance. Set wn=1.
# |S(jw)| = |(-w^2 + 2*z*jw)| / |(-w^2 + 2*z*jw + K)|
# = sqrt(w^4 + 4*z^2*w^2) / sqrt((K-w^2)^2 + 4*z^2*w^2)
# Peak when d/dw |S|^2 = 0.

# For simplicity, use L(s) = 4/(s(s+1)). Then:
# |S(jw)| = |jw(jw+1)|/|jw(jw+1)+4| = sqrt(w^2(w^2+1))/sqrt((4-w^2)^2+w^2)
# Check M_s numerically
w_range = np.logspace(-3, 3, 100000)


def compute_Ms(L_func, w_range):
    S_vals = [1 / abs(1 + L_func(w)) for w in w_range]
    return max(S_vals)


L_test1 = lambda w: 4 / (1j * w * (1j * w + 1))
Ms_test1 = compute_Ms(L_test1, w_range)
# Probably not exactly 2. Find K that gives M_s = 2.

# For L = K/(s(s+1)), S(jw) = jw(jw+1)/(jw(jw+1)+K) = (-w^2+jw)/(-w^2+jw+K)
# |S|^2 = (w^4+w^2)/((K-w^2)^2+w^2)
# d|S|^2/d(w^2) = 0 gives the peak frequency, then set peak = 4 (M_s=2).
# This is complicated; let's just find K numerically.


def Ms_for_K(K):
    L = lambda w: K / (1j * w * (1j * w + 1))
    return compute_Ms(L, w_range) - 2.0


K_opt = bq(Ms_for_K, 0.1, 10)
L_opt = lambda w: K_opt / (1j * w * (1j * w + 1))
Ms_opt = compute_Ms(L_opt, w_range)
c.check(f"constructed loop with M_s ≈ 2 (K={K_opt:.4f})", abs(Ms_opt - 2) < 0.01,
        f"M_s = {Ms_opt:.6f}")

# Phase margin of this loop
mags_opt = [abs(L_opt(w)) for w in w_range]
gc_idx = None
for i in range(len(mags_opt) - 1):
    if (mags_opt[i] - 1) * (mags_opt[i + 1] - 1) < 0:
        gc_idx = i
        break

if gc_idx is not None:
    w_gc = bq(lambda w: abs(L_opt(w)) - 1, w_range[gc_idx], w_range[gc_idx + 1])
    pm_opt = 180 + np.degrees(np.angle(L_opt(w_gc)))
    c.check(f"example PM = {pm_opt:.2f} deg >= 2*arcsin(1/4) = {pm_bound_deg:.2f} deg",
            pm_opt >= pm_bound_deg - 0.1, f"PM={pm_opt:.4f}")

# Verify stability for k in (2/3, 2) with this loop
for k in [0.67, 0.7, 0.8, 0.9, 1.1, 1.5, 1.9, 1.99]:
    min_sens = min(abs(1 + k * L_opt(w)) for w in w_range)
    stable = min_sens > 0.001
    if 2 / 3 < k < 2:
        c.check(f"k={k}: kL stable (min|1+kL| > 0)", stable,
                f"min|1+kL| = {min_sens:.6f}")


# --- 6. Re-check additions (2026-11-18) ---
import sympy as sp  # noqa: E402

k_s = sp.symbols("k", positive=True)
sol_set = sp.solve_univariate_inequality(2 * sp.Abs(1 - k_s) / k_s < 1, k_s, relational=False).intersect(
    sp.Interval.open(0, sp.oo))
c.check("small-gain condition 2|1-k|/k < 1 (k > 0) is exactly 2/3 < k < 2",
        sol_set == sp.Interval.open(sp.Rational(2, 3), 2), f"solution set = {sol_set}")

# Example with an open-loop RHP pole and M_s = 2: L = 1.5/(s - 1), S = (s-1)/(s+0.5).
w_line = np.linspace(-2e4, 2e4, 2000001)


def cw_encirclements(k):
    """Clockwise encirclements N of the origin by 1 + kL along the Nyquist contour
    (up the imaginary axis; the large right semicircle maps to 1 since L -> 0)."""
    f = 1 + k * 1.5 / (1j * w_line - 1)
    ccw = np.sum(np.diff(np.unwrap(np.angle(f)))) / (2 * np.pi)
    return -ccw


Ms_rhp = 1 / np.min(np.abs(1 + 1.5 / (1j * np.logspace(-4, 4, 20001) - 1)))
c.check("RHP-pole example L = 1.5/(s-1) has M_s = 2 (at w -> 0)", abs(Ms_rhp - 2) < 1e-6, f"M_s = {Ms_rhp:.8f}")
N1 = cw_encirclements(1.0)
c.check("winding number of 1+L at k=1 is -P = -1 (not zero) for the RHP-pole example",
        abs(N1 + 1) < 1e-3, f"N = {N1:.5f}")
for k in (0.7, 1.0, 1.5, 1.99):
    Nk = cw_encirclements(k)
    pole = 1 - 1.5 * k  # closed-loop pole: s - 1 + 1.5k = 0
    c.check(f"RHP-pole example k={k}: N stays -1, Z = N + P = 0, closed-loop pole {pole:.3f} < 0",
            abs(Nk + 1) < 1e-3 and pole < 0, f"N = {Nk:.5f}")

# Endpoint tightness examples (static loops with M_s = 2)
for Lval, k_end in [(sp.Rational(-1, 2), 2), (sp.Rational(-3, 2), sp.Rational(2, 3))]:
    Ms_val = sp.Abs(1 / (1 + Lval))
    c.check(f"tightness: L = {Lval} has M_s = 2 and 1 + {k_end} L = 0",
            Ms_val == 2 and sp.simplify(1 + k_end * Lval) == 0, f"M_s = {Ms_val}")

# The Nyquist curve may touch the boundary circle |1+L| = 1/2 (not the closure-exclusion claimed before)
c.check("constructed loop touches the circle |1+L| = 1/2 (min|1+L| = 1/M_s)",
        abs(min(abs(1 + L_opt(w)) for w in w_range) - 0.5) < 0.01,
        f"min|1+L| = {min(abs(1 + L_opt(w)) for w in w_range):.6f}")


c.finish()
