"""Percent change of the closed-loop DC gain when the plant DC gain drops: feedback desensitizes.

Conventions: config/conventions.md.

T = L/(1 + L) at DC. With L0 and L1 = (1 - p) L0, the change is 100 (T1/T0 - 1) percent,
far smaller than the plant's p percent because S(0) = 1/(1 + L) is small.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sensitivity to plant variation",
    "family": "feedback-gain-variation-dc",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"closed-loop DC gain": "closed-loop DC gain"}

CASES = [(99, 10), (99, 20), (19, 10), (49, 20)]


def render(seed):
    assert isinstance(seed, int)
    g0, p = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"A unity negative-feedback loop has a stable plant with DC gain {g0} and a controller "
        f"with constant gain 1. The plant's DC gain then drops by {p}%, and the loop remains "
        "stable. By what percentage does the closed-loop DC gain change? Give the exact value, "
        "negative for a decrease."
    )
    return prompt, (g0, p)


def solve_symbolic(params):
    import sympy as sp

    g0, p = params
    g = sp.Symbol("G", positive=True)
    t = g / (1 + g)
    g1 = g0 * (1 - sp.Rational(p, 100))
    return sp.nsimplify(100 * (t.subs(g, g1) / t.subs(g, g0) - 1))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    g0, p = params
    finals = []
    for gain in (g0, g0 * (1 - p / 100)):
        # Plant gain/(s + 1) in unity feedback; read the closed-loop DC gain off a step response.
        t = np.linspace(0, 5, 50001)
        _, y = step(([gain], [1.0, 1.0 + gain]), T=t)
        finals.append(y[-1])
    pct = 100 * (finals[1] / finals[0] - 1)
    g1 =sp.Rational(g0) * (1 - sp.Rational(p, 100))
    exact = 100 * ((g1 / (1 + g1)) / (sp.Rational(g0) / (1 + g0)) - 1)
    assert numbers_match(pct, float(exact), rtol=1e-6, atol=0)
    return sp.nsimplify(exact)
