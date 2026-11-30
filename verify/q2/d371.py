"""Q2 d371: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d371")
s, a, b = sp.symbols("s a b")
pairs = [(m, n) for m in range(1, 5) for n in range(1, 5)]
rel = lambda m, n: sp.degree((s + b) ** n, s) - sp.degree((s + a) ** m, s)
checks.check(
    "Relative degree and causal command inversion",
    all((rel(m, n) >= 0) == (n >= m) for m, n in pairs),
)
checks.finish()
