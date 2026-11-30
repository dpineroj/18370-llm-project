"""Q2 d348: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d348")
t, T, a = sp.symbols("t T a", positive=True)
g = sp.integrate(sp.exp(-a * (T - t)) * sp.exp(-a * t), (t, 0, T))
checks.check("Exponential hold in a scalar servo", sp.simplify(g - T * sp.exp(-a * T)) == 0)
checks.finish()
