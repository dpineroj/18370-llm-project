"""Largest stabilizing gain of a quartic loop, context before and after the data.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Routh-Hurwitz stability range",
    "family": "routh-quartic-sandwich",
    "axis_a": "A4",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "4 significant figures": "answer rounded to four significant figures",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A conveyor tension loop runs on a programmable logic controller with a "
        r"$2$ ms scan time, and its load cell is calibrated monthly; maintenance "
        r"records show the drive was rewound last spring. None of these facts "
        r"enter the model below. In normalized units the current design closes a "
        r"unity negative feedback loop around $L(s)=\dfrac{K(s+3)}{s(s+1)(s+2)(s+4)}$ "
        r"with a gain $K>0$, and the closed loop is stable for small $K>0$. "
        r"For comparison, an older version of the same loop used "
        r"$L(s)=\dfrac{K}{s(s+1)(s+2)}$ and was stable for $0<K<6$; that version "
        r"is no longer installed, and a tension specification of $\pm 2\%$ is met "
        r"at the current operating gain. For the current design only, find the "
        r"supremum of the gains $K$ for which the closed loop is stable, to 4 "
        r"significant figures.",
        (3, (0, 1, 2, 4)),
    )


def solve_symbolic(params):
    import sympy as sp

    z, poles = params
    s, k = sp.symbols("s k")
    a4, a3, a2, a1, a0 = sp.Poly(
        sp.expand(sp.prod([s + p for p in poles]) + k * (s + z)), s
    ).all_coeffs()
    b1 = (a3 * a2 - a4 * a1) / a3
    c1 = sp.together((b1 * a1 - a3 * a0) / b1)
    roots = [r for r in sp.solve(sp.numer(c1), k) if r.is_positive]
    return min(roots)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    z, poles = params
    den = np.poly([-p for p in poles])

    def abscissa(k):
        return max(np.roots(np.polyadd(den, k * np.array([1, z]))).real)

    assert abscissa(0.5) < 0
    limit = brentq(abscissa, 0.5, 60, xtol=1e-14)
    assert abscissa(1.01 * limit) > 0
    assert numbers_match(abscissa(limit), 0.0, atol=1e-7, rtol=0)
    return limit
