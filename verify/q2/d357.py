"""Q2 d357: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d357")
b = sp.Symbol("b", positive=True)
y, d = sp.symbols("y d")
m = y + b - d
first = sp.solve(m - (y - b), d)[0]
checks.check("Backlash take-up after reversal", first == 2 * b and m.diff(d) == -1)
checks.finish()
