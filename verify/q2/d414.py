"""Q2 d414 (copied from Q3 d095): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d414")
l = sp.symbols("l", real=True)
z = sp.Symbol("z")
A = sp.diag(5, 7) - sp.Matrix([l, -2 * l]) * sp.Matrix([[1, 1]])
poly = A.charpoly(z).as_expr()
conditions = [poly.subs(z, 1) > 0, poly.subs(z, -1) > 0, poly.subs(z, 0) < 1]
stable = sp.reduce_inequalities(conditions, l)
c.check(
    "Strict quadratic Jury interval", stable.as_set() == sp.Interval.open(-12, -sp.Rational(34, 3))
)
c.finish()
