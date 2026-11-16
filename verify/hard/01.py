"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad
from math import factorial

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.1.hard")
s = sp.symbols("s")
# Repeated stable poles include polynomial times exponential impulse responses.
for a in (0.25, 1.0, 3.0):
    for n in (1, 2, 3, 5):
        horizon = 200 / a
        value = quad(lambda t: t ** (n - 1) * np.exp(-a * t) / factorial(n - 1), 0, horizon)[0]
        expected = a ** (-n)
        freq = np.geomspace(1e-8, 1e4, 800)
        hinf = max(abs((a + 1j * freq) ** (-n)))
        c.check(
            f"repeated pole a={a}, n={n}: finite integral and sharp bound",
            np.isclose(value, expected, rtol=1e-9) and hinf <= value * (1 + 1e-9),
        )
# Sign-changing impulse: L1 bound remains true, equality generally does not.
g = lambda t: np.exp(-t) * (1 - 2 * t)
l1 = quad(lambda t: abs(g(t)), 0, 100, points=[0.5])[0]
freq = np.r_[0.0, np.geomspace(1e-6, 1e4, 2000)]
hinf = max(abs((1j * freq - 1) / (1j * freq + 1) ** 2))
c.check("sign-changing example has strict L-infinity <= L1", hinf < l1)
c.check("negative control: replacing L1 by signed integral fails", abs(quad(g, 0, 100)[0]) < l1)

c.finish()
