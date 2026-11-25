"""Loaded spring linearization. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Loaded spring linearization",
    family="incremental-spring-stiffness",
    axis_a="A1",
    axis_b="B1",
    axis_c="C2",
    axis_d="D3",
)
CONVENTIONS = {
    "restoring force magnitude": "positive extension",
    "static equilibrium": "load balances spring force",
    "incremental stiffness": "local derivative",
    "$F(x)=": "The stated linear and cubic coefficients define the constitutive law in newtons.",
    "extension": "The displacement is nonnegative and measured in metres.",
    "constant load": "The specified force selects the operating point.",
}


def render(seed):
    rng = Random(seed)
    a, b, x = [rng.randint(2, 6) for _ in range(3)]
    load = a * x + b * x**3
    assert a > 0 and b > 0 and x > 0
    return (
        f"A spring has restoring force magnitude $F(x)={a}x+{b}x^3$ N for extension "
        f"$x\\geq0$ in metres. A constant load of {load} N holds it at static equilibrium. "
        "Find the incremental stiffness, defined as the derivative of force magnitude "
        "with respect to extension at this load. Give the exact value in N/m.",
        (a, b, load),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, load = params
    x = sp.Symbol("x", real=True)
    roots = [r for r in sp.solve(a * x + b * x**3 - load, x) if r.is_nonnegative]
    assert len(roots) == 1
    return a + 3 * b * roots[0] ** 2


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, load = params

    def force(x):
        return a * x + b * x**3

    x = brentq(lambda u: force(u) - load, 0, load, xtol=1e-14)
    assert numbers_match(force(x), load, rtol=1e-12, atol=1e-12)
    return force(x + 1e-15j).imag / 1e-15
