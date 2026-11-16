"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp
import control as ct

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402
from _lib.loops import assert_internally_stable  # noqa: E402

c = Checks("1.7.hard")
s = sp.symbols("s")
alpha = sp.symbols("alpha", real=True)
P = 1 / (s - (2 * alpha - 1))
c.check(
    "exact characteristic closed-loop factor",
    sp.cancel(1 + 2 * P) == (s - 2 * alpha + 3) / (s - 2 * alpha + 1),
)
c.check(
    "exact endpoint and crossing poles",
    (2 * alpha - 3).subs(alpha, 0) == -3
    and (2 * alpha - 3).subs(alpha, 1) == -1
    and (2 * alpha - 1).subs(alpha, sp.Rational(1, 2)) == 0,
)
counts = []
for a in np.linspace(0, 1, 101):
    gang = assert_internally_stable(ct.tf([1], [1, 1 - 2 * a]), ct.tf([2], [1]))
    counts.append(int(2 * a - 1 > 0))
c.check(
    "continuous family internally stable with varying plant RHP count",
    min(counts) == 0 and max(counts) == 1 and len(gang) == 4,
)
rejected = False
try:
    assert_internally_stable(ct.tf([1], [1, -1]), ct.tf([0], [1]))
except AssertionError:
    rejected = True
c.check("negative control: zero controller fails at unstable endpoint", rejected)

c.finish()
