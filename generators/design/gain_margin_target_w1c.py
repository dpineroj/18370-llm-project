"""Gain giving a gain margin of exactly 2 for a triple lag.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Gain margin design",
    "family": "gain-margin-target-w1c",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "gain margin": "1/|L| at the phase crossover",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A loop $L(s)=\dfrac{K}{(s+1)^3}$ with $K>0$ is closed in unity negative feedback. "
        r"Define the gain margin as $1/|L(j\omega_{180})|$ at the frequency where the phase "
        r"is $-180^\circ$. Choose $K$ so the gain margin is exactly $2$. Give $K$ exactly.",
        2,
    )


def solve_symbolic(gm):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    w180 = sp.solve(sp.Eq(3 * sp.atan(w), sp.pi), w)[0]
    return sp.simplify((1 + w180**2) ** sp.Rational(3, 2) / gm)


def solve_numeric(gm):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    w180 = brentq(lambda w: (1 / (1j * w + 1) ** 3).imag, 0.5, 5, xtol=1e-15)
    ku = 1 / abs(1 / (1j * w180 + 1) ** 3)
    assert numbers_match(np.roots([1, 3, 3, 1 + ku]).real.max(), 0.0, atol=1e-6, rtol=0)
    return ku / gm
