"""Existence of an ordinary final value. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Existence of an ordinary final value",
    "family": "spurious-final-value",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"ordinary limit": "Pointwise large-time limit."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"The causal zero-state output has Laplace transform "
        f"$Y(s)=1/s+{n}/(s^2+{n * n})$. A prediction gives 1 for the ordinary limit "
        f"of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true "
        f"or false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # The nonzero residues at both imaginary-axis poles give a persistent sinusoid.
    s = sp.Symbol("s")
    Y = 1 / s + n / (s * s + n * n)
    return sp.residue(Y, s, sp.I * n) == 0


def solve_numeric(n):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    A = np.array([[0.0, n], [-n, 0.0]])
    peaks = [1 + expm(A * t)[0, 1] for t in (np.pi / (2 * n), 3 * np.pi / (2 * n))]
    return numbers_match(*peaks, atol=1e-9, rtol=0)
