"""Q2 d358: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d358")
A, w, a, t = sp.symbols("A w a t", positive=True)
y = A * sp.sin(w * t)
du = sp.expand_trig(sp.diff(y.diff(t) + a * y, t))
x = du.subs(t, 0)
z = du.subs(t, sp.pi / (2 * w))
checks.check(
    "First-order command feasibility under slew limit",
    sp.simplify(x * x + z * z - A**2 * w**2 * (a * a + w * w)) == 0,
)
checks.finish()
