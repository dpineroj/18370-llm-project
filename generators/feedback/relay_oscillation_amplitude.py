"""Limit-cycle amplitude predicted by the relay describing function.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Describing function analysis",
    "family": "relay-limit-cycle-amplitude",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "describing function": "N(A) = 4/(pi A) for the ideal relay of output +-1",
    "negative feedback": "relay acts on minus the plant output",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and "
        r"the plant output is fed back through negative feedback to the relay input. Use the "
        r"describing function $N(A)=\dfrac{4}{\pi A}$ of the relay for a sinusoidal input of "
        r"amplitude $A$. Harmonic balance $1+N(A)G(j\omega)=0$ predicts a limit cycle. Give the "
        r"predicted amplitude $A$ exactly.",
        6,
    )


def solve_symbolic(k):
    import sympy as sp

    w = sp.Symbol("w", positive=True)
    g = k / (sp.I * w * (sp.I * w + 1) * (sp.I * w + 2))
    w180 = [r for r in sp.solve(sp.im(sp.expand_complex(1 / g)), w) if r > 0][0]
    return sp.nsimplify(4 / sp.pi * sp.Abs(g.subs(w, w180)), [sp.pi])


def solve_numeric(k):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def g(w):
        return k / (1j * w * (1j * w + 1) * (1j * w + 2))

    w180 = brentq(lambda w: g(w).imag, 0.5, 10, xtol=1e-15)
    amp = 4 * abs(g(w180)) / np.pi
    assert numbers_match(abs(1 + 4 / (np.pi * amp) * g(w180)), 0.0, atol=1e-9, rtol=0)
    return amp
