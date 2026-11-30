"""Q2 d366: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d366")
t = sp.symbols("t", positive=True)
A = sp.Matrix([[-1, 1], [0, -1]])
E = (t * A).exp()
checks.check(
    "No finite settling of an autonomous linear state", sp.simplify(E * (-t * A).exp()) == sp.eye(2)
)
checks.finish()
