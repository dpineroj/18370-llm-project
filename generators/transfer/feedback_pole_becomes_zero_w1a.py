"""Closed-loop zero contributed by a sensor pole.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Closed-loop zeros",
    "family": "sensor-pole-closed-loop-zero-w1a",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative feedback": "the sensor output is subtracted from the reference"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $G(s)=\dfrac{1}{s+1}$ is in the forward path and a sensor "
        r"$H(s)=\dfrac{s+5}{s+10}$ is in the negative feedback path. The closed-loop transfer "
        r"function $G/(1+GH)$ has one finite zero. Give it exactly.",
        (1, 5, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    p, z, q = params
    s = sp.Symbol("s")
    g, h = 1 / (s + p), (s + z) / (s + q)
    t = sp.cancel(g / (1 + g * h))
    return sp.solve(sp.numer(sp.together(t)), s)[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    p, z, q = params
    num = [1, q]
    den = np.polyadd(np.polymul([1, p], [1, q]), [0, 1, z])
    zero = np.roots(num)[0].real
    assert not any(numbers_match(abs(np.polyval(den, zero)), 0.0, atol=1e-9, rtol=0) for _ in [0])
    return float(zero)
