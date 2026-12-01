"""Gain window in which a second-order loop with a zero has complex closed-loop poles.

Conventions: config/conventions.md.

L(s) = K(s + z)/(s(s + p)) with 0 < p < z in unity negative feedback: closed loop
s^2 + (p + K)s + K z. Poles are complex iff (p + K)^2 < 4 K z, i.e. K strictly between the two
roots of K^2 + (2p - 4z)K + p^2 = 0 (the breakaway and break-in gains).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus breakaway and break-in gains",
    "family": "complex-pole-gain-window",
    "axis_a": "A5",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    p = rng.choice([1, 2, 3])
    z = rng.choice([x for x in (2, 3, 4, 5, 6) if x > p])
    prompt = (
        f"The loop $L(s)=\\dfrac{{K(s+{z})}}{{s(s+{p})}}$ with $K>0$ is closed with unity negative "
        "feedback. The closed-loop poles are a complex-conjugate (non-real) pair exactly when "
        "$K_{1}<K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$."
    )
    return prompt, (p, z)


def solve_symbolic(params):
    import sympy as sp

    p, z = params
    k = sp.Symbol("K", positive=True)
    disc = sp.expand((p + k) ** 2 - 4 * k * z)
    roots = sorted(sp.solve(disc, k), key=lambda r: float(r))
    return (sp.simplify(roots[0]), sp.simplify(roots[1]))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    p, z = params

    # Independent route: imaginary part of the closed-loop roots as a function of K.
    def imag(k):
        return float(np.max(np.abs(np.roots([1.0, p + k, k * z]).imag)))

    def disc(k):
        return (p + k) ** 2 - 4 * k * z

    grid = np.geomspace(1e-4, 1e4, 20001)
    inside = np.nonzero([imag(k) > 0 for k in grid])[0]
    lo = brentq(disc, grid[inside[0] - 1], grid[inside[0]], xtol=1e-15)
    hi = brentq(disc, grid[inside[-1]], grid[inside[-1] + 1], xtol=1e-15)
    assert numbers_match(imag((lo + hi) / 2) > 0, True, rtol=0, atol=0)
    return (lo, hi)
