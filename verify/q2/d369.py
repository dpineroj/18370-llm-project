"""Q2 d369: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d369")
P, k, b, r, d, y = sp.symbols("P k b r d y")
sol = sp.solve(y - P * (k * (b * r - y) + d), y)[0]
checks.check(
    "Feedback with a constant command weight",
    sp.simplify(sol.diff(d) - P / (1 + k * P)) == 0 and sol.diff(d).diff(b) == 0,
)
checks.finish()
