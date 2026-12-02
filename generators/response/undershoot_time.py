"""Time of the bottom of the initial undershoot of (b - s)/(s + a)^2, exact.

Conventions: config/conventions.md.

dy/dt = g(t) = L^{-1}[(b - s)/(s + a)^2] = e^{-a t} ((a + b) t - 1), which vanishes at
t = 1/(a + b): the minimum of the step response.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nonminimum-phase undershoot timing",
    "family": "undershoot-minimum-time",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"undershoot": "undershoot"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, b = rng.choice([1, 2, 3]), rng.choice([1, 2, 4, 5])
    den = "(s+1)^{2}" if a == 1 else f"(s+{a})^{{2}}"
    prompt = (
        f"At what time $t>0$ does the unit step response of $G(s)=\\dfrac{{{b}-s}}{{{den}}}$ "
        "reach its minimum (the bottom of its initial undershoot)? Give the exact value."
    )
    return prompt, (a, b)


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    s, t = sp.symbols("s t", positive=True)
    g = sp.inverse_laplace_transform((b - s) / (s + a) ** 2, s, t).subs(sp.Heaviside(t), 1)
    roots = [r for r in sp.solve(sp.simplify(g), t) if r.is_positive]
    return sp.nsimplify(min(roots))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    a, b = params
    t = np.linspace(0, 3.0 / (a + b), 300001)
    _, y = step(([-1.0, float(b)], [1.0, 2.0 * a, float(a * a)]), T=t)
    tmin = t[np.argmin(y)]
    assert numbers_match(tmin, 1.0 / (a + b), rtol=1e-4, atol=0)
    return sp.Rational(1, a + b)
