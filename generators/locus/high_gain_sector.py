"""High-gain stability from root-locus asymptotes. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "High-gain stability from root-locus asymptotes",
    "family": "high-gain-sector",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"positive gain": "Use the negative-feedback root locus."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A strictly proper rational unity negative feedback loop has three more "
        "poles than zeros and all its finite poles and zeros lie strictly to the "
        f"left of minus {n} in normalized units. Its leading numerator and "
        "denominator coefficients are positive. True or false: all sufficiently "
        "large positive gain settings must stabilize the loop because every "
        "finite branch endpoint is stable. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Two of the three angles (pi+2*pi*k)/3 point into the right half-plane.
    return all(bool(sp.cos((2 * k + 1) * sp.pi / 3) < 0) for k in range(3))


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # A member of the specified class supplies a counterexample.
    k = (10 * (n + 1)) ** 3
    roots = np.roots([1, 3 * (n + 1), 3 * (n + 1) ** 2, (n + 1) ** 3 + k])
    assert close(sum(roots.real), -3 * (n + 1))
    return bool(max(roots.real) < 0)
