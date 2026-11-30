"""Discrete-time stable gain limit behind an irrelevant hardware preamble.

Conventions: config/conventions.md. Pilot style D (distractor context first).
"""

META = {
    "target_section": "q3",
    "topic": "Discrete-time stability (Jury)",
    "family": "distractor-board-gain-limit",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e[k] = r[k] - y[k]",
    "strictly inside the unit circle": "asymptotic stability of the sampled loop",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"The controller board has a 12-bit ADC, a 168 MHz processor and a watchdog timer, "
        r"and an older firmware sampled at 100 Hz; the plant's continuous-time model was "
        r"identified from a chirp test. Using the current sample rate, the discrete loop is "
        r"a gain $K>0$ in series with $G(z)=\dfrac{z+0.5}{(z-1)(z-0.5)}$ in unity negative "
        r"feedback. The ADC, processor, watchdog, old rate and chirp details are not needed. "
        r"Find the supremum of the gains $K>0$ for which every closed-loop pole lies "
        r"strictly inside the unit circle. Give the exact value.",
        ((1, 2), (1, 1), (1, 2)),  # zero -1/2, poles 1 and 1/2 as (numerator, denominator)
    )


def solve_symbolic(params):
    import sympy as sp

    (zn, zd), (p1n, p1d), (p2n, p2d) = params
    z, k = sp.symbols("z k")
    char = sp.Poly(
        sp.expand((z - sp.Rational(p1n, p1d)) * (z - sp.Rational(p2n, p2d))
                  + k * (z + sp.Rational(zn, zd))),
        z,
    )
    c2, c1, c0 = char.all_coeffs()
    limits = [sp.solve(sp.Eq(c0, 1), k), sp.solve(char.as_expr().subs(z, -1), k)]
    return min(x for group in limits for x in group if x > 0)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    (zn, zd), (p1n, p1d), (p2n, p2d) = params
    den = np.poly([p1n / p1d, p2n / p2d])

    def radius(k):
        return max(abs(np.roots(np.polyadd(den, [0, k, k * zn / zd])))) - 1

    assert radius(0.01) < 0
    limit = brentq(radius, 0.01, 50, xtol=1e-14)
    assert radius(1.001 * limit) > 0 and numbers_match(limit, round(limit), atol=1e-9, rtol=0)
    return round(limit)
