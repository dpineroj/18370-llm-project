"""Parameter condition for an absent reference mode. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Parameter condition for an absent reference mode",
    "family": "parallel-cancellation",
    "axis_a": "A2",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"parallel": "Both commands add at the plant output."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "The normalized reference-to-output transfer of a servo with a parallel "
        f"reference path is $T(s)=1/(s+2)+k/(s+{n})$. For which integer $k$ "
        f"between $-2$ and $2$ inclusive is the mode $e^{{-{n}t}}$ absent from the "
        "zero-state unit-step output? Give the complete integer set.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.FiniteSet(0)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Separate modal amplitudes in the step derivative using two samples.
    t = np.array([0.0, 1 / n])
    modes = np.column_stack([np.exp(-2 * t), np.exp(-n * t)])
    allowed = []
    for k in range(-2, 3):
        ydot = np.exp(-2 * t) + k * np.exp(-n * t)
        if close(np.linalg.solve(modes, ydot)[1], 0):
            allowed.append(k)
    return sp.FiniteSet(*allowed)
