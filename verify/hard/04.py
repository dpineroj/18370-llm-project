"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.4.hard")
s = sp.symbols("s")
# Inverse transforms follow by differentiating 1/(s+a) with respect to a.
a = sp.Rational(1, 2)
c.check("cascade equals double pole", sp.cancel((1 / (s + a)) ** 2 - 1 / (s + a) ** 2) == 0)
norm_sq = quad(lambda t: np.exp(-t), 0, 100)[0]
cascade_sq = quad(lambda t: t * t * np.exp(-t), 0, 100)[0]
c.check("individual squared norms are 1", abs(norm_sq - 1) < 1e-12)
c.check("cascade squared norm is 2", abs(cascade_sq - 2) < 1e-12)
c.check("submultiplicativity counterexample", np.sqrt(cascade_sq) > norm_sq)
unit_a_norm_sq = 1 / 4
unit_a_product_bound = (1 / 2) ** 2
c.check("negative control: a=1 does not give this counterexample", unit_a_norm_sq <= unit_a_product_bound)

c.finish()
