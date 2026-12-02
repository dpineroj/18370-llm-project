"""Settling-time estimate at the critically damped gain of K/(s(s+a)).

Conventions: config/conventions.md.

s^2 + a s + K has a double root at -a/2 when K = a^2/4, so sigma = a/2 and 4/sigma = 8/a.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Critical damping on the root locus",
    "family": "critical-gain-settling",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"4/\\sigma": "4/\\sigma"}


def render(seed):
    assert isinstance(seed, int)
    a = Random(seed).choice([2, 3, 4, 5, 6, 8, 10])
    prompt = (
        f"For $L(s)=\\dfrac{{K}}{{s(s+{a})}}$ in unity negative feedback, $K$ is set so that "
        "the two closed-loop poles are critically damped. Using the 2% settling-time estimate "
        "$4/\\sigma$, with $\\sigma$ the distance of the closed-loop poles from the imaginary "
        "axis, what settling time does this give, in seconds? Give the exact value."
    )
    return prompt, a


def solve_symbolic(a):
    import sympy as sp

    s, k = sp.symbols("s K", positive=True)
    kc = sp.solve(sp.Eq(sp.discriminant(s**2 + a * s + k, s), 0), k)[0]
    root = sp.roots(sp.Poly(s**2 + a * s + kc, s))
    sigma = -list(root)[0]
    return sp.Rational(4) / sigma


def solve_numeric(a):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    ks = np.linspace(0, a * a, 400001)
    disc = a * a - 4 * ks
    kc = ks[np.argmin(np.abs(disc))]
    roots = np.roots([1.0, a, kc])
    assert numbers_match(float(abs(roots[0] - roots[1])), 0.0, rtol=0, atol=1e-2)
    sigma = -float(np.mean(roots.real))
    return sp.nsimplify(round(4 / sigma, 9), rational=True, tolerance=1e-8)
