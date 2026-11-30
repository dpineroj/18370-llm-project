"""Q2 d350: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d350")
x, y, T, h = sp.symbols("x y T h", real=True)
z = x + sp.I * y
den = (x + 1) ** 2 + y**2
expr = (sp.re((z - 1) / (z + 1)) * 2 + h * T) * den
checks.check(
    "Bilinear mapping of damping boundary",
    sp.simplify(expr - 2 * (x * x + y * y - 1) - h * T * den) == 0,
)
checks.finish()
