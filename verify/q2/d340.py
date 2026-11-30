"""Q2 d340: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d340")
k = sp.symbols("k")
s = sp.Function("s")(k)
D, N = sp.Function("D"), sp.Function("N")
eq = sp.diff(D(s) + k * N(s), k)
v = sp.solve(eq, s.diff(k))[0]
checks.check(
    "Pole sensitivity under gain perturbation",
    sp.simplify(v + N(s) / (D(s).diff(s) + k * N(s).diff(s))) == 0,
)
checks.finish()
