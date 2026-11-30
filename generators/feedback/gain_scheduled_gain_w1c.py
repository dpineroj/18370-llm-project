"""Scheduled controller gain that holds the local loop gain.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Gain scheduling",
    "family": "gain-scheduling-local-gain-w1c",
    "axis_a": "A10",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "local gain": "derivative of the static nonlinearity at the operating point",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A static actuator has output $y=u^3$. At the operating point $u_0=2$ its local gain "
        r"is $dy/du$. A scheduled controller gain $K_c$ in series must make the local loop "
        r"gain $K_c\,dy/du$ equal to $6$. Give $K_c$ exactly.",
        (2, 6),
    )


def solve_symbolic(params):
    import sympy as sp

    u0, target = params
    u = sp.Symbol("u")
    return sp.Rational(target) / sp.diff(u**3, u).subs(u, u0)


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    u0, target = params
    h = 1e-5
    slope = ((u0 + h) ** 3 - (u0 - h) ** 3) / (2 * h)
    assert numbers_match(slope, 12.0, atol=1e-6, rtol=0)
    return round(target / slope, 9)
