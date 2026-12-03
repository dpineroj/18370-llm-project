"""Frequency-response gain from a given impulse response.

Conventions: config/conventions.md.

g = e^{-a t} - e^{-b t} gives G = (b - a)/((s + a)(s + b)); at w = sqrt(a b),
|G| = (b - a)/(sqrt(a b) (a + b)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Impulse response and frequency response",
    "family": "impulse-response-gain-at-frequency",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"impulse response": "impulse response"}

CASES = [(1, 3), (1, 4), (2, 8), (1, 9)]


def _exp(c):
    return "e^{-t}" if c == 1 else f"e^{{-{c}t}}"


def _w(a, b):
    import math

    r = math.isqrt(a * b)
    return str(r) if r * r == a * b else f"\\sqrt{{{a * b}}}"


def render(seed):
    assert isinstance(seed, int)
    a, b = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"A stable LTI system has impulse response $g(t)={_exp(a)}-{_exp(b)}$ for "
        "$t\\geq0$ (and zero for $t<0$). What is the gain $|G(i\\omega)|$ of its frequency "
        f"response at $\\omega={_w(a, b)}$ rad/s? Give the exact value."
    )
    return prompt, (a, b)


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    t, s = sp.symbols("t s", positive=True)
    g = sp.laplace_transform(sp.exp(-a * t) - sp.exp(-b * t), t, s, noconds=True)
    w = sp.sqrt(a * b)
    gj = sp.simplify(g.subs(s, sp.I * w))
    return sp.nsimplify(sp.simplify(sp.Abs(gj)))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.integrate import quad

    from verify._lib.answer import numbers_match

    a, b = params
    w = np.sqrt(a * b)

    def g(t):
        return np.exp(-a * t) - np.exp(-b * t)

    re = quad(lambda t: g(t) * np.cos(w * t), 0, np.inf, limit=500)[0]
    im = -quad(lambda t: g(t) * np.sin(w * t), 0, np.inf, limit=500)[0]
    mag = float(np.hypot(re, im))
    exact = sp.Rational(b - a, a + b) / sp.sqrt(a * b)
    assert numbers_match(mag, float(exact), rtol=1e-9, atol=0)
    return exact
