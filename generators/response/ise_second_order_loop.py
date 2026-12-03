"""Integral of squared error for a type-1 second-order loop under a unit step.

Conventions: config/conventions.md.

E(s) = (s + a)/(s^2 + a s + K); for (b1 s + b0)/(s^2 + a1 s + a0) the ISE is
(b1^2 a0 + b0^2)/(2 a0 a1), here (K + a^2)/(2 a K).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integral performance indices",
    "family": "ise-second-order-loop",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"squared error": "squared error"}

CASES = [(4, 2), (2, 3), (9, 1), (1, 2)]


def render(seed):
    assert isinstance(seed, int)
    K, a = CASES[Random(seed).randrange(len(CASES))]
    loop = f"\\dfrac{{{K}}}{{s(s+{a})}}" if K != 1 else f"\\dfrac{{1}}{{s(s+{a})}}"
    prompt = (
        f"For the unity negative-feedback loop with $L(s)={loop}$ and a unit step reference, "
        "give the integral of the squared error $\\int_{0}^{\\infty}e(t)^{2}\\,dt$, where "
        "$e=r-y$. Give the exact value."
    )
    return prompt, (K, a)


def solve_symbolic(params):
    import sympy as sp

    K, a = params
    t, s = sp.symbols("t s", positive=True)
    E = (s + a) / (s**2 + a * s + K)
    e = sp.inverse_laplace_transform(E, s, t)
    return sp.nsimplify(sp.simplify(sp.integrate(sp.expand(e**2), (t, 0, sp.oo))))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.integrate import trapezoid
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    K, a = params
    t = np.linspace(0, 80, 400001)
    _, e = impulse(([1.0, a], [1.0, a, K]), T=t)  # e(t) = L^{-1}{E(s)}
    ise = float(trapezoid(e**2, t))
    exact = sp.Rational(K + a * a, 2 * a * K)
    assert numbers_match(ise, float(exact), rtol=1e-6, atol=0)
    return exact
