"""Step-like response sample from a repeated-pole and complex-pole transform, 4 sig figs.

Conventions: config/conventions.md. Pilot style L (long exact computation).
"""

META = {
    "target_section": "q3",
    "topic": "Inverse Laplace transform by partial fractions",
    "family": "repeated-complex-residue-sample",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "zero initial conditions": "the transform is of the zero-state output",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "With zero initial conditions, the output of a feedback system has Laplace "
        "transform $Y(s)=\\dfrac{s+3}{(s+1)^2(s^2+2s+5)}$, with time in seconds. "
        "Find $y(2)$, the output at $t=2$ s. Give it to 4 significant figures.",
        (3, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    zero, when = params
    s = sp.Symbol("s")
    t = sp.Symbol("t", positive=True)
    y = sp.inverse_laplace_transform((s + zero) / ((s + 1) ** 2 * (s**2 + 2 * s + 5)), s, t)
    return sp.N(y.subs(t, when), 30)


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    zero, when = params
    system = signal.lti([1, zero], np.polymul([1, 2, 1], [1, 2, 5]))
    t = np.linspace(0, when, 200001)
    _, y = signal.impulse(system, T=t)
    assert numbers_match(y[0], 0.0, atol=1e-12, rtol=0)
    return float(y[-1])
