"""Q2 d378: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d378")
D, a, R = sp.symbols("D a R", positive=True)
upper = -a * R + D
lower = a * R - D
checks.check(
    "Error envelopes for a leaky integrator",
    upper == -lower and sp.solve(upper, R) == [D / a] and upper.diff(R).is_negative,
)
checks.finish()
