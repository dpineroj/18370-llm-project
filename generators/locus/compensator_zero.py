"""Root-locus design of a finite zero. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus design of a finite zero",
    "family": "compensator-zero",
    "axis_a": "A5",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Closed-loop root satisfies the full characteristic equation.",
    "positive zero parameter": "The controller zero is at minus z.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"For normalized unity negative feedback, $L(s)={2 * n}(s+z)/[s(s+{2 * n})]$. "
        f"Select the positive zero parameter $z$ so that $s=-{n}$ is on the root "
        f"locus at the displayed gain. Give the exact value of $z$.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(3 * n, 2)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # With the target root fixed, the other root follows from the quadratic trace.
    other = -4 * n + n
    z = (-n) * other / (2 * n)
    assert numbers_match(np.polyval([1, 4 * n, 2 * n * z], -n), 0, rtol=0, atol=1e-10)
    return z
