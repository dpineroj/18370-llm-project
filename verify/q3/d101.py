"""Q3 d101: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q3.d101")
a, x, y = sp.symbols("a x y")
sol = sp.solve([x + a * y - 1, x + y], [x, y])
checks.check(
    "Parallel sensor bias rejection",
    sp.simplify(sol[x] - 1 / (1 - a)) == 0 and sp.simplify(sol[y] + 1 / (1 - a)) == 0,
)
checks.finish()
