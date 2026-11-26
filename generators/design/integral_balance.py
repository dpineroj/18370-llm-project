"""Design of a PI integral corner. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Design of a PI integral corner",
    "family": "integral-balance",
    "axis_a": "A8",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "equal magnitudes": "The proportional and integral contributions must match in amplitude."
}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A speed servo uses a parallel PI controller. Its proportional gain is "
        "two in normalized units. Choose the positive integral gain so the "
        "proportional and integral contributions have equal magnitudes for "
        f"sinusoidal error at {n} rad/s. Give the integral gain as one integer "
        "in normalized units.",
        n,
    )


def solve_symbolic(n):
    return 2 * n


def solve_numeric(n):
    from functools import partial

    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    root = brentq(lambda k: abs(k / (1j * n)) - 2, 0, 4 * n)
    assert close(root, round(root))
    return round(root)
