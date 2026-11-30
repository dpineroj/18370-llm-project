"""Largest steady error left by an actuator dead zone.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Dead-zone nonlinearity",
    "family": "deadzone-steady-error-w1c",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "dead zone": "zero output for |v| <= 0.5, v -/+ 0.5 beyond",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: "
        r"$w=0$ when $|v|\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0.5$ when $v<-0.5$. The "
        r"controller is $v=2(r-y)$ with a constant reference. The output can come to rest "
        r"anywhere the actuator output is zero. Give the largest possible magnitude of the "
        r"steady-state error $r-y$ exactly.",
        (2, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    k, width = params
    e = sp.Symbol("e", positive=True)
    return sp.solve(sp.Eq(k * e, sp.nsimplify(width)), e)[0]


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, width = params

    def act(v):
        return 0.0 if abs(v) <= width else (v - width if v > 0 else v + width)

    edge = brentq(lambda e: k * e - width, 0, 10, xtol=1e-15)
    assert numbers_match(act(k * edge), 0.0, atol=1e-12, rtol=0) and act(k * edge * 1.01) > 0
    return edge
