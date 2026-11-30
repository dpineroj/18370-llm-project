"""Q2 d347: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d347")
A = sp.Matrix([[1, 2], [3, 1]])
B = sp.Matrix([1, 3])
x = sp.Matrix(sp.symbols("x:2"))
v = sp.Symbol("v")
z = A * (A * x + B * v) - B * v
checks.check(
    "Multirate actuator lifting", sp.simplify(z - A**2 * x - (A * B - B) * v) == sp.zeros(2, 1)
)
checks.finish()
