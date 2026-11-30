"""Q2 d351: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d351")
a, b, x, v, u, r = sp.symbols("a b x v u r")
x2 = a * (a * x + b * v) + b * u
checks.check(
    "Deadbeat tracking with actuator latency",
    sp.simplify(sp.solve(x2 - r, u)[0] - (r - a**2 * x - a * b * v) / b) == 0,
)
checks.finish()
