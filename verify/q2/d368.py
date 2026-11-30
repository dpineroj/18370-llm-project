"""Q2 d368: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

from scipy.linalg import solve_continuous_lyapunov, expm
from scipy.integrate import quad
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d368")
A = np.array([[-1.0, 2.0], [0.0, -3.0]])
C = np.array([[1.0, 1.0]])
x = np.array([1.0, 2.0])
W = solve_continuous_lyapunov(A.T, -C.T @ C)
E = quad(lambda t: (C @ expm(t * A) @ x).item() ** 2, 0, 30)[0]
checks.check("Output energy identity", np.isclose(E, x @ W @ x))
checks.finish()
