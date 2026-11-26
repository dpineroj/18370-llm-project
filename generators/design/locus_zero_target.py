"""Finite gain for a pole target at a plant zero. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Finite gain for a pole target at a plant zero",
    "family": "locus-zero-target",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D1",
    "choices": ["ALL", "NONE"],
}
CONVENTIONS = {
    "unity negative feedback": "Closed-loop characteristic equation is 1+KP=0.",
    "finite real": "Infinite gain is outside the design domain.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0 and (2 * n - n) * (3 * n - n) != 0
    return (
        f"In a normalized continuous-time unity negative feedback loop the plant is "
        f"$P(s)=(s+{n})/[(s+{2 * n})(s+{3 * n})]$. The only controller is a finite real "
        f"constant $K$. Design $K$ to place a closed-loop characteristic root exactly "
        f"at $s=-{n}$. If every finite gain works, answer ALL; if no finite gain works, "
        "answer NONE; otherwise give the exact gain.",
        n,
    )


def solve_symbolic(n):
    # At a numerator zero, the characteristic value is independent of K.
    base = (2 * n - n) * (3 * n - n)
    assert base != 0
    return "NONE" if base else "ALL"


def solve_numeric(n):
    import numpy as np

    # Recover the affine characteristic value at two feedback gains.
    from scipy.signal import tf2ss

    from verify._lib.answer import numbers_match

    a, b, c, _ = tf2ss([1, n], [1, 5 * n, 6 * n * n])
    target = -n * np.eye(2)
    vals = [np.linalg.det(target - (a - k * b @ c)) for k in (0, 1)]
    assert numbers_match(vals[1] - vals[0], 0, rtol=0, atol=1e-10)
    return "ALL" if numbers_match(vals[0], 0, atol=1e-10, rtol=0) else "NONE"
