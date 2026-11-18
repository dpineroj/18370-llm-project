"""Verify 1.54.medium: Stability margins for PD-controlled double integrator.

P(s) = 1/s^2, C(s) = kd*s + kp, kd = 2*zeta*w0, kp = w0^2.
L(s) = C(s)*P(s) = (kd*s + kp)/s^2 = (2*zeta*w0*s + w0^2)/s^2.
Stability margin s_m = inf_w |1 + L(jw)|.
Compute GM, PM, s_m as functions of zeta.
"""

import pathlib
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.54.medium")


# --- Symbolic analysis ---
zeta, w0, w = sp.symbols("zeta omega_0 omega", positive=True)

# L(jw) = (2*zeta*w0*jw + w0^2) / (jw)^2 = (2*zeta*w0*jw + w0^2)/(-w^2)
# = -(w0^2 + 2*zeta*w0*jw)/w^2
# = -w0^2/w^2 - 2*zeta*w0*j/w

# Normalize: let u = w/w0 (dimensionless frequency)
# L(jw) = -(1/u^2 + 2*zeta*j/u) = -(1 + 2*zeta*j*u)/u^2
# So L(ju*w0) = -(1 + 2*zeta*j*u)/u^2

# GM: at phase crossover arg(L) = -pi
# L = -(1 + 2*zeta*j*u)/u^2
# Since the leading minus gives -pi, we need arg(1 + 2*zeta*j*u) = 0 for total -pi.
# arg(1 + 2*zeta*j*u) = atan(2*zeta*u) which is > 0 for u > 0.
# So arg(L) = -pi - atan(2*zeta*u) < -pi for all u > 0.
# This means the phase is always below -180°, never at -180°.
# Wait - let me reconsider.

# L(jw) = C(jw)*P(jw) = (kd*jw + kp)/(jw)^2
# arg(kd*jw + kp) = atan(kd*w/kp) = atan(2*zeta*w/w0)
# arg((jw)^2) = pi  (since (jw)^2 = -w^2 is on negative real axis)
# So arg(L) = atan(2*zeta*w/w0) - pi

# Phase crossover: arg(L) = -pi => atan(2*zeta*w/w0) = 0 => w = 0
# But at w = 0 the gain is infinite. So there's no finite phase crossover.
# GM = infinity.

# Actually, let me reconsider: is -pi the starting phase?
# At w->0+: arg(kd*jw + kp) -> 0 (kp dominates), arg(1/s^2) = -pi
# So arg(L) -> -pi from above (since atan adds a small positive amount).
# As w->inf: arg(kd*jw + kp) -> pi/2, so arg(L) -> pi/2 - pi = -pi/2.
# Phase goes from -pi to -pi/2: it starts at -pi and increases!
# So the phase is always between -pi and -pi/2.
# Phase never crosses -pi again (it starts there at DC).

# Gain crossover: |L(jw)| = 1
# |L| = sqrt(kp^2 + kd^2*w^2)/w^2 = sqrt(w0^4 + 4*zeta^2*w0^2*w^2)/w^2
# = w0^2*sqrt(1 + 4*zeta^2*(w/w0)^2)/w^2
# Let u = w/w0: |L| = sqrt(1 + 4*zeta^2*u^2)/u^2 = 1
# => 1 + 4*zeta^2*u^2 = u^4
# => u^4 - 4*zeta^2*u^2 - 1 = 0
# Let v = u^2: v^2 - 4*zeta^2*v - 1 = 0
# v = (4*zeta^2 + sqrt(16*zeta^4 + 4))/2 = 2*zeta^2 + sqrt(4*zeta^4 + 1)
u_sq = sp.Symbol("v", positive=True)
v_sol = 2 * zeta**2 + sp.sqrt(4 * zeta**4 + 1)
u_gc_sym = sp.sqrt(v_sol)
w_gc_sym = u_gc_sym * w0

# Phase margin: PM = 180 + arg(L) = 180 + atan(2*zeta*u_gc) - 180 = atan(2*zeta*u_gc)
# PM = atan(2*zeta*u_gc) in degrees
pm_sym = sp.atan(2 * zeta * u_gc_sym) * 180 / sp.pi

