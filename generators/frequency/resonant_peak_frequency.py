"""Resonant peak frequency of a lightly damped second-order system.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Resonant frequency",
    "family": "resonant-peak-frequency",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"largest": "the frequency maximizing |T(j omega)|"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A closed loop has $T(s)=\dfrac{1}{s^2+0.4s+1}$, time in seconds. Give the exact "
        r"frequency in rad/s at which $|T(j\omega)|$ is largest.",
        (0.4, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    b, c = (sp.nsimplify(x) for x in params)
    w = sp.Symbol("w", positive=True)
    den2 = (c - w**2) ** 2 + (b * w) ** 2
    return [r for r in sp.solve(sp.diff(den2, w), w) if r > 0][0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    b, c = params
    # d/dw of |den|^2 = (c - w^2)^2 + (b w)^2 is 4w^3 + (2b^2 - 4c) w.
    roots = np.roots([4, 0, 2 * b**2 - 4 * c, 0])
    w = max(r.real for r in roots if abs(r.imag) < 1e-12)
    assert numbers_match(4 * w**3 + (2 * b**2 - 4 * c) * w, 0.0, atol=1e-10, rtol=0)
    return w
