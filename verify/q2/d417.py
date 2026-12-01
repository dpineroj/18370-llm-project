"""Q2 d417 (copied from Q3 d098): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d417")
s, k = sp.symbols("s k")
M = sp.Matrix([[sp.Rational(1, 2) * s**2 + s + 3, -3], [-3 - k, 9]])
stiffness = sp.expand(M.det()).subs(s, 0)
c.check("Massless junction under feedback", sp.expand(stiffness) == 18 - 3 * k)
c.finish()
