"""Q2 d318: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d318")
C, h, r, a, v, F = sp.symbols("C h r a v F")
got = sp.solve(C * v + h * (r - a) - F, F)[0]
checks.check("Thermal feedforward", sp.expand(got - C * v - h * (r - a)) == 0)
checks.finish()
