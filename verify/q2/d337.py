"""Q2 d337: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d337")
a, b, k, r = sp.symbols("a b k r", positive=True)
rate = a - b * k
boundary = sp.solve(rate + r, k)[0]
checks.check(
    "Robust decay for scalar uncertain plant",
    boundary == (a + r) / b and rate.diff(a) > 0 and rate.diff(b).is_negative,
)
checks.finish()
