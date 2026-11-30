"""Q2 d376: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d376")
u, h, t = sp.symbols("u h t", positive=True)
b = t * u / h
a = (1 - t) * u / sp.sqrt(h)
checks.check(
    "Pressure tank leak distinguishability",
    sp.simplify(a * sp.sqrt(h) + b * h - u) == 0 and b.diff(t) != 0,
)
checks.finish()
