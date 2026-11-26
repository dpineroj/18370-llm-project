"""Reduced-order observer dimension. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Reduced-order observer dimension",
    "family": "reduced-order",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "one observer state per unmeasured coordinate": "Use the specified reduced-order architecture."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A fully observable plant has {n + 2} independent state coordinates. Two "
        "independent coordinates are measured directly with no noise. A "
        "reduced-order observer uses one observer state per unmeasured "
        "coordinate and copies the two measurements directly. Give the order of "
        "this observer as one integer.",
        n,
    )


def solve_symbolic(n):
    return n + 2 - 2


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    C = np.eye(n + 2)[:2]
    _, s, v = np.linalg.svd(C, full_matrices=True)
    basis = v[len(s) :]
    assert close(np.linalg.norm(C @ basis.T), 0)
    return len(basis)
