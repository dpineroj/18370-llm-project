"""Q2 d323: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d323")
a, b = sp.symbols("a b", positive=True)
x, v = sp.symbols("x v")
J = a * x**2 + b * (v - x) ** 2
sol = sp.solve(J.diff(x), x)[0]
checks.check(
    "Parallel actuator allocation",
    sp.simplify(sol - b * v / (a + b)) == 0
    and sp.simplify(v - sol - a * v / (a + b)) == 0
    and J.diff(x, 2).is_positive,
)
checks.finish()
