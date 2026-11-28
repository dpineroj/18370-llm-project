"""Steady-state error from a ramp reference plus a plant-input load, with distractor context.

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Steady-state error with a load disturbance",
    "family": "conveyor-mixed-error",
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
        r"A packaging conveyor uses a belt of mass $40$ kg on rollers of radius "
        r"$5$ cm; an earlier PI tuning gave $12\%$ overshoot and was replaced, and "
        r"the position sensor has a bandwidth of $200$ Hz, far above the loop "
        r"bandwidth. In normalized units the belt position obeys "
        r"$Y(s)=\dfrac{4}{s(s+5)}\,(U(s)+D(s))$, where $D$ is a load at the "
        r"plant input, and the current controller is the pure gain $U=10\,E$ with "
        r"unity negative feedback, $E=R-Y$. Starting at time zero the reference is "
        r"the ramp $r(t)=3t$ and a constant load $d(t)=0.5$ acts from the same "
        r"instant. Find the steady-state value of $e(t)$, signed, to 3 significant "
        r"figures.",
        (4, 5, 10, 3, 0.5),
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

    # Independent route: time-domain simulation of y'' + a y' = g (k e + load), e = slope t - y.
    def rhs(t, x):
        y, v = x
        return [v, -a * v + g * (k * (slope * t - y) + load)]

    sol = solve_ivp(rhs, (0, 40), [0, 0], rtol=1e-12, atol=1e-12, dense_output=True)
    late = [slope * t - sol.sol(t)[0] for t in (38.0, 40.0)]
    assert numbers_match(late[0], late[1], atol=1e-8, rtol=0)
    return late[1]
