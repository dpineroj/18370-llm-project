"""Q2 d330: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d330")
s, a, b, c, k, f = sp.symbols("s a b c k f")
P = 1 / (s + a)
D = 1 / ((s + b) * (s + c))
T = (P * f + D) / (1 + k * P)
checks.check(
    "Weighted disturbance cancellation",
    sp.factor(sp.solve(T, f)[0] + (s + a) / ((s + b) * (s + c))) == 0,
)
checks.finish()
