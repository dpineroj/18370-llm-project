"""Verify 1.7.medium: PM(zeta) = arctan( 2 zeta / sqrt(sqrt(1 + 4 zeta^4) - 2 zeta^2) ).

Equivalent: arccos( sqrt(1 + 4 zeta^4) - 2 zeta^2 ). Independent of omega_n; increasing
from 0 (zeta -> 0) to 90 deg (zeta -> inf).
"""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.7.medium")


def pm_claim(z):
    return np.degrees(np.arctan(2 * z / np.sqrt(np.sqrt(1 + 4 * z**4) - 2 * z**2)))


def pm_sweep(z, wn):
    L = lambda w: wn**2 / (1j * w * (1j * w + 2 * z * wn))  # noqa: E731
    w = np.logspace(-6, 6, 200001) * wn
    m = np.abs(L(w)) - 1
    idx = np.nonzero(np.sign(m[:-1]) != np.sign(m[1:]))[0]
    crossings = [brentq(lambda x: abs(L(x)) - 1, w[i], w[i + 1], xtol=1e-14) for i in idx]
    pms = [180 + np.degrees(np.angle(L(wc))) for wc in crossings]
    return crossings, pms


rng = np.random.default_rng(3)
worst, count_ok = 0.0, True
for z in np.r_[rng.uniform(0.01, 5, 25), [1e-3, 50.0]]:
    for wn in (0.3, 1.0, 40.0):
        cs, pms = pm_sweep(z, wn)
        count_ok &= len(cs) == 1
        worst = max(worst, abs(pms[0] - pm_claim(z)))
c.check("dense sweep (2e5 pts): exactly one gain crossover in every case", count_ok)
c.check("sweep PM matches closed form for 27 zeta x 3 omega_n", worst < 1e-8, f"max {worst:.1e} deg")

zz = np.linspace(0.01, 10, 1000)
c.check("equivalent form arccos(sqrt(1+4z^4) - 2z^2)",
        np.allclose(pm_claim(zz), np.degrees(np.arccos(np.sqrt(1 + 4 * zz**4) - 2 * zz**2))))
c.check("monotone increasing in zeta", np.all(np.diff(pm_claim(zz)) > 0))
c.check("limit zeta->0: PM ~ 2 zeta rad", abs(np.radians(pm_claim(1e-4)) / 2e-4 - 1) < 1e-3)
c.check("limit zeta->inf: PM -> 90 deg", abs(pm_claim(1e3) - 90) < 1e-4)
c.check("PM = 45 deg at zeta = 2^(-5/4)", abs(pm_claim(2 ** -1.25) - 45) < 1e-9)
c.check("units: radians-to-degrees and omega_n independence", count_ok and worst < 1e-8)
c.finish()
