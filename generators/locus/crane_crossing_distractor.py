"""Imaginary-axis crossing gain and frequency behind an irrelevant crane preamble.

Conventions: config/conventions.md. Pilot style D (distractor context first).
"""

META = {
    "target_section": "q3",
    "topic": "Root locus imaginary-axis crossing",
    "family": "distractor-crane-crossing",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An overhead crane trolley carries a 500 kg load on a 6 m cable; the trolley motor "
        r"is rated at 3 kW and the site specification requires the load sway to stay below "
        r"2 degrees. A notch filter at the pendulum frequency was tried in simulation and "
        r"later removed. For the present trolley position loop the loop transfer function "
        r"is $L(s)=\dfrac{K}{s(s+3)(s+6)}$, time in seconds, $K>0$, in unity negative "
        r"feedback. The load, cable, motor rating, sway limit and notch filter are not needed. "
        r"As $K$ increases from zero, two root-locus branches cross the imaginary axis. Report "
        r"the ordered pair $(a,b)$, where $a$ is the gain at the crossing and $b>0$ is the "
        r"crossing frequency in rad/s. Give exact values.",
        (3, 6),
    )


def solve_symbolic(params):
    import sympy as sp

    p, q = params
    s, k = sp.symbols("s k")
    a3, a2, a1, a0 = sp.Poly(sp.expand(s * (s + p) * (s + q)) + k, s).all_coeffs()
    gain = sp.solve(sp.Eq(a2 * a1, a3 * a0), k)[0]
    return sp.Tuple(gain, sp.sqrt(a1 / a3))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    p, q = params

    def loop(w):
        return 1 / (1j * w * (1j * w + p) * (1j * w + q))

    # Independent route: phase crossover from Im L(jw) = 0, gain from |L| there.
    wc = brentq(lambda w: loop(w).imag, 0.5, 20, xtol=1e-15)
    gain = 1 / abs(loop(wc))
    assert numbers_match(gain * loop(wc).real, -1.0, atol=1e-9, rtol=0)
    return (gain, wc)
