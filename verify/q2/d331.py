"""Q2 d331: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d331")
s, p = sp.symbols("s p")
a, b = sp.symbols("a b", nonzero=True)
P = 1 / (s - p)
S = sp.cancel(1 / (1 + P * a / b))
checks.check(
    "Unstable plant reference interpolation", S.subs(s, p) == 0 and (1 - S).subs(s, p) == 1
)
checks.finish()
