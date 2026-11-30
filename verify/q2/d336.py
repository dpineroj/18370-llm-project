"""Q2 d336: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d336")
a, r, k = sp.symbols("a r k", positive=True)
d = sp.factor((1 - k * a) ** 2 - (k * r) ** 2)
roots = sp.solve(d, k)
checks.check(
    "Positive gain sector for a shifted disk",
    set(roots) == {1 / (a - r), 1 / (a + r)} and d.subs(k, 0) > 0,
)
checks.finish()
