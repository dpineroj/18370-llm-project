"""Separation principle with coincident poles. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Separation principle with coincident poles",
    "family": "separation-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"estimate error": "Plant state minus its model-based estimate."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "An exact-model observer-based continuous-time regulator has a single "
        "plant state. Both state feedback and observer error feedback place "
        f"their individual poles at minus {n} per second. In plant-state and "
        "estimate error coordinates the joint system is triangular. True or "
        "false: the repeated joint pole guarantees two independent eigenvectors "
        "for every such regulator. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # A nonzero coupling creates a Jordan chain at the repeated eigenvalue.
    return len(sp.Matrix([[0, 1], [0, 0]]).nullspace()) == 2


def solve_numeric(n):
    from functools import partial

    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    # Integrator plant with unit measurement and K=L=n realizes this coupling.
    A = np.array([[-n, n], [0.0, -n]])
    flow = expm(A / n)
    return close(flow[0, 1], 0)
