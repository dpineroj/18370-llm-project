"""Q2 d345: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d345")
b = sp.symbols("b", real=True)
E = sp.Matrix([[1, 2], [3, 4]])
B = sp.Matrix([2, -1])
H = E * B
checks.check(
    "Input scaling in a reachability Gramian", (E * (b * B)) * (E * (b * B)).T == b**2 * H * H.T
)
checks.finish()
