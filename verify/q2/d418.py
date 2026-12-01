"""Q2 d418 (copied from Q3 d099): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d418")
k = sp.symbols("k", real=True)
J = (1 + k**2) / (2 * (2 + k))
stationary = sp.solve(J.diff(k), k)
feasible = [v for v in stationary if v > -2]
c.check(
    "Impulse energy with actuator feedback",
    feasible == [sp.sqrt(5) - 2] and J.diff(k, 2).subs(k, feasible[0]) > 0,
)
c.finish()
