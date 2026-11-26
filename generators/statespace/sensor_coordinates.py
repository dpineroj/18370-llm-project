"""Output map in transformed coordinates. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Output map in transformed coordinates",
    "family": "sensor-coordinates",
    "axis_a": "A7",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {
    "new coordinates": "The transformation maps old states to new states.",
    "no feedthrough": "The output depends only on state.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A dimensionless state-space sensor has no feedthrough and reads "
        f"$y=x_1+{n}x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. "
        f"Give the exact expression for $y$ in terms of $z_1,z_2$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    z1, z2 = sp.symbols("z_1 z_2")
    return ((1 + n) * z1 + (1 - n) * z2) / 2


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Excite each new coordinate separately and calibrate the resulting sensor row.
    t = np.array([[1, 1], [1, -1]])
    coeff = np.array([1, n]) @ np.linalg.solve(t, np.eye(2))
    assert numbers_match(np.linalg.det(t), -2, rtol=0, atol=1e-10)
    z1, z2 = sp.symbols("z_1 z_2")
    return sp.Rational(coeff[0]) * z1 + sp.Rational(coeff[1]) * z2
