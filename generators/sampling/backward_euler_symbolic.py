"""Backward-Euler discretization of a first-order controller, symbolic in T.

Conventions: config/conventions.md.

C(s) = b/(s + a) with s = (z - 1)/(T z) gives C(z) = b T z/((1 + a T) z - 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Discretizing a continuous controller",
    "family": "backward-euler-discretization",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"backward-Euler": "backward-Euler"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, b = rng.choice([1, 2, 3, 5]), rng.choice([2, 3, 4, 10])
    prompt = (
        f"The continuous controller $C(s)=\\dfrac{{{b}}}{{s+{a}}}$ is discretized with the "
        "backward-Euler substitution $s=\\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. "
        "Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$."
    )
    return prompt, (a, b)


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    z, t = sp.symbols("z T", positive=True)
    return sp.factor(sp.cancel((b / (sp.Symbol("s") + a)).subs(sp.Symbol("s"), (z - 1) / (t * z))))


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, b = params
    z, t = sp.symbols("z T", positive=True)
    # Independent route: the backward-Euler difference equation u[k] = (u[k-1] + b T e[k])/(1+aT)
    # gives U/E = b T/((1 + a T) - z^{-1}) = b T z/((1 + a T) z - 1).
    expr = sp.factor(b * t * z / ((1 + a * t) * z - 1))
    for zv, tv in ((1.5, 0.1), (2.0, 0.25)):
        # Impulse response check: u[0] = bT/(1+aT), u[k] = u[k-1]/(1+aT).
        u0 = b * tv / (1 + a * tv)
        series = sum(u0 * (1 / (1 + a * tv)) ** k * zv ** (-k) for k in range(2000))
        assert numbers_match(abs(complex(expr.subs({z: zv, t: tv})) - series), 0.0, rtol=0,
                             atol=1e-9)
    return expr
