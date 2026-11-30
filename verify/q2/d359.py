"""Q2 d359: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d359")
s, a, b, c, k = sp.symbols("s a b c k")
R = sp.Matrix([[s - a, -b], [c, 0]])
M = sp.Matrix([[1, 0], [-k, 1]])
checks.check(
    "State feedback and invariant zeros",
    R * M == sp.Matrix([[s - a + b * k, -b], [c, 0]]) and M.det() == 1,
)
checks.finish()
