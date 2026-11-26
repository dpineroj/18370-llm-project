"""Normalized-time viscous dynamics. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Normalized-time viscous dynamics",
    "family": "time-rescaling",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "normalized time": "Differentiate with respect to tau.",
    "input force": "Physical force is not rescaled.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A moving mass obeys ${n}\\dot v+{2 * n}v=u$ in SI units, where $v$ is "
        f"velocity and $u$ is input force. Define normalized time $\\tau=t/{n}$ and "
        f"retain the same velocity and force units. Give $dv/d\\tau$ as an exact "
        f"expression in $u$ and $v$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    u, v = sp.symbols("u v")
    return u - 2 * n * v


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # Infer the affine vector field from physical-time flows at two basis points.
    coeff = []
    for v0, u0 in [(0, 1), (1, 0)]:
        m = np.array([[-2, u0 / n], [0, 0]])
        slope = (expm(1e-16j * n * m) @ np.array([v0, 1]))[0].imag / 1e-16
        assert numbers_match(slope, round(slope), atol=1e-10, rtol=0)
        coeff.append(round(slope))
    u, v = sp.symbols("u v")
    return coeff[0] * u + coeff[1] * v
