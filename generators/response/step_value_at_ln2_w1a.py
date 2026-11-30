"""Step response of a two-pole system at a stated time.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Step response evaluation",
    "family": "step-value-at-log-time-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unit step": "u(t)=1 for t>=0", "zero initial conditions": "zero-state response"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system $G(s)=\dfrac{2}{(s+1)(s+2)}$ with zero initial conditions receives a unit "
        r"step at $t=0$, with time in seconds. Give the exact output at $t=\ln 2$ s.",
        (2, 1, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, b = params
    s = sp.Symbol("s")
    t = sp.Symbol("t", positive=True)
    y = sp.inverse_laplace_transform(k / (s * (s + a) * (s + b)), s, t)
    return sp.nsimplify(sp.simplify(y.subs(t, sp.log(2))))


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    k, a, b = params

    def rhs(t, x):
        return [x[1], -a * b * x[0] - (a + b) * x[1] + k]

    sol = solve_ivp(rhs, (0, np.log(2)), [0.0, 0.0], rtol=1e-13, atol=1e-14)
    from verify._lib.answer import numbers_match

    assert numbers_match(sol.t[-1], np.log(2), atol=1e-12, rtol=0)
    return float(sol.y[0][-1])
