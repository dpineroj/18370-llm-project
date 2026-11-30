"""Q2 d338: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d338")
a, e, x = sp.symbols("a e x", positive=True)
poly = sp.expand((x - a / 2) * (x + a / 2) + a**2 / 4 + e)
checks.check(
    "Root locus at coalescing branches",
    poly == x**2 + e and poly.subs(x, sp.I * sp.sqrt(e)) == poly.subs(x, -sp.I * sp.sqrt(e)) == 0,
)
checks.finish()
