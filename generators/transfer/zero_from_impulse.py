"""Transfer-function zero recovered from an impulse response.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Transfer function from impulse response",
    "family": "zero-from-impulse-response",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"impulse response": "output for a unit impulse from zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system with zero initial conditions has impulse response $h(t)=3e^{-2t}-e^{-5t}$ for "
        r"$t\geq 0$. Its transfer function has exactly one finite zero. Give that zero exactly.",
        (3, 2, 1, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    a, p, b, q = params
    s = sp.Symbol("s")
    g = sp.together(a / (s + p) - b / (s + q))
    return sp.solve(sp.numer(g), s)[0]


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, p, b, q = params

    def g(x):
        return a / (x + p) - b / (x + q)

    zero = brentq(g, -60, -q - 1e-6, xtol=1e-15)
    assert numbers_match(g(zero), 0.0, atol=1e-9, rtol=0)
    return zero
