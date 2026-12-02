"""Sampling period from a closed-loop bandwidth and a sampling-rate multiple.

Conventions: config/conventions.md.

T(s) = a/(s + a) has -3 dB bandwidth a rad/s; w_s = N a gives T_s = 2 pi/(N a).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Choosing a sampling rate",
    "family": "sampling-rate-from-bandwidth",
    "axis_a": "A9",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"-3": "-3"}


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def render(seed):
    assert isinstance(seed, int)
    import math

    rng = Random(seed)
    while True:
        a, n = rng.choice([5, 8, 10, 20, 50]), rng.choice([10, 20, 30])
        if _rounding_safe(2 * math.pi / (n * a)):
            break
    prompt = (
        f"The closed loop $T(s)=\\dfrac{{{a}}}{{s+{a}}}$ is to be implemented digitally with "
        f"sampling frequency $\\omega_{{s}}=2\\pi/T_{{s}}$ equal to {n} times its $-3$ dB "
        "bandwidth (both in rad/s). What sampling period $T_{s}$ in seconds does this give? "
        "Give 4 significant figures."
    )
    return prompt, (a, n)


def solve_symbolic(params):
    import sympy as sp

    a, n = params
    w = sp.Symbol("omega", positive=True)
    wb = [r for r in sp.solve(sp.Eq(a**2 / (w**2 + a**2), sp.Rational(1, 2)), w)][0]
    return sp.N(2 * sp.pi / (n * wb), 30)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, n = params
    wb = brentq(lambda w: abs(a / (1j * w + a)) - 1 / np.sqrt(2), 1e-6, 1e6)
    assert numbers_match(wb, float(a), rtol=1e-9, atol=0)
    return float(2 * np.pi / (n * wb))
