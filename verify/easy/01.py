"""Verify 1.1.easy: ||g||_1 of the impulse response of 1/(tau s + 1) equals 1 for tau > 0."""

import pathlib
import sys

import control
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

CLAIM = 1.0
c = Checks("1.1.easy")
rng = np.random.default_rng(0)

# 1. Quadrature of |g| for random tau, including extreme values (limiting cases).
taus = np.concatenate([rng.uniform(0.01, 100, 20), [1e-3, 1e3]])
vals = []
for tau in taus:
    v, _ = quad(lambda t, tau=tau: abs(np.exp(-t / tau) / tau), 0, np.inf, limit=200)
    vals.append(v)
c.check("quadrature of |g| = 1 for 22 tau values (incl. 1e-3, 1e3)",
        np.allclose(vals, CLAIM, atol=1e-8), f"max dev {max(abs(np.array(vals) - 1)):.1e}")

# 2. Independent route: python-control impulse response + trapezoid on |g|.
for tau in (0.2, 3.0):
    t = np.linspace(0, 50 * tau, 400001)
    _, g = control.impulse_response(control.tf([1], [tau, 1]), T=t)
    c.check(f"control.impulse_response + trapezoid, tau={tau}",
            abs(np.trapezoid(np.abs(g), t) - CLAIM) < 1e-6)

# 3. Structural: g >= 0, so ||g||_1 = integral of g = G(0) = 1.
t = np.linspace(0, 20, 1001)
c.check("g(t) >= 0 for t >= 0 (so ||g||_1 = G(0) = 1)", np.all(np.exp(-t) >= 0))

# 4. Units: g has units 1/s, dt has units s, so the norm is dimensionless; independent of tau.
c.check("value independent of tau (dimensionless)", np.ptp(vals) < 1e-8)
c.finish()