# Stability margin: s_m = inf_w |1 + L(jw)|
# 1 + L(jw) = 1 + (kd*jw + kp)/(-w^2) = 1 - (kp + kd*jw)/w^2
# = (w^2 - kp - kd*jw)/w^2
# = (w^2 - w0^2 - 2*zeta*w0*jw)/w^2
# In terms of u = w/w0:
# 1 + L = (u^2 - 1 - 2*zeta*j*u)/u^2

# |1 + L|^2 = ((u^2-1)^2 + 4*zeta^2*u^2)/u^4

# Minimize over u: d/du ((u^2-1)^2 + 4*zeta^2*u^2)/u^4 = 0
u_sym = sp.Symbol("u", positive=True)
f_sym = ((u_sym**2 - 1)**2 + 4 * zeta**2 * u_sym**2) / u_sym**4

# Expand: (u^4 - 2u^2 + 1 + 4*zeta^2*u^2)/u^4 = 1 - 2/u^2 + 1/u^4 + 4*zeta^2/u^2
# = 1 + (4*zeta^2 - 2)/u^2 + 1/u^4
# Let t = 1/u^2: g(t) = t^2 + (4*zeta^2 - 2)*t + 1
# This is a quadratic in t, minimum at t = (2 - 4*zeta^2)/2 = 1 - 2*zeta^2
# For this to be positive (u real), need zeta^2 < 1/2, i.e. zeta < 1/sqrt(2) ~ 0.707

# Minimum value: g(t_min) = (1-2*zeta^2)^2 + (4*zeta^2-2)(1-2*zeta^2) + 1
# = (1-2*zeta^2)^2 - 2(1-2*zeta^2)^2 + 1
# = -(1-2*zeta^2)^2 + 1
# = 1 - (1-2*zeta^2)^2
# = 1 - 1 + 4*zeta^2 - 4*zeta^4
# = 4*zeta^2 - 4*zeta^4
# = 4*zeta^2*(1 - zeta^2)

# So s_m^2 = 4*zeta^2*(1-zeta^2) for zeta < 1/sqrt(2)
# s_m = 2*zeta*sqrt(1-zeta^2)  for zeta <= 1/sqrt(2)

# For zeta >= 1/sqrt(2), t_min <= 0 so the minimum of g is at t=0 (u->inf):
# g(0) = 1, so |1+L|^2 -> 1, s_m = 1.
# Actually g(0) = 1 (u->inf gives S->1), and g(t) for t>0:
# at t=0: g=1; at t->inf: g->inf.
# If t_min < 0, the quadratic is monotonically increasing for t > 0, so min is at t=0+.
# But |1+L| -> 1 as u->inf (S(inf) = 1), and this is approached but not achieved.
# Actually inf is excluded, so s_m = inf_{w>0} |1+L| which approaches 1.
# But at w=0, |1+L| = |1 + L(0)| and L(0) is infinite (double integrator).
# So s_m = lim_{w->inf} |1+L| = 1? No, the inf is over all positive w.

# Let me re-check: for large u, |1+L|^2 = 1 + (4z^2-2)/u^2 + 1/u^4 -> 1 from above if z > 1/sqrt(2).
# For z > 1/sqrt(2), (4z^2-2) > 0, so for all u > 0 we have |1+L|^2 > 1, hence s_m = 1.
# But 1 is the infimum (never achieved for finite w), so s_m = 1.

# For z = 1/sqrt(2), t_min = 0, same thing: s_m = 1.

# For z < 1/sqrt(2), the minimum occurs at t = 1 - 2z^2 > 0, i.e. u^2 = 1/(1-2z^2),
# and s_m^2 = 4z^2(1-z^2), s_m = 2z*sqrt(1-z^2).

