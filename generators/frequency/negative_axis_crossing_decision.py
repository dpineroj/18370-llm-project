"""Decide whether a Nyquist plot crosses the negative real axis at a finite frequency.

Conventions: config/conventions.md.

K/(s(s + a)) has phase -90 - atan(w/a) > -180 for all finite w: no crossing (false).
K/(s(s + a)(s + b)) reaches -180 at w = sqrt(ab): crossing (true).
K/((s + a)(s + b)) has phase above -180: no crossing (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Nyquist plot geometry",
    "family": "negative-real-axis-crossing-decision",
    "axis_a": "A6",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"finite frequency": "finite frequency"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = seed % 3
    k = rng.choice([2, 5, 10])
    a, b = sorted(rng.sample([1, 2, 3, 5], 2))
    den = {0: f"s(s+{a})", 1: f"s(s+{a})(s+{b})", 2: f"(s+{a})(s+{b})"}[kind]
    prompt = (
        f"Does the Nyquist plot of $L(j\\omega)$ for $L(s)=\\dfrac{{{k}}}{{{den}}}$ cross the "
        "negative real axis at some finite frequency $\\omega>0$? Answer true or false."
    )
    return prompt, (kind, k, a, b)


def solve_symbolic(params):
    import sympy as sp

    kind, k, a, b = params
    w = sp.Symbol("w", positive=True)
    s = sp.I * w
    den = {0: s * (s + a), 1: s * (s + a) * (s + b), 2: (s + a) * (s + b)}[kind]
    # L(jw) = k conj(D)/|D|^2, so its sign pattern is that of k conj(D).
    imag = sp.im(sp.expand(k * sp.conjugate(den)))
    real = sp.re(sp.expand(k * sp.conjugate(den)))
    sols = [r for r in sp.solve(sp.Eq(imag, 0), w) if r.is_positive]
    return any(real.subs(w, r) < 0 for r in sols)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    kind, k, a, b = params
    w = np.geomspace(1e-4, 1e4, 400001)
    s = 1j * w
    den = {0: s * (s + a), 1: s * (s + a) * (s + b), 2: (s + a) * (s + b)}[kind]
    val = k / den
    flips = np.nonzero(np.sign(val.imag[:-1]) != np.sign(val.imag[1:]))[0]
    hit = any(val.real[i] < 0 for i in flips)
    assert numbers_match(float(np.isfinite(val).all()), 1.0, rtol=0, atol=0)
    return bool(hit)
