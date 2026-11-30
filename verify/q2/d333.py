"""Q2 d333: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d333")
x, z = sp.symbols("x z", positive=True)
D = (1 - x**2) ** 2 + 4 * z**2 * x**2
slope = x * sp.diff(-sp.log(D) / 2, x)
checks.check(
    "Magnitude slope at a pole pair",
    sp.simplify(slope - (2 * x**2 * (1 - x**2) - 4 * z**2 * x**2) / D) == 0,
)
checks.finish()
