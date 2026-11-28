"""Percent overshoot of a second-order altitude loop, with distractor context.

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Percent overshoot",
    "family": "altitude-overshoot-distractor",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unit step": "reference r(t)=1 for t>=0",
    "percent overshoot": "100 (y_max - y_final) / y_final",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A quadcopter weighs $1.2$ kg, has four rotors, and runs on a $14.8$ V "
        r"battery; its design brief asked for an overshoot below $10\%$, and an "
        r"extra filter pole at $s=-20$ was considered during design but was not "
        r"installed. After tuning, the altitude loop from commanded to actual "
        r"altitude has closed-loop transfer function exactly "
        r"$T(s)=\dfrac{13}{s^2+4s+13}$, with time in seconds and zero initial "
        r"conditions. For a unit step command, compute the percent overshoot, "
        r"defined as $100\,(y_{\max}-y_\infty)/y_\infty$. Give it to 4 significant "
        r"figures.",
        (4, 13),
    )


def solve_symbolic(params):
    import sympy as sp

    b, c = params
    zeta = sp.Rational(b, 2) / sp.sqrt(c)
    return 100 * sp.exp(-sp.pi * zeta / sp.sqrt(1 - zeta**2))


def solve_numeric(params):
    import numpy as np
    from scipy import signal
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    b, c = params
    system = signal.lti([c], [1, b, c])
    t = np.linspace(0, 10, 400001)
    _, y = signal.step(system, T=t)
    i = int(np.argmax(y))

    def neg(x):
        return -float(signal.step(system, T=[0, x])[1][-1])

    res = minimize_scalar(neg, bracket=(t[i - 50], t[i], t[i + 50]), tol=1e-12)
    assert numbers_match(y[-1], 1.0, atol=1e-6, rtol=0)
    return 100 * (-res.fun - 1.0)
