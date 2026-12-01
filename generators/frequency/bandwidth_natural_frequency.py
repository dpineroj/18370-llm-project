"""Natural frequency needed for a stated -3 dB bandwidth of a standard second-order system.

Conventions: config/conventions.md.

For T(s) = wn^2/(s^2 + 2 zeta wn s + wn^2) the -3 dB bandwidth is
w_B = wn sqrt(1 - 2 zeta^2 + sqrt(4 zeta^4 - 4 zeta^2 + 2)), so wn = w_B / that factor.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Closed-loop bandwidth specification",
    "family": "bandwidth-to-natural-frequency",
    "axis_a": "A6",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D4",
    "sig_figs": 4,
}
CONVENTIONS = {"$-3$ dB": "$-3$ dB", "4 significant figures": "4 significant figures"}


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    return abs(scaled - math.floor(scaled) - 0.5) >= margin and "e" not in f"{value:.{sig}g}"


def _wn(wb, zeta):
    import math

    return wb / math.sqrt(1 - 2 * zeta**2 + math.sqrt(4 * zeta**4 - 4 * zeta**2 + 2))


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        wb = rng.choice([2, 5, 8, 10, 12, 20])
        zeta = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
        if _rounding_safe(_wn(wb, zeta)):
            break
    prompt = (
        "A closed loop is to behave as a standard second-order system "
        "$T(s)=\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+\\omega_{n}^{2}}$ with damping "
        f"ratio $\\zeta={zeta}$, and its $-3$ dB bandwidth (the frequency where $|T(j\\omega)|$ "
        f"first falls to $1/\\sqrt{{2}}$) must be {wb} rad/s. Find the required natural frequency "
        "$\\omega_{n}$ in rad/s. Give it to 4 significant figures."
    )
    return prompt, (wb, str(zeta))


def solve_symbolic(params):
    import sympy as sp

    wb, zeta = sp.Integer(params[0]), sp.Rational(params[1])
    return wb / sp.sqrt(1 - 2 * zeta**2 + sp.sqrt(4 * zeta**4 - 4 * zeta**2 + 2))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    wb, zeta = params[0], float(params[1])

    # Independent route: unit-wn bandwidth by root finding on |T(jw)|, then scale.
    def gap(w):
        return abs(1 / ((1j * w) ** 2 + 2 * zeta * 1j * w + 1)) - 1 / np.sqrt(2)

    grid = np.linspace(1e-6, 10.0, 100001)
    vals = np.array([gap(w) for w in grid])
    i = int(np.nonzero((vals[:-1] > 0) & (vals[1:] <= 0))[0][0])
    unit_bw = brentq(gap, grid[i], grid[i + 1], xtol=1e-15)
    assert numbers_match(gap(unit_bw), 0.0, rtol=0, atol=1e-12)
    return wb / unit_bw
