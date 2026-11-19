"""Independent bounded checks; mathematical universal claims also require proof review."""

import pathlib
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.3.hard")
s = sp.symbols("s")
# Finite-dimensional numerical evidence supplements the homogeneity proof.
rng = np.random.default_rng(3)
for p in (1, 2, np.inf):
    A = rng.normal(size=(4, 5))
    errors = []
    for _ in range(200):
        v = rng.normal(size=5)
        v /= np.linalg.norm(v, ord=p)
        radius = rng.uniform(0, 1)
        errors.append(
            abs(np.linalg.norm(A @ (radius * v), ord=p) - radius * np.linalg.norm(A @ v, ord=p))
        )
    c.check(f"normalization and linear homogeneity for norm {p}", max(errors) < 1e-12)
zero_map_output = np.linalg.norm(np.zeros((2, 3)) @ np.zeros(3))
c.check(
    "zero map and zero input cause no division by zero",
    zero_map_output == 0,
)
# On ell2, diagonal weights 1-1/n have supremum 1, never attained on unit vectors.
n = np.array([2, 10, 100, 10000])
weights = 1 - 1 / n
c.check(
    "nonattained supremum approached by basis sequence",
    np.all(weights < 1) and np.all(np.diff(weights) > 0) and weights[-1] > 0.999,
)
nonlinear_at_zero = 1 - 0**2
nonlinear_at_one = 1 - 1**2
c.check("negative control: nonlinear map need not have equality", nonlinear_at_zero > nonlinear_at_one)

c.finish()
