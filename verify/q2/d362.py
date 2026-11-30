"""Q2 d362: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import numpy as np
from scipy.linalg import expm


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d362")

A = np.array([[-1.0, 2.0], [0.0, -1.0]])
B = 3 * A + np.eye(2)
M = 0.5 * A + 0.75 * B
checks.check(
    "Switching two commuting modes",
    np.allclose(expm(0.75 * B) @ expm(0.5 * A), expm(M))
    and max(abs(np.linalg.eigvals(expm(M)))) < 1,
)
checks.finish()
