"""Direction of an imaginary-axis root crossing. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Direction of an imaginary-axis root crossing",
    "family": "crossing-orientation",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive gain": "Gain grows through the given crossing.",
    "right half-plane": "Positive real part denotes instability.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"For normalized unity negative feedback let $L(s)=K/[s(s+{n})(s+{2 * n})]$. "
        f"At positive gain $K_0={6 * n**3}$ there is a simple conjugate pair on the "
        f"imaginary axis. Explain which way it crosses as gain increases: does the "
        f"pair enter the right half-plane just above $K_0$? Justify with a local "
        f"derivative or a stability test and end with true or false.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # Cubic Routh first column: 1,3n,2n?-K/(3n),K. Above the crossing there are two sign changes.
    third = 2 * n * n - Fraction(6 * n**3 + 1, 3 * n)
    return third < 0


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    k = 6 * n**3
    p = max(np.roots([1, 3 * n, 2 * n * n, k]), key=lambda z: z.imag)
    assert numbers_match(p.real, 0, rtol=0, atol=1e-10)
    slope = -1 / (3 * p * p + 6 * n * p + 2 * n * n)
    return bool(slope.real > 0)
