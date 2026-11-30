"""Natural frequency inferred from a step response's first peak, to 4 significant figures.

Conventions: config/conventions.md. Graphical-reasoning pilot (reading a response plot).
"""

META = {
    "target_section": "q3",
    "topic": "Second-order parameters from a step response",
    "family": "step-peak-inference-graphical",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "no zeros": "standard second-order form wn^2/(s^2+2 zeta wn s+wn^2)",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plotted unit-step response of a stable underdamped second-order system with no "
        r"zeros and unit DC gain starts at zero, rises, and reaches its first and largest "
        r"maximum $y=1.25$ at $t=0.5$ s before settling to $1$. Find the undamped natural "
        r"frequency $\omega_n$ in rad/s. Give it to 4 significant figures.",
        (0.25, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    overshoot, tpeak = (sp.nsimplify(x) for x in params)
    ln = sp.log(overshoot)
    zeta = -ln / sp.sqrt(sp.pi**2 + ln**2)
    return sp.pi / (tpeak * sp.sqrt(1 - zeta**2))


def solve_numeric(params):
    import numpy as np
    from scipy import signal
    from scipy.optimize import fsolve

    from verify._lib.answer import numbers_match

    overshoot, tpeak = params

    # Independent route: fit (zeta, wn) so a simulated step response peaks at the data.
    def peak(z, wn):
        wd = wn * np.sqrt(1 - z * z)
        tp = np.pi / wd
        return tp, 1 + np.exp(-z * wn * tp)

    z, wn = fsolve(
        lambda p: [peak(*p)[0] - tpeak, peak(*p)[1] - 1 - overshoot], [0.5, 5.0], xtol=1e-14
    )
    sys = signal.lti([wn * wn], [1, 2 * z * wn, wn * wn])
    _, y = signal.step(sys, T=[0, tpeak])
    assert numbers_match(y[-1], 1 + overshoot, atol=1e-9, rtol=0)
    return float(wn)
