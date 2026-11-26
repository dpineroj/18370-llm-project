"""Bode sensitivity integral constraint. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Bode sensitivity integral constraint",
    "family": "waterbed-claim",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"natural logarithm": "Use the unweighted integral over positive angular frequency."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A stable continuous-time feedback design satisfies the Bode sensitivity "
        "integral: the integral of the natural logarithm of sensitivity "
        f"magnitude over all positive angular frequencies is zero. Below {n} "
        "rad/s this logarithm has strictly negative integrated area. True or "
        f"false: sensitivity magnitude must exceed one somewhere above {n} rad/s "
        "to satisfy the stated integral. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # The remaining integral must be positive, impossible with nonpositive log everywhere.
    low_area = -n  # Normalize its magnitude; only its sign enters the conclusion.
    return 0 - low_area > 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Check feasibility of nonpositive log values producing the required positive area.
    from scipy.optimize import linprog

    sol = linprog([0.0] * n, A_eq=[np.ones(n)], b_eq=[n], bounds=[(None, 0)] * n)
    assert close(sum(np.ones(n)), n)
    return bool(sol.status == 2)
