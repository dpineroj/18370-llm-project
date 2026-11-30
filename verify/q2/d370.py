"""Q2 d370: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d370")
S = sp.Matrix([[2, 1], [3, 2]])
C = sp.Matrix([[1, 4]])
x = sp.Matrix(sp.symbols("x:2"))
A = sp.Matrix([[1, -2], [2, -4]])
checks.check(
    "Similarity and an unknown initial state",
    C * S.inv() * S * x == C * x and C * S.inv() * (S * A * S.inv()) * S * x == C * A * x,
)
checks.finish()
