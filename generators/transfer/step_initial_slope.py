"""Initial slope of a step response with a right-half-plane zero.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Initial value theorem",
    "family": "step-initial-slope-rhp-zero",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero initial conditions": "zero-state response", "unit step": "u(t)=1 for t>=0"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system with zero initial conditions has $G(s)=\dfrac{2-s}{(s+1)(s+3)}$. For a unit "
        r"step input, give the exact initial slope $\dot y(0^+)$ of the output.",
        (2, 1, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p1, p2 = params
    s = sp.Symbol("s")
    g = (z - s) / ((s + p1) * (s + p2))
    return sp.limit(s * g, s, sp.oo)


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    z, p1, p2 = params
    sys = signal.lti([-1, z], np.poly([-p1, -p2]))
    t = np.array([0.0, 1e-7])
    _, h = signal.impulse(sys, T=t)
    assert numbers_match(h[0], h[1], atol=1e-5, rtol=0)
    return round(float(h[0]), 9)
