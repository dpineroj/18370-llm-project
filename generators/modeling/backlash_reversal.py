"""Mechanical backlash with memory. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Mechanical backlash with memory",
    "family": "backlash-reversal",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"backlash": "Frictionless play with the specified half-gap."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A displacement sensor with backlash has half-gap {n} mm. Its output stays "
        f"fixed while the input is within {n} mm of the current output, then follows "
        f"the moving input at exactly that separation. Input and output start at "
        f"zero. The input moves continuously and monotonically to {3 * n} mm, then "
        f"reverses and moves monotonically to {2 * n - 1} mm. Give the final sensor "
        f"output in mm as one integer.",
        n,
    )


def solve_symbolic(n):
    # The downward excursion is n+1, less than the full travel 2n needed to reengage.
    assert n + 1 < 2 * n
    return 3 * n - n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    out = 0.0
    for x in np.r_[np.linspace(0, 3 * n, 101), np.linspace(3 * n, 2 * n - 1, 101)]:
        out = np.clip(out, x - n, x + n)
    assert numbers_match(out, round(out), rtol=0, atol=1e-10)
    return round(out)
