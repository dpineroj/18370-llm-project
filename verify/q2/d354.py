"""Q2 d354: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d354")
a, b, c, d, w = sp.symbols("a b c d w")
frac = sp.solve(w * a - (1 - w) * c, w)[0]
v = frac * b + (1 - frac) * d
checks.check("Relay sliding velocity", sp.simplify(v - (b * c + a * d) / (a + c)) == 0)
checks.finish()
