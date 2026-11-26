"""Physical order under acceleration feedback. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Physical order under acceleration feedback",
    "family": "derivative-mass",
    "axis_a": "A1",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"ideal": "The measured acceleration is instantaneous."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized cart obeys ${n}\\ddot x=u+d$, where $d$ is an arbitrary "
        "smooth disturbance. An ideal acceleration feedback path sets "
        f"$u=({n}-2)\\ddot x-x$. True or false: with this path connected, "
        "arbitrary initial position and velocity still define a unique "
        "second-order trajectory for every such disturbance. Answer true or "
        "false.",
        n,
    )


def solve_symbolic(n):
    return n - (n - 2) != 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    M = np.array([[n, -1.0], [-(n - 2), 1]])
    assert close(np.linalg.det(M), 2)
    return bool(np.linalg.matrix_rank(M) == 2)
