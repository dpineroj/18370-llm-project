"""High-frequency Bode magnitude slope.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Bode magnitude asymptotes",
    "family": "high-frequency-slope-w1b",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"dB/decade": "slope of 20 log10 |G| per decade of frequency"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$, give the slope of the asymptotic Bode "
        r"magnitude plot at very high frequency, in dB/decade, as an exact integer.",
        (1, 3),
    )


def solve_symbolic(params):
    import sympy as sp

    zeros, poles = params
    return sp.Integer(-20 * (poles - zeros))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    def mag_db(w):
        s = 1j * w
        return 20 * np.log10(abs(10 * (s + 1) / (s**2 * (s + 10))))

    slope = mag_db(1e7) - mag_db(1e6)  # dB per decade far above every corner
    assert numbers_match(slope, round(slope), atol=1e-4, rtol=0)
    return round(slope)
