"""Strict integer gain window in discrete time. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Strict integer gain window in discrete time",
    "family": "integer-schur",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "integer": "The gain grid includes zero.",
    "strictly inside": "Unit-circle roots are excluded.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 0 < n - 1 < n
    return (
        f"A causal discrete-time closed loop in dimensionless units has transfer "
        f"$T(z)={n}/({n}z^2-Kz+{n - 1})$, where $K$ is a nonnegative integer. "
        "Find the integer gain range for both poles strictly inside the unit circle. "
        "Write it as $0\\leq K\\leq M$ with integer endpoints included. Give only $M$.",
        n,
    )


def solve_symbolic(n):
    # The positive crossing is z=1 at K=2n-1. The product of roots is (n-1)/n<1;
    # complex pairs stay inside, and z=-1 cannot cross for K>=0.
    return 2 * n - 2


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    valid = []
    for k in range(3 * n + 1):
        rho = max(abs(np.roots([n, -k, n - 1])))
        if rho < 1 and not numbers_match(rho, 1, atol=1e-10, rtol=0):
            valid.append(k)
    assert valid == list(range(max(valid) + 1))
    return max(valid)
