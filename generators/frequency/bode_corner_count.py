"""Count the distinct corner frequencies of an asymptotic Bode magnitude plot.

Conventions: config/conventions.md.

Corners come from real poles and zeros (|p|) and from complex pairs (natural frequency wn); the
origin pole adds no corner. Seeds make one complex-pair wn coincide with a real zero or pole, so
the distinct count is less than the number of factors.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Asymptotic Bode plots",
    "family": "bode-corner-frequency-count",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"counting each distinct break frequency once": "counting each distinct break "
                                                              "frequency once"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        zeros = rng.sample([1, 2, 5, 10, 20], 2)
        poles = rng.sample([3, 4, 8, 20, 50], 1)
        wn = rng.choice(zeros + poles)
        zeta2 = rng.choice([1, 2, 4])  # coefficient 2 zeta wn = zeta2 * wn / 5
        if 2 * wn > zeta2 * wn / 5:
            break
    num = "".join(f"(s+{z})" for z in sorted(zeros))
    lin = format(zeta2 * wn / 5, "g")
    den = f"s(s+{poles[0]})(s^{{2}}+{lin}s+{wn * wn})"
    prompt = (
        f"For $G(s)=\\dfrac{{100{num}}}{{{den}}}$, how many corner (break) frequencies appear in "
        "its asymptotic Bode magnitude plot, counting each distinct break frequency once? Give a "
        "single integer."
    )
    return prompt, (tuple(sorted(zeros)), poles[0], wn, zeta2)


def solve_symbolic(params):
    import sympy as sp

    zeros, pole, wn, zeta2 = params
    s = sp.Symbol("s")
    quad = s**2 + sp.Rational(zeta2 * wn, 5) * s + wn**2
    corners = {sp.Integer(z) for z in zeros} | {sp.Integer(pole)}
    corners.add(sp.sqrt(sp.Poly(quad, s).all_coeffs()[2]))
    return sp.Integer(len(corners))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    zeros, pole, wn, zeta2 = params
    # Independent route: break frequencies are the magnitudes of all nonzero poles and zeros.
    den = np.polymul([1.0, pole], [1.0, zeta2 * wn / 5, wn * wn])
    mags = sorted(np.concatenate([np.abs(np.roots(den)), [float(z) for z in zeros]]))
    distinct = [mags[0]]
    for m in mags[1:]:
        if not numbers_match(m, distinct[-1], rtol=1e-9, atol=0):
            distinct.append(m)
    return len(distinct)
