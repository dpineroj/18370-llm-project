"""Q2 d342: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d342")
s, a, z = sp.symbols("s a z", positive=True)
F = sp.cancel(1 / ((s - z) / (s + a)))
num, den = sp.fraction(F)
checks.check(
    "Stability of an inverse realization", den.subs(s, z) == 0 and num.subs(s, z).is_nonzero
)
checks.finish()