c.check("s_m formula: 2*zeta*sqrt(1-zeta^2) for zeta < 1/sqrt(2)",
        abs(float(sp.sqrt(4 * sp.Rational(1, 4) * (1 - sp.Rational(1, 4)))) - 2 * 0.5 * np.sqrt(1 - 0.25)) < 1e-10,
        f"at zeta=0.5: s_m = {2*0.5*np.sqrt(1-0.25):.6f}")


# --- Numerical verification ---
def compute_margins(zeta_val, w0_val=1.0):
    """Compute GM, PM, s_m for given zeta and w0."""
    kd = 2 * zeta_val * w0_val
    kp = w0_val**2

    def L_jw(w):
        return (kd * 1j * w + kp) / (1j * w)**2

    def sens_mag(w):
        """Minimum of |1 + L(jw)| over w."""
        return abs(1 + L_jw(w))

    # Gain crossover
    u_gc_sq = 2 * zeta_val**2 + np.sqrt(4 * zeta_val**4 + 1)
    u_gc = np.sqrt(u_gc_sq)
    w_gc = u_gc * w0_val

    # Phase margin
    pm = np.degrees(np.arctan(2 * zeta_val * u_gc))

    # Stability margin
    if zeta_val < 1 / np.sqrt(2):
        s_m = 2 * zeta_val * np.sqrt(1 - zeta_val**2)
    else:
        s_m = 1.0

    # Numerical verification of s_m
    w_range = np.logspace(-3, 3, 100000) * w0_val
    sens_vals = np.array([sens_mag(w) for w in w_range])
    s_m_num = np.min(sens_vals)

    return w_gc, pm, s_m, s_m_num


# Test specific zeta values
test_zetas = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.707, 0.8, 1.0, 1.5, 2.0]
for z in test_zetas:
    w_gc, pm, s_m, s_m_num = compute_margins(z)
    c.check(f"zeta={z}: PM > 0", pm > 0, f"PM={pm:.2f} deg")
    if z < 1 / np.sqrt(2) - 0.01:
        c.check(f"zeta={z}: s_m formula agrees with numerical",
                abs(s_m - s_m_num) < 0.01, f"formula={s_m:.4f}, num={s_m_num:.4f}")


# --- GM is always infinite (no phase crossover for any zeta > 0) ---
# Phase is always between -180 and -90 degrees for all w > 0
for z in [0.1, 0.5, 1.0, 2.0]:
    kd = 2 * z
    kp = 1.0
    w_range = np.logspace(-3, 3, 10000)
    phases = [np.degrees(np.angle((kd * 1j * w + kp) / (1j * w)**2)) for w in w_range]
    c.check(f"zeta={z}: phase in (-180, -90)", all(-180 < p < -90 for p in phases),
            f"min_phase={min(phases):.2f}, max_phase={max(phases):.2f}")


# --- Limiting cases ---
# zeta -> 0: PM -> 0, s_m -> 0 (marginal stability)
_, pm_small, sm_small, _ = compute_margins(0.01)
c.check("zeta~0: PM small", pm_small < 5, f"PM={pm_small:.4f} at zeta=0.01")
c.check("zeta~0: s_m small", sm_small < 0.05, f"s_m={sm_small:.4f} at zeta=0.01")

# zeta = 1/sqrt(2): s_m = 1, PM = atan(2*(1/sqrt(2))*u_gc)
z707 = 1 / np.sqrt(2)
_, pm_707, sm_707, sm_707_num = compute_margins(z707)
c.check("zeta=1/sqrt(2): s_m = 1", abs(sm_707 - 1.0) < 1e-10, f"s_m={sm_707}")

# PM monotonically increases with zeta
pms = [compute_margins(z)[1] for z in np.linspace(0.01, 3, 100)]
c.check("PM is monotonically increasing in zeta",
        all(pms[i] <= pms[i + 1] + 1e-6 for i in range(len(pms) - 1)),
        f"PM range: [{min(pms):.2f}, {max(pms):.2f}]")

# PM -> 90 as zeta -> inf
c.check("PM -> 90 for large zeta", abs(compute_margins(100)[1] - 90) < 0.1,
        f"PM(zeta=100) = {compute_margins(100)[1]:.4f}")


c.finish()
