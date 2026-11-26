"""Phase ambiguity in magnitude-only identification. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase ambiguity in magnitude-only identification",
    "family": "magnitude-ambiguity",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {
    "magnitude": "Only amplitude data are available.",
    "positive DC gain": "Fixes the sign at zero frequency.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A real stable causal device has positive DC gain, one pole at $-{n + 2}$ and "
        f"one real zero of unknown sign with absolute value {n} in inverse seconds. "
        f"Only its magnitude at every angular frequency and its positive DC gain are "
        f"measured. Can those data determine the sign of the zero? Justify by "
        f"comparing the two candidate numerator magnitudes and end with true or "
        f"false.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    # Normalize both DC gains to unity. The mirrored numerators have identical conjugate products.
    w = sp.Symbol("w", real=True)
    plus = n + sp.I * w
    minus = n - sp.I * w
    return sp.simplify(plus * sp.conjugate(plus) - minus * sp.conjugate(minus)) != 0


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    omega = np.geomspace(0.01, 100, 25)
    p = n + 2
    left = (1 + 1j * omega / n) / (1 + 1j * omega / p)
    right = (1 - 1j * omega / n) / (1 + 1j * omega / p)
    assert not np.allclose(left, right)
    return not all(
        numbers_match(abs(a), abs(b), rtol=1e-12, atol=1e-12)
        for a, b in zip(left, right, strict=True)
    )
