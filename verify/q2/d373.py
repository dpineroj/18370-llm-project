"""Q2 d373: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d373")
A = sp.Matrix([[1, 2], [0, 3]])
B = sp.Matrix([3, 1])
x = sp.Matrix(sp.symbols("x:2"))
u, v = sp.symbols("u v")
F = A.row_join(B).col_join(sp.Matrix([[0, 0, 1]]))
G = B.col_join(sp.ones(1))
got = F * x.col_join(sp.Matrix([u])) + G * v
checks.check(
    "Incremental input regulator",
    sp.simplify(got - (A * x + B * (u + v)).col_join(sp.Matrix([u + v]))) == sp.zeros(3, 1),
)
checks.finish()
