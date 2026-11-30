"""Phase lag of the zero-order hold's half-sample delay.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Sampling delay",
    "family": "zoh-half-sample-phase-lag-w1c",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {
    "half-sample delay": "ZOH approximated as a delay of T/2",
    "4 significant figures": "rounded",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A zero-order hold with period $T=0.02$ s is approximated as a pure half-sample "
        r"delay $e^{-sT/2}$. Give the phase lag it adds at $10$ rad/s, in degrees, to 4 "
        r"significant figures.",
        (0.02, 10),
    )


def solve_symbolic(params):
    import sympy as sp

    t, w = params
    return sp.deg(sp.nsimplify(w * t / 2))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    t, w = params
    lag = -np.degrees(np.angle(np.exp(-1j * w * t / 2)))
    assert numbers_match(abs(np.exp(-1j * w * t / 2)), 1.0, atol=1e-12, rtol=0)
    return lag
