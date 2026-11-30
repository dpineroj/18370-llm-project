"""Initial and final step-response values with direct feedthrough.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Initial and final value theorems",
    "family": "feedthrough-initial-final-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"unit step": "u(t)=1 for t>=0", "ordered pair": "answer format (a, b)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system $G(s)=\dfrac{s+3}{s+1}$ with zero initial state receives a unit step. "
        r"Report the ordered pair $(y(0^+),\,y(\infty))$. Give exact values.",
        (3, 1),
    )


def solve_symbolic(params):
    import sympy as sp

    z, p = params
    s = sp.Symbol("s")
    g = (s + z) / (s + p)
    return sp.Tuple(sp.limit(g, s, sp.oo), g.subs(s, 0))


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    z, p = params
    t = np.linspace(0, 40, 40001)
    _, y = signal.step(signal.lti([1, z], [1, p]), T=t)
    assert numbers_match(y[-1], y[-100], atol=1e-9, rtol=0)
    return (round(float(y[0]), 9), round(float(y[-1]), 9))
