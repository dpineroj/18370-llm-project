"""Heater power that holds a lumped thermal mass above ambient.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Thermal modeling",
    "family": "heater-holding-power-w1a",
    "axis_a": "A1",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"ambient": "surroundings at constant temperature"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An oven with heat capacity $50$ J/K loses heat to the ambient through a thermal "
        r"resistance of $0.2$ K/W, so $50\,\dot T=q-(T-T_a)/0.2$, where $q$ is the heater "
        r"power in W and $T_a$ the constant ambient temperature. Choose the constant heater "
        r"power that holds the oven exactly $30$ K above ambient in steady state. Give $q$ in "
        r"W as an exact value.",
        (50, 0.2, 30),
    )


def solve_symbolic(params):
    import sympy as sp

    cap, res, rise = (sp.nsimplify(x) for x in params)
    q = sp.Symbol("q")
    return sp.solve(sp.Eq(q - rise / res, 0), q)[0]


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    cap, res, rise = params
    q = rise / res
    sol = solve_ivp(lambda t, x: [(q - x[0] / res) / cap], (0, 400), [0.0], rtol=1e-12, atol=1e-12)
    assert numbers_match(sol.y[0][-1], rise, atol=1e-6, rtol=0)
    return q
