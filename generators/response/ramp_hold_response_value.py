"""Output value of a first-order lag after a ramp-then-hold input, exact.

Conventions: config/conventions.md.

G = a/(s + a); u = t on [0, 1), then 1. y(1) = 1 - 1/a + e^{-a}/a; afterwards
y(t) = 1 + (y(1) - 1) e^{-a (t - 1)}, so y(2) = 1 - e^{-a}/a + e^{-2a}/a.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Piecewise inputs and superposition",
    "family": "ramp-hold-response-value",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"initially at rest": "initially at rest"}


def render(seed):
    assert isinstance(seed, int)
    a = Random(seed).choice([1, 2, 3])
    g = "\\dfrac{1}{s+1}" if a == 1 else f"\\dfrac{{{a}}}{{s+{a}}}"
    prompt = (
        f"The system $G(s)={g}$, initially at rest, is driven by $u(t)=t$ for $0\\leq t<1$ and "
        "$u(t)=1$ for $t\\geq1$ (time in seconds). Give the exact value of the output $y(2)$."
    )
    return prompt, a


def solve_symbolic(a):
    import sympy as sp

    s, t = sp.symbols("s t", positive=True)
    # u = t - (t - 1) H(t - 1): Laplace 1/s^2 - e^{-s}/s^2.
    big_y = a / (s + a) * (1 / s**2 - sp.exp(-s) / s**2)
    y = sp.inverse_laplace_transform(big_y, s, t)
    return sp.simplify(y.subs(t, 2))


def solve_numeric(a):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    def rhs(t, x):
        return [-a * x[0] + a * min(t, 1.0)]

    sol = solve_ivp(rhs, (0, 2), [0.0], rtol=1e-12, atol=1e-14, max_step=1e-3)
    expr = 1 - sp.exp(-a) / a + sp.exp(-2 * a) / a
    assert numbers_match(float(sol.y[0, -1]), float(expr), rtol=1e-9, atol=0)
    assert np.isfinite(sol.y).all()
    return expr
