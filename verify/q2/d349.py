"""Q2 d349: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d349")
t, w = sp.symbols("t w", positive=True)
T = 2 * sp.pi / w
checks.check(
    "Controllability after full-period sampling",
    all(sp.integrate(f, (t, 0, T)) == 0 for f in [sp.sin(w * t), sp.cos(w * t)]),
)
checks.finish()
