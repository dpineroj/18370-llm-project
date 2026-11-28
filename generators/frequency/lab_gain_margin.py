"""Gain margin of a third-order lag loop, with distractor context.

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Gain margin",
    "family": "lab-gain-margin-distractor",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "gain margin": "1 / |L(j w_180)| as a plain ratio",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"In a teaching lab, a thermal plate is heated by a $60$ W element and "
        r"measured with a thermocouple; students previously logged a $25$ s rise "
        r"time with a different controller, and the room temperature drifts by "
        r"about $1^\circ$C per hour. With the current controller the loop transfer "
        r"function is $L(s)=\dfrac{20}{(s+1)(s+2)(s+3)}$, time in seconds, closed "
        r"with unity negative feedback. Compute the gain margin, defined as "
        r"$1/|L(j\omega_{180})|$ where $\omega_{180}>0$ is the frequency at which "
        r"the phase of $L$ is $-180^\circ$. Give the gain margin as a plain ratio, "
        r"not in decibels, as an exact value.",
        (20, (1, 2, 3)),
    )


def solve_symbolic(params):
    import sympy as sp

    k, poles = params
    w = sp.Symbol("w", positive=True)
    loop = k / sp.prod([sp.I * w + p for p in poles])
    w180 = [r for r in sp.solve(sp.im(sp.expand_complex(1 / loop)), w) if r > 0][0]
    return sp.nsimplify(1 / sp.Abs(loop.subs(w, w180)))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, poles = params

    def loop(w):
        return k / np.prod([1j * w + p for p in poles])

    w180 = brentq(lambda x: loop(x).imag, 0.5, 50, xtol=1e-15)
    margin = 1 / abs(loop(w180))
    assert numbers_match(np.angle(loop(w180)), np.pi, atol=1e-9, rtol=0) or numbers_match(
        np.angle(loop(w180)), -np.pi, atol=1e-9, rtol=0
    )
    return round(margin, 9)
