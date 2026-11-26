"""Output after a finite rectangular pulse. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Output after a finite rectangular pulse",
    "family": "pulse-tail",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "initial rest": "Zero state before the pulse.",
    "pulse ends": "Input returns permanently to zero.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A continuous-time filter at initial rest has $G(s)={n}/(s+{n})$, with "
        f"time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ "
        f"s, and zero thereafter. Give the exact output as a function of elapsed time "
        f"$h=t-2>0$, allowing exponentials.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    h = sp.Symbol("h")
    return (1 - sp.exp(-2 * n)) * sp.exp(-n * h)


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    # Recover the rate and DC gain from a state realization, then propagate the hold.
    from scipy.signal import tf2ss

    from verify._lib.answer import numbers_match

    a, b, c, d = tf2ss([n], [1, n])
    rate = round(a.item())
    steady = (-c @ np.linalg.solve(a, b) + d).item()
    assert numbers_match(steady, 1, rtol=0, atol=1e-12)
    h = sp.Symbol("h")
    return round(steady) * (1 - sp.exp(2 * rate)) * sp.exp(rate * h)
