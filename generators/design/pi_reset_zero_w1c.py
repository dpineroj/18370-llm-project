"""Zero of a PI controller from its reset time.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "PI controller parameters",
    "family": "pi-reset-time-zero-w1c",
    "axis_a": "A8",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "reset time": "C(s) = Kp (1 + 1/(Ti s))",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain "
        r"$K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane "
        r"exactly.",
        (2, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    kp, ti = params
    s = sp.Symbol("s")
    return sp.solve(kp * (sp.nsimplify(ti) * s + 1), s)[0]


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    kp, ti = params
    zero = np.roots([kp * ti, kp])[0].real
    assert numbers_match(kp * (1 + 1 / (ti * zero)), 0.0, atol=1e-12, rtol=0)
    return zero
