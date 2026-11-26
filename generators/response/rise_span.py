"""Rise interval of a closed-loop servo. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Rise interval of a closed-loop servo",
    "family": "rise-span",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"10 to 90 percent": "Fractions of the total step change."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A stable unity-gain first-order position servo starts at rest and has "
        f"closed-loop time constant {n} seconds. Its rise time for a positive "
        "reference step is measured from 10 to 90 percent of the final "
        "displacement. Give the exact rise time in seconds, allowing natural "
        "logarithms.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return n * sp.log(9)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    def crossing(level):
        return brentq(lambda t: 1 - np.exp(-t / n) - level, 0, 5 * n)

    span = crossing(0.9) - crossing(0.1)
    assert close(np.exp(span / n), 9)
    return n * sp.log(round(np.exp(span / n)))
