"""Verify 1.53.medium: Vehicle steering stability margins.

P(s) = (gamma*s + 1)/s^2,  C(s) = numerator / denominator as given.
With gamma=0.5, k1=1, k2=0.914, l1=2.828, l2=4.
Compute stability margins numerically.
"""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq
import control as ct

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.53.medium")

# Parameters
gamma = 0.5
k1 = 1.0
k2 = 0.914
l1 = 2.828
l2 = 4.0

# Controller coefficients
cn2 = k1 * l1 + k2 * l2  # coefficient of s in numerator
cn1 = k1 * l2             # constant term in numerator

cd2 = 1.0  # s^2 coefficient (monic)
cd1 = gamma * k1 + k2 + l1  # s coefficient
cd0 = k1 + l2 + k2 * l1 - gamma * k2 * l2  # constant

# Verify coefficient computation
c.check("cn2 = k1*l1 + k2*l2 = 6.484", abs(cn2 - 6.484) < 1e-10, f"cn2={cn2}")
c.check("cn1 = k1*l2 = 4.0", abs(cn1 - 4.0) < 1e-10, f"cn1={cn1}")
c.check("cd1 = gamma*k1+k2+l1 = 4.242", abs(cd1 - 4.242) < 1e-10, f"cd1={cd1}")
cd0_expected = 1 + 4 + 0.914 * 2.828 - 0.5 * 0.914 * 4.0
c.check("cd0 matches expected", abs(cd0 - cd0_expected) < 1e-10, f"cd0={cd0}, expected={cd0_expected}")


def L_jw(w):
    """Loop transfer function L(jw) = P(jw) * C(jw)."""
    s = 1j * w
    if abs(w) < 1e-15:
        return np.inf
    P = (gamma * s + 1) / s**2
    C_num = s * cn2 + cn1
    C_den = s**2 + cd1 * s + cd0
    return P * C_num / C_den


# --- 1. Find gain crossovers: |L(jw)| = 1
w_scan = np.logspace(-3, 3, 100000)
mags = np.array([abs(L_jw(w)) for w in w_scan])

gc_indices = []
for i in range(len(mags) - 1):
    if (mags[i] - 1) * (mags[i + 1] - 1) < 0:
        gc_indices.append(i)

c.check("exactly one gain crossover found", len(gc_indices) == 1, f"found {len(gc_indices)}")


def mag_minus_one(w):
    return abs(L_jw(w)) - 1


gain_crossovers = []
for idx in gc_indices:
    w_gc = brentq(mag_minus_one, w_scan[idx], w_scan[idx + 1], xtol=1e-14)
    gain_crossovers.append(w_gc)

for wgc in gain_crossovers:
    c.check(f"|L(jw_gc)| = 1 at w_gc={wgc:.4f}", abs(abs(L_jw(wgc)) - 1) < 1e-10,
            f"|L| = {abs(L_jw(wgc)):.12f}")


# --- 2. Phase margin at gain crossover
phase_margins = []
for wgc in gain_crossovers:
    ph = np.angle(L_jw(wgc))
    pm = 180 + np.degrees(ph)
    phase_margins.append(pm)

c.check("phase margin approximately 44 deg", abs(phase_margins[0] - 44.08) < 0.1,
        f"PM = {phase_margins[0]:.4f} deg")
c.check("phase margin is positive (stable)", phase_margins[0] > 0,
        f"PM = {phase_margins[0]:.4f} deg")


# --- 3. Find phase crossovers: angle(L(jw)) = -180 deg
def phase_L(w):
    return np.degrees(np.angle(L_jw(w)))


phases = np.array([phase_L(w) for w in w_scan])

pc_indices = []
for i in range(len(phases) - 1):
    p1, p2 = phases[i], phases[i + 1]
    if abs(p2 - p1) > 90:
        continue
    if (p1 + 180) * (p2 + 180) < 0:
        pc_indices.append(i)

# Should find no phase crossover => infinite gain margin
c.check("no phase crossover found (infinite GM)", len(pc_indices) == 0,
        f"found {len(pc_indices)} crossings")


# --- 4. Verify with python-control
P_tf = ct.tf([gamma, 1], [1, 0, 0])
C_tf = ct.tf([cn2, cn1], [cd2, cd1, cd0])
L_tf = P_tf * C_tf

gm_ct, pm_ct, _, wgc_ct = ct.margin(L_tf)

c.check("python-control PM agrees (within 0.1 deg)", abs(pm_ct - phase_margins[0]) < 0.1,
        f"ct_PM={pm_ct:.4f}, ours={phase_margins[0]:.4f}")
c.check("python-control w_gc agrees", abs(wgc_ct - gain_crossovers[0]) < 0.01,
        f"ct_wgc={wgc_ct:.4f}, ours={gain_crossovers[0]:.4f}")

# Closed-loop poles
CL = ct.feedback(L_tf)
cl_poles = CL.poles()
c.check("all closed-loop poles in LHP", all(p.real < -1e-10 for p in cl_poles),
        f"poles = {cl_poles}")

# --- 5. Controller pole stability
disc = cd1**2 - 4 * cd0
re_part = -cd1 / 2
c.check("controller poles are in LHP", re_part < 0, f"real part = {re_part:.4f}")

# Plant zero location
c.check("plant zero at s = -1/gamma = -2", abs(-1 / gamma - (-2)) < 1e-10,
        f"zero at s = {-1/gamma}")

# --- 6. Negative control: perturbing gamma changes the margin
L_jw_pert = lambda w: (0.6 * 1j * w + 1) / (1j * w)**2 * (cn2 * 1j * w + cn1) / ((1j * w)**2 + cd1 * 1j * w + cd0)
mags_pert = [abs(L_jw_pert(w)) for w in w_scan]
gc_pert = [i for i in range(len(mags_pert) - 1) if (mags_pert[i] - 1) * (mags_pert[i + 1] - 1) < 0]
if gc_pert:
    w_gc_pert = brentq(lambda w: abs(L_jw_pert(w)) - 1, w_scan[gc_pert[0]], w_scan[gc_pert[0] + 1])
    pm_pert = 180 + np.degrees(np.angle(L_jw_pert(w_gc_pert)))
    c.check("perturbing gamma changes PM (negative control)", abs(pm_pert - phase_margins[0]) > 1,
            f"PM_original={phase_margins[0]:.2f}, PM_perturbed={pm_pert:.2f}")

# --- 7. Stability margin s_m = min_w |1 + L(jw)| (grid search + local refinement)
from scipy.optimize import minimize_scalar  # noqa: E402

dist = np.array([abs(1 + L_jw(w)) for w in w_scan])
i_min = int(np.argmin(dist))
res = minimize_scalar(lambda w: abs(1 + L_jw(w)),
                      bounds=(w_scan[max(i_min - 1, 0)], w_scan[i_min + 1]), method="bounded",
                      options={"xatol": 1e-10})
s_m, w_sm = res.fun, res.x
c.check("stability margin s_m ~ 0.670 at w ~ 1.84 rad/s",
        abs(s_m - 0.670) < 1e-3 and abs(w_sm - 1.84) < 5e-3, f"s_m={s_m:.6f}, w={w_sm:.5f}")
c.check("max sensitivity M_s = 1/s_m ~ 1.49", abs(1 / s_m - 1.49) < 5e-3, f"M_s={1/s_m:.5f}")

print(f"\nResults: PM = {phase_margins[0]:.2f} deg, GM = inf, w_gc = {gain_crossovers[0]:.4f}")

c.finish()
