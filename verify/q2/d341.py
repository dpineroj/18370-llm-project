"""Q2 d341: independent check of the reference answer.

Must contain checks that could fail.
"""

import pathlib
import sys

import numpy as np
from scipy.linalg import eigh


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

checks = Checks("q2.d341")

P = np.array([[3.0, 1.0], [1.0, 2.0]])
Q = np.array([[4.0, -1.0], [-1.0, 1.0]])
vals, U = np.linalg.eigh(P)
W = (U / np.sqrt(vals)) @ U.T
g = np.linalg.eigvalsh(W @ Q @ W)[0]
residual = np.linalg.eigvalsh(Q - g * P)
checks.check(
    "Lyapunov decay certification",
    np.isclose(g, eigh(Q, P)[0][0]) and np.isclose(residual[0], 0) and residual[1] > 0,
)
checks.finish()
