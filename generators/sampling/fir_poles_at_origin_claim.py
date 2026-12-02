"""True/false: which pole locations give a finite-length impulse response?

Conventions: config/conventions.md.

All poles at z = 0: H(z) is a polynomial in z^{-1}, so h[k] = 0 for large k (true). All poles
merely inside the unit circle (e.g. z = 0.5) give h[k] = 0.5^k, never exactly zero (false).
"""

META = {
    "target_section": "q2",
    "topic": "Finite impulse response and pole locations",
    "family": "fir-pole-location-claim",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"impulse response": "impulse response"}

CLAIMS = (
    ("origin", "has all of its poles at $z=0$"),
    ("inside", "has all of its poles strictly inside the unit circle"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        f"Claim: a causal discrete-time LTI system whose rational transfer function $H(z)$ {text} "
        "has an impulse response that is exactly zero after finitely many samples. Is the claim "
        "true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    z = sp.Symbol("z")
    k = sp.Symbol("k", integer=True, nonnegative=True)
    if key == "origin":
        h = (2 * z**2 + 3 * z + 1) / z**3
        series = sp.expand(h.subs(z, 1 / sp.Symbol("q")))
        return bool(sp.Poly(series, sp.Symbol("q")).degree() < sp.oo)
    hk = sp.Rational(1, 2) ** k  # h[k] for H = z/(z - 1/2)
    return bool(sp.solve(sp.Eq(hk, 0), k) != [])


def solve_numeric(key):
    import numpy as np
    from scipy.signal import lfilter

    from verify._lib.answer import numbers_match

    imp = np.zeros(200)
    imp[0] = 1.0
    if key == "origin":
        h = lfilter([0.0, 2.0, 3.0, 1.0], [1.0, 0.0, 0.0, 0.0], imp)
    else:
        h = lfilter([1.0], [1.0, -0.5], imp)
    assert numbers_match(float(np.isfinite(h).all()), 1.0, rtol=0, atol=0)
    return bool(np.all(h[10:] == 0.0))
