"""Proportional stiffness against a constant load. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Proportional stiffness against a constant load",
    "family": "load-droop",
    "axis_a": "A8",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "constant load": "Applied load persists to equilibrium.",
    "inclusive": "Displacement limit allows equality.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A damped stage in SI units obeys $2\\ddot x+3\\dot x+{n}x=F+u$. A constant "
        f"load $F={3 * n}$ N is applied from rest, and position feedback gives $u=-kx$ "
        f"with $k\\geq0$. Require final displacement at most 1 m, inclusive. Give the "
        f"exact smallest admissible $k$ in N/m.",
        n,
    )


def solve_symbolic(n):
    return 3 * n - n


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def equilibrium(k):
        return np.linalg.solve([[0, 1], [-(n + k) / 2, -1.5]], [0, -1.5 * n])[0]

    k = brentq(lambda k: equilibrium(k) - 1, 0, 5 * n)
    assert numbers_match(equilibrium(k), 1, rtol=0, atol=1e-12)
    return k
