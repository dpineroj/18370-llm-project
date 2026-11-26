"""Zero placement at fixed loop gain. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Zero placement at fixed loop gain",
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
        f"In normalized units a unity negative feedback system has open-loop transfer "
        f"$L(s)={2 * n}(s+z)/[s(s+{2 * n})]$. The loop gain is fixed at exactly {2 * n}. "
        f"Choose the positive zero parameter $z$ so that $s=-{n}$ is a pole of the "
        "closed-loop reference-to-output transfer $L(s)/(1+L(s))$. "
        "Give the exact value of $z$.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(3 * n, 2)


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # The real pole nearest the origin moves through the target within this bracket.
    def pole_error(z):
        poles = np.roots([1, 4 * n, 2 * n * z])
        assert np.all(np.isreal(poles))
        return max(poles.real) + n

    z = brentq(pole_error, n, 1.75 * n)
    assert not numbers_match(z, n, rtol=0, atol=1e-10)  # No cancellation at target.
    return z
