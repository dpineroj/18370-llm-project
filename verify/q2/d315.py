"""Q2 d315: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d315")
a, s = sp.symbols("a s", positive=True)
X = s / (s + a)
Y = a / (s + a)
checks.check(
    "Asymptotic Bode corners in a parallel sum",
    sp.simplify(X + Y) == 1 and sp.simplify((X * Y).subs(s, a)) == sp.Rational(1, 4),
)
checks.finish()
