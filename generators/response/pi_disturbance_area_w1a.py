"""Integrated output error after a step disturbance under PI control.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Integrated disturbance response",
    "family": "pi-disturbance-output-area-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "plant input": "disturbance adds to the controller output",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s+1}$ is controlled by $C(s)=2+\dfrac{3}{s}$ in unity "
        r"negative feedback with zero reference. A unit step disturbance enters at the plant "
        r"input at $t=0$. The output returns to zero. Give the exact value of $\int_0^\infty "
        r"y(t)\,dt$.",
        (1, 2, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    a, kp, ki = params
    s = sp.Symbol("s")
    p, c = 1 / (s + a), kp + ki / s
    y = p / (1 + p * c) / s
    return sp.limit(y, s, 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, kp, ki = params

    # States: y, integral of e = -y, and the running area of y.
    def rhs(t, x):
        y, z, _ = x
        u = kp * (-y) + ki * z + 1.0
        return [-a * y + u, -y, y]

    sol = solve_ivp(rhs, (0, 60), [0.0, 0.0, 0.0], rtol=1e-12, atol=1e-13)
    assert numbers_match(sol.y[0][-1], 0.0, atol=1e-9, rtol=0)
    return round(float(sol.y[2][-1]), 9)
