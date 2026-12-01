"""Q2 d407 (copied from Q3 d088): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d407")
z = sp.symbols("z")
poly = sp.Matrix([[sp.Rational(1, 2), -sp.Rational(1, 16)], [1, 0]]).charpoly(z).as_expr()
c.check("Sampled servo with a delayed update", sp.expand(poly - (z - sp.Rational(1, 4)) ** 2) == 0)
c.finish()
