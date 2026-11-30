"""Steady error measured against the true output with a nonunity sensor.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Steady-state error",
    "family": "nonunity-sensor-true-error-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "negative feedback": "the controller acts on r minus the sensor output",
    "unit step": "r(t)=1 for t>=0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{10}{s+1}$ is driven by a unit gain controller acting on "
        r"$r-2y$, because the sensor in the negative feedback path has gain $2$. For a unit "
        r"step reference, give the exact steady-state value of $r-y$, the error measured "
        r"against the true output.",
        (10, 1, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, h = params
    s = sp.Symbol("s")
    p = k / (s + a)
    return 1 - (p / (1 + h * p)).subs(s, 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    k, a, h = params
    sol = solve_ivp(
        lambda t, y: [-a * y[0] + k * (1 - h * y[0])], (0, 20), [0.0], rtol=1e-12, atol=1e-12
    )
    y = sol.y[0][-1]
    assert numbers_match(-a * y + k * (1 - h * y), 0.0, atol=1e-9, rtol=0)
    return round(1 - y, 10)
