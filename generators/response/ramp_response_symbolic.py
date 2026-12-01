"""Unit-ramp response of a first-order lag, symbolic in t and the time constant (or pole).

Conventions: config/conventions.md.

1/(tau s + 1) with R = 1/s^2: y = t - tau + tau e^{-t/tau}.
a/(s + a): y = t - 1/a + e^{-a t}/a.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Ramp response of first-order systems",
    "family": "first-order-ramp-response-symbolic",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unit-ramp response": "unit-ramp response"}


def render(seed):
    assert isinstance(seed, int)
    tau = Random(seed).randrange(2) == 1
    g, names = (("\\dfrac{1}{\\tau s+1}", "$t$ and $\\tau$") if tau
                else ("\\dfrac{a}{s+a}", "$t$ and $a$"))
    prompt = (
        f"Give the unit-ramp response $y(t)$, $t\\geq0$, of $G(s)={g}$ (initially at rest, "
        f"input $u(t)=t$ for $t\\geq0$) as an expression in {names}."
    )
    return prompt, tau


def solve_symbolic(tau):
    import sympy as sp

    s, t, p = sp.symbols("s t tau" if tau else "s t a", positive=True)
    g = 1 / (p * s + 1) if tau else p / (s + p)
    y = sp.inverse_laplace_transform(sp.apart(g / s**2, s), s, t)
    return sp.expand(sp.simplify(y.subs(sp.Heaviside(t), 1)))


def solve_numeric(tau):
    import numpy as np
    import sympy as sp
    from scipy.signal import lsim

    from verify._lib.answer import numbers_match

    t, p = sp.symbols("t tau" if tau else "t a", positive=True)
    expr = t - p + p * sp.exp(-t / p) if tau else t - 1 / p + sp.exp(-p * t) / p
    for pv in (0.5, 3.0):
        tt = np.linspace(0, 10, 10001)
        sysd = ([1.0], [pv, 1.0]) if tau else ([pv], [1.0, pv])
        _, y, _ = lsim(sysd, tt, tt)
        f = sp.lambdify(t, expr.subs(p, pv), "numpy")
        assert numbers_match(float(np.max(np.abs(y - f(tt)))), 0.0, rtol=0, atol=1e-6)
    return sp.expand(expr)
