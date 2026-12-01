"""Q2 d412 (copied from Q3 d093): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d412")
p = sp.symbols("p", positive=True)
T = -3 * p / (4 * p + 15 * sp.I)
ratio = sp.simplify(T * sp.conjugate(T) / (sp.Rational(3, 4) ** 2))
solution = sp.solve_univariate_inequality(ratio <= sp.Rational(1, 10), p)
c.check("Sensor-noise attenuation with feedback", solution == (p <= sp.Rational(5, 4)))
c.finish()
