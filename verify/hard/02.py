"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.2.hard")
s = sp.symbols("s")
G = (s + 2) / (4 * s + 1)
D = sp.limit(G, s, sp.oo)
c.check(
    "feedthrough and positive exponential tail",
    D == sp.Rational(1, 4) and sp.cancel(G - D - sp.Rational(7, 16) / (s + sp.Rational(1, 4))) == 0,
)
gain = float(D) + quad(lambda t: 7 / 16 * np.exp(-t / 4), 0, 400)[0]
c.check("total variation including delta equals 2", abs(gain - 2) < 1e-12)
t = sp.symbols("t", nonnegative=True)
y = 2 - sp.Rational(7, 4) * sp.exp(-t / 4)
c.check(
    "claimed step obeys differential equation and jump",
    sp.simplify(4 * sp.diff(y, t) + y - 2) == 0 and y.subs(t, 0) == sp.Rational(1, 4),
)
c.check(
    "step supremum via exact limit, no finite-time attainment required",
    sp.limit(y, t, sp.oo) == 2 and sp.diff(y, t).is_positive,
)
c.check("negative control: omit feedthrough gives wrong gain", abs(gain - 7 / 4) > 0.1)

c.finish()
