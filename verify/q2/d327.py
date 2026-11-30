"""Q2 d327: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d327")
a, b, c, t = sp.symbols("a b c t")
A = sp.Matrix([[a, 0], [b, c]])
B = sp.Matrix([0, 1])
w = sp.Matrix([[1, 0]])
checks.check(
    "Finite-horizon unreachable target",
    w * A == a * w and w * B == sp.zeros(1, 1) and sp.exp(a * t) * 0 == 0,
)
checks.finish()
