"""Gain of a PD-type controller placing a closed-loop pole.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PD controller design",
    "family": "pd-gain-pole-target-w1c",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=K(s+3)$ in unity negative "
        r"feedback. Choose $K$ so that $s=-4$ is a closed-loop pole. Give $K$ exactly.",
        (2, 3, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    a, z, target = params
    s, k = sp.symbols("s k")
    return sp.solve((s * (s + a) + k * (s + z)).subs(s, -target), k)[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, z, target = params
    k = abs(-target * (-target + a)) / abs(-target + z)  # magnitude condition
    roots = np.roots([1, a + k, k * z])
    assert numbers_match(min(abs(roots + target)), 0.0, atol=1e-9, rtol=0)
    return k
