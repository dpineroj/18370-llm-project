"""Signed angle deficit on a negative-gain locus. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Signed angle deficit on a negative-gain locus",
    "family": "angle-deficit",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"clockwise": "Positive rotation is clockwise; use (-180, 180] degrees."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized servo has $1+K L(s)=0$ with strictly negative real $K$ and "
        f"$L(s)=(s+{n})/[s(s+{2 * n})]$. At the candidate pole $s=-{n}+{n}j$ an "
        "adjustable series network supplies phase. Its magnitude can be chosen "
        "freely. Give the required added phase in degrees, with clockwise "
        "rotation positive and the representative in $(-180,180]$. Give one "
        "signed integer.",
        n,
    )


def solve_symbolic(n):
    # Angles at the test point are +90, +135 and +45 degrees; L is at -90.
    return -90


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    s = -n + 1j * n
    L = (s + n) / (s * (s + 2 * n))
    correction = 1 / L
    clockwise = -np.angle(correction, deg=True)
    assert close(clockwise, round(clockwise))
    return round(clockwise)
