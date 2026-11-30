"""Q2 d320: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d320")
A, c, u, h = sp.symbols("A c u h", positive=True)
rate = sp.diff(c * sp.sqrt(h) / A, h).subs(h, (u / c) ** 2)
checks.check("Draining tank operating-point family", sp.simplify(1 / rate - 2 * A * u / c**2) == 0)
checks.finish()
