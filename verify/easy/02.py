"""Verify 1.2.easy: first-order step response times.

Claims: rise (10-90%) = tau ln 9 ~ 2.197 tau (~2 tau); settling 1% = tau ln 100 ~ 4.605 tau,
2% = tau ln 50 ~ 3.912 tau, 5% = tau ln 20 ~ 2.996 tau.
"""

import pathlib
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.2.easy")
CLAIM = {"rise": np.log(9), 0.01: np.log(100), 0.02: np.log(50), 0.05: np.log(20)}
STATED = {"rise": 2.0, 0.01: 4.6, 0.02: 4.0, 0.05: 3.0}

for tau in (0.05, 1.0, 13.0):  # scaling check across three orders of magnitude
    sol = solve_ivp(lambda t, x: (-x + 1.0) / tau, (0, 15 * tau), [0.0],
                    method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
    y = lambda t: sol.sol(t)[0]  # noqa: E731
    t10 = brentq(lambda t: y(t) - 0.1, 0, 15 * tau, xtol=1e-14)
    t90 = brentq(lambda t: y(t) - 0.9, 0, 15 * tau, xtol=1e-14)
    measured = {"rise": (t90 - t10) / tau}
    grid = np.linspace(0, 15 * tau, 300001)
    err = np.abs(y(grid) - 1.0)
    for p in (0.01, 0.02, 0.05):
        last_out = grid[np.nonzero(err > p)[0][-1]]  # last time outside the band
        ts = brentq(lambda t, p=p: abs(y(t) - 1.0) - p, last_out, last_out + 15 * tau / 300000 * 2)
        measured[p] = ts / tau
    for key, claim in CLAIM.items():
        c.check(f"tau={tau}: {key} = {claim:.6f} tau (simulated {measured[key]:.6f})",
                abs(measured[key] - claim) < 1e-6)

# Stated approximations hold to the precision the problem implies.
for key, claim in CLAIM.items():
    rel = abs(claim - STATED[key]) / STATED[key]
    c.check(f"'approximately {STATED[key]} tau' for {key}: rel. diff {rel:.3%}", rel < 0.11)
# Monotone response (no overshoot), so first entry into the band = settling time.
c.check("simulated response strictly monotone on the time grid", np.all(np.diff(y(grid)) > 0))
c.finish()
