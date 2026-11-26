"""Motor-side equivalent inertia. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Motor-side equivalent inertia",
    "family": "reflected-inertia",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {
    "lossless": "Ideal rigid transmission.",
    "kinetic energy": "Equality at the same motor speed.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A lossless gear makes load speed equal motor speed divided by {n}. The "
        f"load inertia is {3 * n * n} kg m squared and motor inertia is 2 kg m squared. "
        f"Neglect other inertia. Using kinetic energy equivalence, give the exact "
        f"total inertia referred to the motor in kg m squared.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return 2 + Fraction(3 * n * n, n * n)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Apply motor torque one, with equal transmitted power and the gear acceleration ratio.
    # Unknowns are motor acceleration, load acceleration, load torque.
    a, b, tau = np.linalg.solve([[2, 0, 1 / n], [0, 3 * n * n, -1], [1, -n, 0]], [1, 0, 0])
    assert numbers_match(a, n * b, rtol=0, atol=1e-12)
    return 1 / a
