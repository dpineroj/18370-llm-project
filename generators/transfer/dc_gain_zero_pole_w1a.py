"""DC gain of a transfer function with a zero.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Steady-state gain",
    "family": "dc-gain-with-zero-w1a",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"DC gain": "G(0)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $G(s)=\dfrac{5(s+2)}{(s+1)(s+4)}$, give the DC gain $G(0)$ exactly.",
        (5, 2, 1, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    k, z, p1, p2 = params
    return sp.Rational(k * z, p1 * p2)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    k, z, p1, p2 = params
    # Controllable canonical form of k(s+z)/((s+p1)(s+p2)) driven by a unit step.
    a1, a0 = p1 + p2, p1 * p2

    def rhs(t, x):
        return [x[1], -a0 * x[0] - a1 * x[1] + 1.0]

    sol = solve_ivp(rhs, (0, 60), [0.0, 0.0], rtol=1e-12, atol=1e-12)
    y = k * (z * sol.y[0][-1] + sol.y[1][-1])
    assert numbers_match(sol.y[1][-1], 0.0, atol=1e-9, rtol=0)
    return round(y, 9)
