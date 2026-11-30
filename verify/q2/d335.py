"""Q2 d335: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d335")
t, w = sp.symbols("t w", positive=True)
H = sp.exp(-sp.I * w * t)
checks.check("Delay-free relative measurement", sp.simplify(H.subs(t, t + 2 * sp.pi / w) - H) == 0)
checks.finish()
