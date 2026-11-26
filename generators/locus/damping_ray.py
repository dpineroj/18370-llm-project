"""Gain at a damping-ratio ray. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Gain at a damping-ratio ray",
    "family": "damping-ray",
    "axis_a": "A5",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Characteristic polynomial 1+L=0.",
    "damping ratio": "Minus the real part divided by the pole magnitude.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"A continuous-time unity negative feedback system has $L(s)=K/[s(s+{2 * n})]$, "
        "in normalized units. Choose the positive gain at which both root-locus poles "
        "are complex with damping ratio $1/2$, defined as minus the real part divided by "
        "the pole magnitude. Give the exact gain $K$.",
        n,
    )


def solve_symbolic(n):
    # The conjugate poles have real part -n and squared magnitude K.
    return 4 * n * n


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def damping(k):
        p = np.roots([1, 2 * n, k])[0]
        return -p.real / abs(p)

    k = brentq(lambda k: damping(k) - 0.5, n * n + 0.1, 10 * n * n)
    assert numbers_match(damping(k), 0.5, atol=1e-11, rtol=0)
    return k
