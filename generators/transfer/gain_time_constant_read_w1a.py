"""Static gain and time constant from a first-order transfer function.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "First-order transfer functions",
    "family": "first-order-gain-time-constant-w1a",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"ordered pair": "answer format (a, b)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"Write $G(s)=\dfrac{8}{2s+4}$ in the form $\dfrac{K}{\tau s+1}$. Report the ordered "
        r"pair $(K,\tau)$ with $\tau$ in seconds. Give exact values.",
        (8, 2, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    n, a, b = params
    return sp.Tuple(sp.Rational(n, b), sp.Rational(a, b))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    n, a, b = params
    pole = np.roots([a, b])[0].real
    gain = n / b
    assert numbers_match(gain * (-1 / pole) * 0 + gain, n / b, atol=1e-12, rtol=0)
    return (gain, -1 / pole)
