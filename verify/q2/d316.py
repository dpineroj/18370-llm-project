"""Q2 d316: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d316")
s, h = sp.symbols("s h")
t = sp.Symbol("t", real=True)
L = 2 * (s + 3) / (s * (s - 1))
g = sp.limit(h * L.subs(s, h * sp.exp(sp.I * t)), h, 0)
slope = sp.simplify(sp.im(g.diff(t) / g))
checks.check(
    "Nyquist image of an origin indentation",
    sp.simplify(g + 6 * sp.exp(-sp.I * t)) == 0 and slope == -1,
)
checks.finish()
