"""Decide whether the final value theorem applies to Y(s) = K/(s D(s)).

Conventions: config/conventions.md.

lim_{t->inf} y(t) exists and equals lim_{s->0} s Y(s) iff every pole of s Y(s) lies in the open
left half-plane. Seeds give D stable (true), D with a right-half-plane root, D with imaginary-axis
roots, or D with a root at the origin (all false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Final value theorem",
    "family": "final-value-theorem-applicability",
    "axis_a": "A3",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"final value theorem": "final value theorem"}

# D(s) coefficient lists with display text
CASES = (
    ((1, 3, 2), "s^{2}+3s+2"),
    ((1, 2, 5), "s^{2}+2s+5"),
    ((1, 2, -3), "s^{2}+2s-3"),
    ((1, 0, 4), "s^{2}+4"),
    ((1, 3, 0), "s^{2}+3s"),
    ((1, -1, 6), "s^{2}-s+6"),
    ((1, 5, 6), "s^{2}+5s+6"),
)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    coeffs, text = CASES[rng.randrange(len(CASES))]
    k = rng.choice([2, 5, 6, 10])
    prompt = (
        f"For $Y(s)=\\dfrac{{{k}}}{{s({text})}}$, does the final value theorem give the correct "
        "value of $\\lim_{t\\to\\infty}y(t)$ (that is, does that limit exist and equal "
        "$\\lim_{s\\to0}sY(s)$)? Answer true or false."
    )
    return prompt, (k, coeffs)


def solve_symbolic(params):
    import sympy as sp

    k, coeffs = params
    s = sp.Symbol("s")
    sy = sp.cancel(k / sp.Poly(coeffs, s).as_expr())
    _, den = sp.fraction(sy)
    return all(sp.re(r) < 0 for r in sp.Poly(den, s).all_roots())


def solve_numeric(params):
    import numpy as np
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    k, coeffs = params
    den = np.polymul([1.0, 0.0], np.array(coeffs, float))
    t = np.linspace(0, 60, 60001)
    _, y = impulse(([float(k)], den), T=t)
    fvt = k / coeffs[2] if coeffs[2] != 0 else np.inf
    settled = np.max(np.abs(y[-5000:] - y[-1])) < 1e-6 and np.isfinite(fvt)
    match = settled and numbers_match(float(y[-1]), float(fvt), rtol=1e-6, atol=0)
    assert numbers_match(float(np.isfinite(y[:100]).all()), 1.0, rtol=0, atol=0)
    return bool(match)
