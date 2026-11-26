"""Forced observer error under command feedthrough. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Forced observer error under command feedthrough",
    "family": "innovation-feedthrough",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"known command": "Use the actual constant command in both state predictors."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized plant follows $\\dot x=-x+u$, $y=x+{n}u$, with known "
        "command $u=1$. Its observer obeys $\\dot h=-h+u+2(y-h)$ and starts with "
        "$h(0)=x(0)$. True or false: because the autonomous error pole is minus "
        "three and the command is known, $h(t)-x(t)$ tends to zero. Answer true "
        "or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.Rational(2 * n, 3) == 0


def solve_numeric(n):
    from functools import partial

    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    A = np.array([[-1.0, 0, 1], [2, -3, 1 + 2 * n], [0, 0, 0]])
    state = expm(A * 30)[:, 2]
    return close(state[1], state[0])
