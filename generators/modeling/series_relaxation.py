"""Relaxation of a series spring and dashpot. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Relaxation of a series spring and dashpot",
    "family": "series-relaxation",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "massless": "The series elements carry the same force.",
    "initially unloaded": "Zero initial elongations.",
    "held fixed": "Prescribed total extension after switching.",
}


def render(seed):
    n = Random(seed).randint(2, 5)
    assert n > 0
    return (
        f"A massless spring of stiffness {2 * n} N/m is in series with an ideal viscous "
        f"dashpot of coefficient {n} N s/m. Both are initially unloaded with zero elongation. "
        "Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. "
        "For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    # The dashpot elongation is continuous. Constant total length gives F'=-kF/b.
    return 2 * n * sp.exp(-2 * t)


def solve_numeric(n):
    import numpy as np
    import sympy as sp

    from verify._lib.numerics import integrate_twice

    # Propagate dashpot extension, then recover amplitude and rate of the single mode.
    _, x = integrate_twice(lambda t, x: 2 * n * (1 - x) / n, (0, 1), [0.0], samples=3)
    f = 2 * n * (1 - x[0])
    rate = -np.log(f[-1] / f[0])
    assert abs(rate - round(rate)) < 1e-8
    return round(f[0]) * sp.exp(-round(rate) * sp.Symbol("t", positive=True))
