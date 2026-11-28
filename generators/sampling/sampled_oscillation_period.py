"""Oscillation period in samples from discrete pole angle.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Discrete pole locations",
    "family": "discrete-pole-angle-period",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"samples": "period measured in sampling intervals"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A discrete-time closed loop has a complex pole pair $0.8\,e^{\pm j\pi/4}$. Its free "
        r"response is a decaying sinusoid. Give the oscillation period measured "
        r"in samples, exactly.",
        (0.8, 4),
    )


def solve_symbolic(params):
    import sympy as sp

    r, n = params
    return 2 * sp.pi / (sp.pi / n)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    r, n = params
    pole = r * np.exp(1j * np.pi / n)
    x = (pole ** np.arange(64)).real / r ** np.arange(64)
    # Zero crossings of the normalized oscillation are spaced half a period apart.
    sign = np.sign(np.round(x, 12))
    crossings = [k for k in range(1, 64) if sign[k] != sign[k - 1] and sign[k] != 0]
    period = 2 * np.mean(np.diff(crossings))
    assert numbers_match(abs(pole), r, atol=1e-12, rtol=0)
    return round(float(period), 9)
