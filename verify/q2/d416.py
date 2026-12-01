"""Q2 d416 (copied from Q3 d097): independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("q2.d416")
A = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-12, 12, -3, 3], [4, -4, 1, -1]])
v = sp.Matrix([0, 0, 1, 1])
drift = A * v
c.check(
    "Internal versus relative torsional motion",
    drift != sp.zeros(4, 1) and A * drift == sp.zeros(4, 1),
)
c.finish()
