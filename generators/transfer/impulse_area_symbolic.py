"""Area under the impulse response of a stable repeated-pole system, symbolic in its parameters.

Conventions: config/conventions.md.

int_0^inf g dt = G(0): b/(s+a)^2 -> b/a^2; b(s+c)/(s+a)^2 -> b c/a^2.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Impulse-response integrals",
    "family": "impulse-area-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"g(t)": "g(t)"}


def render(seed):
    assert isinstance(seed, int)
    zero = Random(seed).randrange(2) == 1
    g = "\\dfrac{b(s+c)}{(s+a)^{2}}" if zero else "\\dfrac{b}{(s+a)^{2}}"
    cond = "$a>0$, $b>0$ and $c>0$" if zero else "$a>0$ and $b>0$"
    names = "$a$, $b$ and $c$" if zero else "$a$ and $b$"
    prompt = (
        f"The system $G(s)={g}$, with {cond}, has impulse response $g(t)$. Give the area "
        f"$\\int_{{0}}^{{\\infty}}g(t)\\,dt$ as an expression in {names}."
    )
    return prompt, zero


def solve_symbolic(zero):
    import sympy as sp

    s, t, a, b, c = sp.symbols("s t a b c", positive=True)
    g = b * (s + c) / (s + a) ** 2 if zero else b / (s + a) ** 2
    h = sp.inverse_laplace_transform(g, s, t)
    return sp.factor(sp.simplify(sp.integrate(h, (t, 0, sp.oo))))


def solve_numeric(zero):
    import numpy as np
    import sympy as sp
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    a, b, c = sp.symbols("a b c", positive=True)
    expr = b * c / a**2 if zero else b / a**2
    for av, bv, cv in ((1.0, 2.0, 3.0), (2.5, 0.7, 0.4)):
        t = np.linspace(0, 60 / av, 600001)
        num = [bv, bv * cv] if zero else [bv]
        _, y = impulse((num, np.poly([-av, -av])), T=t)
        area = np.trapezoid(y, t)
        assert numbers_match(area, float(expr.subs({a: av, b: bv, c: cv})), rtol=1e-6, atol=0)
    return sp.factor(expr)
