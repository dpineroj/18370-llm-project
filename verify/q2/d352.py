"""Q2 d352: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d352")
g = sp.symbols("g", real=True)
region = sp.reduce_inequalities([1 - g >= 0, 1 - g < 1], g)
checks.check("Monotone sampled tracking", region.as_set() == sp.Interval.Lopen(0, 1))
checks.finish()
