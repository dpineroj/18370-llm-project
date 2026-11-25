"""Partial-state reconstruction. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q3",
    topic="Partial-state reconstruction",
    family="minimum-derivative-functional-recovery",
    axis_a="A7",
    axis_b="B1",
    axis_c="C3",
    axis_d="D2",
)
CONVENTIONS = {
    "zero input": "autonomous integrator chain",
    "arbitrary real initial state": "uniqueness for every state",
    "exact right derivatives": "no measurement noise or finite differencing",
    "$\\dot x_4=0$": "The four given equations form an autonomous chain.",
    "only measurement": "The sensor mixes states two and three with the displayed coefficient.",
    "$x_2(0)$": "Only the initial second coordinate must be reconstructed.",
}


def render(seed):
    # Use a mixed sensor with a nonzero coefficient; the whole state is unobservable.
    h = 2 if seed == 0 else Random(seed).randint(1, 6)
    assert h != 0
    return (
        "A continuous-time system with zero input and arbitrary real initial state "
        "satisfies $\\dot x_1=x_2$, $\\dot x_2=x_3$, $\\dot x_3=x_4$, "
        f"$\\dot x_4=0$. Its only measurement is $y=x_2+{h}x_3$. At time zero "
        "you know $y(0)$ and its exact right derivatives through order $m$. "
        "What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ "
        "for every initial state? Give the integer, or give $-1$ if impossible.",
        h,
    )


def solve_symbolic(params):
    import sympy as sp

    h = params
    # Rows restricted to x2,x3,x4; x1 is arbitrary and absent.
    rows = sp.Matrix([[1, h, 0], [0, 1, h], [0, 0, 1]])
    coeff = rows.T.inv() * sp.Matrix([1, 0, 0])
    return max(i for i, c in enumerate(coeff) if c != 0)


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import null_space

    from verify._lib.answer import numbers_match

    matrix = np.diag(np.ones(3), 1)
    sensor = np.array([0, 1, params, 0])
    rows = []
    for m in range(4):
        rows.append(sensor @ np.linalg.matrix_power(matrix, m))
        # All indistinguishable initial states must agree on coordinate 2.
        ambiguity = np.linalg.norm(null_space(np.array(rows))[1, :])
        if numbers_match(ambiguity, 0, rtol=0, atol=1e-11):
            return m
    return -1
