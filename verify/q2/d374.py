"""Q2 d374: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d374")
x, y, d = sp.symbols("x y d", nonzero=True)
shifted = sp.Matrix([x + d, y - d])
original = sp.Matrix([x, y])
C = sp.Matrix([[1, 1]])
checks.check(
    "Equilibrium of two integrators sharing an error",
    C * shifted == C * original and shifted != original,
)
checks.finish()
