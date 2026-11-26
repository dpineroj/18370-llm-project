"""Real-axis root-locus membership. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Real-axis root-locus membership",
    "family": "real-axis-membership",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Characteristic equation 1+L=0.",
    "strictly positive": "Only the positive-gain locus.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n < n + 1 < n + 2 < n + 4
    return (
        "A continuous-time unity negative feedback loop has "
        f"$L(s)=K/[(s+{n})(s+{n + 2})(s+{n + 4})]$, "
        f"with $s$ in inverse seconds. Does the real point $s=-{n + 1}$ belong to the root locus "
        "for a strictly positive real gain $K$? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # Only the rightmost real pole lies to the right of the test point.
    return sum(p > -(n + 1) for p in (-n, -n - 2, -n - 4)) % 2 == 1


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    point = -n - 1
    poly = np.poly([-n, -n - 2, -n - 4])
    gain = -np.polyval(poly, point)
    poly[-1] += gain
    assert numbers_match(min(abs(np.roots(poly) - point)), 0, rtol=0, atol=1e-9)
    return bool(gain > 0)
