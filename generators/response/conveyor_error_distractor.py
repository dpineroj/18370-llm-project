"""Combined ramp and load-disturbance steady-state error behind an irrelevant preamble.

Conventions: config/conventions.md. Pilot style D (distractor context first).
"""

META = {
    "target_section": "q3",
    "topic": "Steady-state error with a disturbance",
    "family": "distractor-conveyor-error",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
    "sig_figs": 3,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "plant input": "disturbance adds to the controller output",
    "3 significant figures": "answer rounded to three significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A packaging conveyor carries 40 kg of product on a belt whose rollers have radius "
        r"5 cm; the drive motor's thermal time constant is 20 min and its position sensor "
        r"has a bandwidth of 200 Hz. A PI tuning tried last year gave 12% overshoot and was "
        r"replaced. In the present design, belt position $y$ (in m) obeys "
        r"$Y(s)=P(s)\,[U(s)+D(s)]$ with $P(s)=\dfrac{4}{s(s+5)}$, time in seconds, and a "
        r"proportional controller $U=10E$ acts on $E=R-Y$ in unity negative feedback; the "
        r"disturbance $D$ adds at the plant input. Starting at rest, the reference is the "
        r"ramp $r(t)=3t$ and the disturbance is a constant $d=0.5$, both applied at $t=0$. "
        r"The mass, roller, thermal and sensor figures are not needed. Find the steady-state "
        r"value of $e(t)$. Give it to 3 significant figures.",
        (4, 5, 10, 3, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    g, a, k, slope, d = params
    s = sp.Symbol("s")
    plant = g / (s * (s + a))
    d = sp.nsimplify(d)
    e = (slope / s**2 - plant * d / s) / (1 + plant * k)
    return sp.limit(s * e, s, 0)


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    g, a, k, slope, d = params
    # Independent route: simulate the closed loop in state space and read e at large t.
    # States: y, ydot. ydd = -a ydot + g (k (r - y) + d).
    sys = signal.StateSpace([[0, 1], [-g * k, -a]], [[0, 0], [g * k, g]], [[-1, 0]], [[0, 0]])
    t = np.linspace(0, 40, 80001)
    u = np.column_stack([slope * t, np.full_like(t, d)])
    _, out, _ = signal.lsim(sys, U=u, T=t)
    err = slope * t + out  # out = -y
    assert numbers_match(err[-1], err[-4000], atol=1e-9, rtol=0)
    return float(err[-1])
