"""Modal amplitude after a regulator state reset. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Modal amplitude after a regulator state reset",
    "family": "modal-reset-weight",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {
    "modal coefficient": "Amplitude multiplies the right eigenvector exactly as written."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A closed-loop regulator in normalized state coordinates has a simple "
        "mode with right eigenvector $(2,0)^T$ and left eigenvector "
        f"$(3,-{6 * n})$; the other mode is distinct. A reset changes the state "
        "from $(1,2)^T$ to $(5,1)^T$. Give the signed change in the modal "
        "coefficient multiplying the displayed right eigenvector, after minus "
        "before, as one integer for this instance.",
        n,
    )


def solve_symbolic(n):
    return 2 + n


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    right = np.array([[2.0, 2 * n], [0, 1.0]])  # Other mode is in the left eigenvector's nullspace.
    old = np.linalg.solve(right, [1, 2])
    new = np.linalg.solve(right, [5, 1])
    v = new[0] - old[0]
    assert close(v, round(v))
    return round(v)
