"""Verify 1.14.medium: m >= 1.5^{-(1-W)/W}, W = (2/pi) arctan(0.05)  (~4.359e-6)."""

import pathlib
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.14.medium")
CLAIM = 1.5 ** (1 - np.pi / (2 * np.arctan(0.05)))
a = 2.0

W, _ = quad(lambda w: a / (a**2 + w**2) / np.pi, -0.1, 0.1, epsabs=1e-14)
Wtot = quad(lambda w: a / (a**2 + w**2) / np.pi, -np.inf, np.inf)[0]
c.check("Poisson weight integrates to 1", abs(Wtot - 1) < 1e-10)
bound = 1.5 ** (-(1 - W) / W)
c.check("bound from quadrature weights matches claim", abs(bound - CLAIM) / CLAIM < 1e-8,
        f"{bound:.6e} vs {CLAIM:.6e}")
c.check("closed form equals 4.359e-6 to 4 s.f.", f"{CLAIM:.3e}" == "4.359e-06", f"{CLAIM:.6e}")
mp.mp.dps = 30
c.check("high-precision evaluation agrees",
        abs(float(mp.mpf(1.5) ** (1 - mp.pi / (2 * mp.atan(mp.mpf(1) / 20)))) - CLAIM) / CLAIM < 1e-12)

# Interpolation: P(2) = 0 -> S(2) = 1 for any internally stabilizing C; spot-check designs,
# and confirm no design with ||S||_inf <= 1.5 beats the bound.
rng = np.random.default_rng(11)
Pn, Pd = [4, -8], [1, 2, 1]
found, viol = 0, 0
for _ in range(4000):
    # random first/second-order controller
    cn = rng.normal(size=rng.integers(1, 3)) * rng.uniform(0.01, 3)
    cd = np.r_[1.0, rng.uniform(0, 5, size=rng.integers(1, 3))]
    chi = np.polyadd(np.polymul(Pn, cn), np.polymul(Pd, cd))
    if np.max(np.roots(chi).real) >= 0:
        continue
    Snum, Sden = np.polymul(Pd, cd), chi
    w = np.r_[np.linspace(0, 0.1, 400), np.logspace(-1, 3, 4000)]
    Sv = np.abs(np.polyval(Snum, 1j * w) / np.polyval(Sden, 1j * w))
    if abs(np.polyval(Snum, 2.0) / np.polyval(Sden, 2.0) - 1) > 1e-9:
        viol += 1
    if Sv.max() <= 1.5:
        found += 1
        viol += Sv[w <= 0.1].max() < CLAIM
c.check("S(2) = 1 and no admissible design violates the bound (random search)",
        viol == 0, f"{found} designs with ||S||inf <= 1.5")
c.finish()
