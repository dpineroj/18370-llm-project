"""PI gains that cancel the plant pole and set a time constant.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PI controller design",
    "family": "pi-plant-pole-cancellation",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "e = r - y", "ordered pair": "answer format (a, b)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=\dfrac{1}{s+3}$ is controlled by a PI controller "
        r"$C(s)=K_p+\dfrac{K_i}{s}$ in unity negative feedback. Choose the gains so the controller "
        r"zero cancels the plant pole and the closed loop is first order with time constant "
        r"$0.2$ s. Report the ordered pair $(K_p,K_i)$. Give exact values.",
        (3, 0.2),
    )


def solve_symbolic(params):
    import sympy as sp

    a, tau = params
    kp = 1 / sp.nsimplify(tau)
    return sp.Tuple(kp, kp * a)


def solve_numeric(params):
    import numpy as np
    from scipy import signal

    from verify._lib.answer import numbers_match

    a, tau = params
    kp = 1 / tau
    ki = kp * a
    closed = signal.lti(
        np.polymul([kp, ki], [1]), np.polyadd(np.polymul([1, 0], [1, a]), [0, kp, ki])
    )
    poles = np.sort(closed.poles.real)
    assert numbers_match(poles[-1], -1 / tau, atol=1e-6, rtol=0) or numbers_match(
        poles[0], -1 / tau, atol=1e-6, rtol=0
    )
    return (kp, ki)
