"""Q2 d365: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d365")
f, g, h, u, v = sp.symbols("f g h u v")
target = h * (f + g * u) - v
checks.check(
    "Output linearization with actuator sign",
    sp.simplify(sp.solve(target, u)[0] - (v - h * f) / (h * g)) == 0,
)
checks.finish()
