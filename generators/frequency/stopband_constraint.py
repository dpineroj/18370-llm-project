"""Admissible corner frequency from stopband attenuation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Admissible corner frequency from stopband attenuation",
    "family": "stopband-constraint",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "positive": "The corner parameter is strictly positive.",
    "inclusive": "Attenuation at equality is allowed.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A unity-DC low-pass filter has $G(s)=p/(s+p)$ with positive corner "
        f"frequency $p$ in rad/s. At angular frequency {3 * n} rad/s the squared "
        f"amplitude gain must be at most $1/10$, inclusive. Find the largest "
        f"admissible $p$. Give the exact value in rad/s.",
        n,
    )


def solve_symbolic(n):
    # p?/(p?+9n?)<=1/10 iff p<=n.
    return n


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    w = 3 * n

    def error(p):
        return abs(p / (p + 1j * w)) ** 2 - 0.1

    bound = brentq(error, 0, 5 * w)
    assert numbers_match(error(bound), 0, rtol=0, atol=1e-12)
    return bound
