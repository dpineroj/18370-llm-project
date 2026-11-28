"""Steady-state error from a ramp plus plant-input load, context before and after the data.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Steady-state error with a load disturbance",
    "family": "ramp-load-sandwich",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
    "sig_figs": 3,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "plant input": "the load adds to the controller output",
    "3 significant figures": "answer rounded to three significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A telescope azimuth drive uses a direct-drive motor and a $24$-bit "
        r"absolute encoder, and its enclosure is temperature controlled; none of "
        r"these details enter the model below. In normalized units the azimuth "
        r"angle obeys $Y(s)=\dfrac{5}{s(s+2)}\,(U(s)+D(s))$, where $D$ is a "
        r"torque load at the plant input, and the current controller is $U=8E$ "
        r"with unity negative feedback, $E=R-Y$. From time zero the reference is "
        r"the ramp $r(t)=2t$ and a constant load $d(t)=0.4$ acts from the same "
        r"instant. A PI controller $U=(8+2/s)E$ was also evaluated on this drive "
        r"and would remove the ramp error entirely, but it was rejected because of "
        r"its overshoot, and with no load the current loop's ramp error is "
        r"$0.1$. For the current proportional controller with the load acting, "
        r"find the steady-state value of $e(t)$, signed, to 3 significant figures.",
        (5, 2, 8, 2, 0.4),
    )


def solve_symbolic(params):
    import sympy as sp

    g, a, k, slope, load = params
    s = sp.Symbol("s")
    plant = g / (s * (s + a))
    err = (slope / s**2 - plant * sp.nsimplify(load) / s) / (1 + k * plant)
    return sp.limit(s * err, s, 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    g, a, k, slope, load = params

    def rhs(t, x):
        y, v = x
        return [v, -a * v + g * (k * (slope * t - y) + load)]

    sol = solve_ivp(rhs, (0, 40), [0, 0], rtol=1e-12, atol=1e-12, dense_output=True)
    late = [slope * t - sol.sol(t)[0] for t in (38.0, 40.0)]
    assert numbers_match(late[0], late[1], atol=1e-8, rtol=0)
    return late[1]
