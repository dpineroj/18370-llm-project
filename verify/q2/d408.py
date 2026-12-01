"""Q2 d408 (copied from Q3 d089): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d408")
k, s = sp.symbols("k s")
A = sp.Matrix([[0, 1, 0], [-25, -sp.Rational(1, 5), sp.Rational(1, 5)], [0, -k, -1]])
a, b, linear, d = sp.Poly(5 * A.charpoly(s).as_expr(), s).all_coeffs()
c.check("Active damping with actuator lag", sp.expand(b * linear - a * d) == 6 * k + 131 and d > 0)
c.finish()
