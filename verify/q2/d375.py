"""Q2 d375: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d375")
h, k = sp.symbols("h k", positive=True)
multiplier = 1 - k * h
upper = sp.solve(multiplier + 1, k)[0]
checks.check(
    "Uncertainty in a clocked control update",
    upper == 2 / h and sp.simplify(1 - multiplier**2 - k * h * (2 - k * h)) == 0,
)
checks.finish()
