"""Phase lag of a pure time delay at one frequency.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Time delay",
    "family": "delay-phase-lag-w1c",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "time delay": "e^{-s tau}",
    "4 significant figures": "rounded",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A control loop contains a pure time delay $e^{-0.1s}$ (time in seconds). Give the "
        r"phase lag the delay adds at $5$ rad/s, in degrees, to 4 significant figures.",
        (0.1, 5),
    )


def solve_symbolic(params):
    import sympy as sp

    tau, w = params
    return sp.deg(sp.nsimplify(tau * w))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    tau, w = params
    lag = -np.degrees(np.angle(np.exp(-1j * w * tau)))
    assert numbers_match(abs(np.exp(-1j * w * tau)), 1.0, atol=1e-12, rtol=0)
    return lag
