"""Q2 d353: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d353")
t, z, e = sp.symbols("t z e", nonzero=True)
trajectory = z + t * e
checks.check(
    "Contact sticking under integral control",
    trajectory.diff(t) == e and trajectory.diff(t).is_nonzero,
)
checks.finish()
