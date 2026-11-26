"""Transmission zero from a zero-output trajectory. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transmission zero from a zero-output trajectory",
    "family": "zero-from-null",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {
    "nonzero": "Exclude the trivial state-input trajectory.",
    "identically zero": "Output vanishes throughout the exponential motion.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"In normalized time $\\dot x_1=x_2$, $\\dot x_2=-{2 * n}x_1-{n + 2}x_2+u$, and "
        f"$y={n + 1}x_1+x_2$. Seek a nonzero exponential motion "
        f"$(x_1,x_2,u)=(1,b,c)e^{{zt}}$ with identically zero output. Give the exact "
        f"input waveform $u(t)$, allowing exponentials.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    z = -n - 1
    return (z * z + (n + 2) * z + 2 * n) * sp.exp(z * t)


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Solve the output constraint and compare the input inferred from inverse dynamics.
    a = np.array([[0, 1], [-2 * n, -n - 2]])
    c = np.array([n + 1, 1])
    x = np.array([1.0, -c[0] / c[1]])
    z = (a @ x)[0]
    force = (z * x - a @ x)[1]
    assert numbers_match(c @ x, 0, rtol=0, atol=1e-12)
    return round(force) * sp.exp(round(z) * sp.Symbol("t"))
