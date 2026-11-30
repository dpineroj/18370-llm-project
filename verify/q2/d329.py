"""Q2 d329: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d329")
s, a, k = sp.symbols("s a k", positive=True)
U = sp.cancel(k * s / (1 + k * s / (s + a)) / s)
checks.check("Control effort derivative kick area", sp.limit(U, s, sp.oo) == k / (1 + k))
checks.finish()
