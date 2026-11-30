"""PD gains placing double-integrator poles by natural frequency and damping.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PD controller design",
    "family": "pd-double-integrator-placement-w1c",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A plant $P(s)=1/s^2$ is controlled by $C(s)=K_p+K_d s$ in unity negative feedback. "
        r"Choose the gains so the closed-loop poles have natural frequency $3$ rad/s and "
        r"damping ratio $0.5$. Report the ordered pair $(K_p,K_d)$. Give exact values.",
        (3, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    wn, zeta = params
    z = sp.nsimplify(zeta)
    return sp.Tuple(sp.Integer(wn) ** 2, 2 * z * wn)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    wn, zeta = params
    target = np.roots([1, 2 * zeta * wn, wn**2])
    coeffs = np.real(np.poly(target))  # s^2 + Kd s + Kp
    kd, kp = coeffs[1], coeffs[2]
    assert numbers_match(abs(target[0]), wn, atol=1e-9, rtol=0)
    return (kp, kd)
