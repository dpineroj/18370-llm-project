"""Exact sample image of a closed-loop pole. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Exact sample image of a closed-loop pole",
    "family": "pole-image",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"exact sampling": "Observe the same unforced continuous trajectory at each tick."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A continuous-time servo has an unforced closed-loop mode at minus {n} "
        "per second. With exact sampling at intervals of one second, give the "
        "corresponding discrete pole as an exact real number, allowing "
        "exponentials.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return sp.exp(-n)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.integrate import solve_ivp

    end = solve_ivp(lambda t, x: -n * x, (0, 1), [1.0], rtol=1e-10, atol=1e-13).y[0, -1]
    logp = np.log(end)
    assert close(logp, round(logp))
    return sp.exp(round(logp))
