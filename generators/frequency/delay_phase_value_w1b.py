"""Phase of a pure time delay at one frequency.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Time-delay phase",
    "family": "delay-phase-value-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {"degrees": "phase in (-180, 180]", "4 significant figures": "rounded answer"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A pure time delay of $0.1$ s has transfer function $e^{-0.1s}$. Give its "
        r"phase at $10$ rad/s in degrees, taking the value in $(-180,180]$, to 4 "
        r"significant figures.",
        (0.1, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    tau, w = (sp.nsimplify(x) for x in params)
    return -tau * w * 180 / sp.pi


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    delay, w = params
    phase = np.degrees(np.angle(np.exp(-1j * w * delay)))
    assert numbers_match(abs(np.exp(-1j * w * delay)), 1.0, atol=1e-12, rtol=0)
    return float(phase)
