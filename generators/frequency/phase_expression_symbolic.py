"""Phase of a frequency response as an exact expression in omega.

Conventions: config/conventions.md.

L(s) = K(s + z)/(s (s + p)) with K > 0: arg L(jw) = arctan(w/z) - pi/2 - arctan(w/p) for w > 0
(continuous branch starting near -pi/2). Seeds change z and p.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Frequency response phase",
    "family": "phase-expression-symbolic",
    "axis_a": "A6",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"continuous": "continuous"}


def render(seed):
    assert isinstance(seed, int)
    z, p = Random(seed).sample([1, 2, 3, 5, 10, 20], 2)
    prompt = (
        f"For $L(s)=\\dfrac{{K(s+{z})}}{{s(s+{p})}}$ with $K>0$, write the phase "
        "$\\angle L(j\\omega)$ in radians for $\\omega>0$ as an exact expression in $\\omega$ "
        "using arctangents, choosing the continuous branch whose value tends to $-\\pi/2$ as "
        "$\\omega\\to 0^{+}$."
    )
    return prompt, (z, p)


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    w = sp.Symbol("omega", positive=True)
    return sp.atan(w / z) - sp.pi / 2 - sp.atan(w / p)


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    z, p = params
    w = sp.Symbol("omega", positive=True)
    expr = sp.atan(w / z) - sp.atan(w / p) - sp.pi / 2
    # Independent route: unwrapped numerical phase of L(jw) from w -> 0+ (K = 1).
    grid = np.geomspace(1e-6, 1e3, 200001)
    phase = np.unwrap(np.angle((1j * grid + z) / (1j * grid * (1j * grid + p))))
    for idx in (0, 100000, 200000):
        assert numbers_match(float(expr.subs(w, grid[idx])), float(phase[idx]), rtol=0,
                             atol=1e-9)
    return expr
