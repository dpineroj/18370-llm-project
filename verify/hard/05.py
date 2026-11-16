"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp
import control as ct

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.loops import assert_internally_stable  # noqa: E402

c = Checks("1.5.hard")
s = sp.symbols("s")
k = sp.symbols("k", positive=True)
P = 1 / (10 * s + 1)
H = sp.cancel(P / (1 + k * P))
T = sp.cancel(k * H)
c.check(
    "disturbance channel and DC error",
    H == 1 / (10 * s + k + 1) and sp.simplify(1 - T.subs(s, 0) - 1 / (1 + k)) == 0,
)
c.check("exact reference endpoint", 1 / (1 + sp.Integer(9)) == sp.Rational(1, 10))
c.check("exact disturbance endpoint", 1 / (20 * (1 + sp.Integer(4))) == sp.Rational(1, 100))
gang = assert_internally_stable(ct.tf([1], [10, 1]), ct.tf([9], [1]))
c.check("all four internal channels stable at minimum", len(gang) == 4)
c.check(
    "minimum is 9 and disturbance norm is below threshold",
    1 / np.sqrt(20 * 10) < 0.1 and 1 / (1 + 8.99) > 0.1,
)
c.check("negative control: disturbance-only choice fails reference", 1 / (1 + 4) > 0.1)

c.finish()
