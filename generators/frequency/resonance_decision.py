"""Decide whether a second-order |G(jw)| has a resonant peak above its DC value.

Conventions: config/conventions.md.

wn^2/(s^2 + 2 zeta wn s + wn^2) peaks above 1 iff zeta < 1/sqrt(2) (~0.7071). Seeds include
zeta = 0.7 (just below: true) and 0.71 (just above: false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Resonant peaks",
    "family": "resonant-peak-decision",
    "axis_a": "A6",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"DC value": "DC value"}

# (2 zeta wn, wn^2) with rational coefficients
CASES = ((1, 1), (2, 1), "07", "071", (6, 9), (2, 4), (3, 4), (4, 4))


def _coeffs(case):
    if case == "07":
        return ("1.4", "1")
    if case == "071":
        return ("1.42", "1")
    return (str(case[0]), str(case[1]))


def render(seed):
    assert isinstance(seed, int)
    b, c = _coeffs(CASES[Random(seed).randrange(len(CASES))])
    prompt = (
        f"Does the magnitude $|G(j\\omega)|$ of $G(s)=\\dfrac{{{c}}}{{s^{{2}}+{b}s+{c}}}$ exceed "
        "its DC value $|G(0)|$ at some frequency $\\omega>0$ (a resonant peak)? Answer true or "
        "false."
    )
    return prompt, (b, c)


def solve_symbolic(params):
    import sympy as sp

    b, c = (sp.Rational(v) for v in params)
    w = sp.Symbol("omega", positive=True)
    # |den(jw)|^2 = (c - w^2)^2 + b^2 w^2 dips below c^2 iff it has a positive-w minimum < c^2.
    d2 = sp.expand((c - w**2) ** 2 + b**2 * w**2)
    crit = [r for r in sp.solve(sp.diff(d2, w), w) if r.is_positive]
    return bool(crit) and bool(d2.subs(w, crit[0]) < c**2)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    b, c = (float(v) for v in params)
    w = np.linspace(1e-4, 10 * np.sqrt(c), 2_000_001)
    mag = c / np.abs(-(w**2) + 1j * b * w + c)
    assert numbers_match(float(np.isfinite(mag).all()), 1.0, rtol=0, atol=0)
    return bool(mag.max() > 1 + 1e-9)
