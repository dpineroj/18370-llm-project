"""Q2 d344: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d344")
a, b, c, E, l, x, e, u, w, v = sp.symbols("a b c E l x e u w v")
dx = a * x + b * u + E * w
dh = a * (x + e) + b * u + l * (c * x + v - c * (x + e))
checks.check(
    "Observer noise injection sign", sp.expand(dh - dx - ((a - l * c) * e - E * w + l * v)) == 0
)
checks.finish()
