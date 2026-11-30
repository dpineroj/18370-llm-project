"""Q2 d261: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d261")
l, m, n = sp.symbols("l m n")
A = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, -5, -6]])
C = sp.Matrix([[0, 1, 0]])
v = sp.Matrix([1, 0, 0])
E = A - sp.Matrix([l, m, n]) * C
checks.check(
    "Detecting motion in a root-locus plant", E * v == sp.zeros(3, 1) and C * v == sp.zeros(1, 1)
)
checks.finish()
