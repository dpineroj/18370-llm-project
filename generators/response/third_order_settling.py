"""2% settling time of an underdamped third-order servo, to 3 significant figures.

Conventions: config/conventions.md. Pilot style P (stated precision, no closed form).
"""

META = {
    "target_section": "q3",
    "topic": "Settling time of a third-order system",
    "family": "third-order-band-settling",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 3,
}
CONVENTIONS = {
    "zero initial conditions": "zero-state response",
    "unit step": "r(t)=1 for t>=0",
    "2% settling time": "defined in the question",
    "3 significant figures": "answer rounded to three significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        "A servo has closed-loop transfer function "
        "$T(s)=\\dfrac{10}{(s+1)(s^2+2s+10)}$ with time in seconds, zero initial "
        "conditions and a unit step reference. Define the 2% settling time as the "
        "smallest $t_s$ such that $|y(t)-y_\\infty|\\leq 0.02\\,|y_\\infty|$ for all "
        "$t\\geq t_s$, where $y_\\infty$ is the final value. Compute this exact "
        "definition (not an envelope approximation). Give $t_s$ in seconds to 3 "
        "significant figures.",
        (10, (1, 1), (1, 2, 10)),
    )


def _last_exit(y, final, horizon):
    import numpy as np
    from scipy.optimize import brentq

    t = np.linspace(0, horizon, 60001)
    gap = np.abs(y(t) - final) - 0.02 * abs(final)
    i = int(np.nonzero(gap > 0)[0][-1])
    return brentq(lambda x: abs(y(x) - final) - 0.02 * abs(final), t[i], t[i + 1], xtol=1e-14)


def solve_symbolic(params):
    import sympy as sp

    s = sp.Symbol("s")
    t = sp.Symbol("t", positive=True)
    k, (a, b), (c, d, e) = params
    step = sp.apart(k / (s * (a * s + b) * (c * s**2 + d * s + e)), s, full=True).doit()
    y = sp.lambdify(t, sp.re(sp.inverse_laplace_transform(step, s, t)), "numpy")
    return _last_exit(y, k / (b * e), 20)


def solve_numeric(params):
    import numpy as np
    from scipy import signal
    from scipy.interpolate import CubicSpline

    from verify._lib.answer import numbers_match

    k, (a, b), (c, d, e) = params
    system = signal.lti([k], np.polymul([a, b], [c, d, e]))
    t = np.linspace(0, 20, 400001)
    _, y = signal.step(system, T=t)
    final = k / (b * e)
    assert numbers_match(float(y[-1]), final, rtol=1e-6, atol=0)
    return _last_exit(CubicSpline(t, y), final, 20)
