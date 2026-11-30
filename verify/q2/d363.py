"""Q2 d363: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d363")
b = sp.symbols("b", positive=True)
x = sp.Function("x")(b)
eq = sp.diff(x**3 + b * x, b)
got = sp.solve(eq, x.diff(b))[0]
checks.check("Parametric equilibrium sensitivity", sp.simplify(got + x / (3 * x**2 + b)) == 0)
checks.finish()
