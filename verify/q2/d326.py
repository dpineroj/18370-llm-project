"""Q2 d326: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d326")
a, b, c, l, m = sp.symbols("a b c l m")
A = sp.Matrix([[a, b], [0, c]])
C = sp.Matrix([[0, 1]])
L = sp.Matrix([l, m])
v = sp.Matrix([1, 0])
checks.check("Unobservable output injection", (A - L * C) * v == a * v)
checks.finish()
