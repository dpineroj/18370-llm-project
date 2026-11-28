"""Steady output offset from a step output disturbance.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Steady-state disturbance response",
    "family": "output-disturbance-offset",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "output disturbance": "added to the plant output",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s+1}$ is controlled by the gain $C=4$ in unity negative "
        r"feedback. The reference is zero and a step output disturbance of size $2$ is added to "
        r"the plant output, so the measured output is $y=Pu+d$. Give the exact steady-state value "
        r"of $y$.",
        (1, 4, 2),
    )


def solve_symbolic(params):
    import sympy as sp

    a, k, d = params
    s = sp.Symbol("s")
    sens = 1 / (1 + k / (s + a))
    return sp.limit(s * sens * d / s, s, 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, k, d = params

    # x is the plant state, y = x + d, u = -k y.
    def rhs(t, x):
        return [-a * x[0] - k * (x[0] + d)]

    sol = solve_ivp(rhs, (0, 30), [0.0], rtol=1e-12, atol=1e-12)
    y = sol.y[0][-1] + d
    assert numbers_match(rhs(0, [sol.y[0][-1]])[0], 0.0, atol=1e-9, rtol=0)
    return y
