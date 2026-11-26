"""Lyapunov stability of a simple oscillatory pair. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lyapunov stability of a simple oscillatory pair",
    "family": "neutral-simple-modes",
    "axis_a": "A4",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "simple": "No repeated eigenvalues.",
    "Lyapunov stable": "Small initial states remain uniformly small.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A real two-state unforced continuous-time linear system has simple "
        f"eigenvalues plus and minus {n} times the imaginary unit, in inverse "
        f"seconds. Is the origin Lyapunov stable, meaning sufficiently small initial "
        f"states remain uniformly small for all future time? Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # Simple imaginary eigenvalues generate a bounded diagonalizable flow.
    return n != 0


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # Any real realization is similar to this rotation. Similarity preserves boundedness.
    a = np.array([[0, -n], [n, 0]])
    flow = expm(a * 0.37)
    return numbers_match(np.linalg.norm(flow, 2), 1, rtol=0, atol=1e-12)
