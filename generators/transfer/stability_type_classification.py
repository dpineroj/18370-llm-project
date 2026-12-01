"""Classify a transfer function as asymptotically stable, marginally stable, or unstable.

Conventions: config/conventions.md.

By poles: all in the open left half-plane -> asymptotically stable; none in the right half-plane
and every imaginary-axis pole simple -> marginally stable; otherwise unstable (repeated
imaginary-axis pole or a right-half-plane pole). Seeds include repeated imaginary-axis poles.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability classification from poles",
    "family": "pole-based-stability-type",
    "axis_a": "A2",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
    "choices": ("asymptotically stable", "marginally stable", "unstable"),
}
CONVENTIONS = {"marginally stable": "marginally stable"}

DENS = (
    ("s(s^{{2}}+{w2})", "marginally stable"),
    ("s^{{2}}(s+{a})", "unstable"),
    ("(s+{a})(s^{{2}}+{a}s+{w2})", "asymptotically stable"),
    ("(s^{{2}}+{w2})^{{2}}", "unstable"),
    ("(s+{a})(s^{{2}}+{w2})", "marginally stable"),
    ("(s-{a})(s+{a})", "unstable"),
)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    idx = seed % len(DENS)
    a, w2, k = rng.choice([1, 2, 3]), rng.choice([4, 9, 16]), rng.choice([2, 3, 5])
    den = DENS[idx][0].format(a=a, w2=w2)
    prompt = (
        f"Classify the system $G(s)=\\dfrac{{{k}}}{{{den}}}$ as asymptotically stable, marginally "
        "stable, or unstable, judged by its poles and their multiplicities. Answer with exactly "
        "one of: asymptotically stable, marginally stable, unstable."
    )
    return prompt, (idx, a, w2)


def _den(idx, a, w2):
    import sympy as sp

    s = sp.Symbol("s")
    return s, [s * (s**2 + w2), s**2 * (s + a), (s + a) * (s**2 + a * s + w2),
               (s**2 + w2) ** 2, (s + a) * (s**2 + w2), (s - a) * (s + a)][idx]


def solve_symbolic(params):
    import sympy as sp

    s, den = _den(*params)
    roots = sp.roots(sp.Poly(sp.expand(den), s))
    if any(sp.re(r) > 0 for r in roots):
        return "unstable"
    axis = {r: m for r, m in roots.items() if sp.re(r) == 0}
    if not axis:
        return "asymptotically stable"
    return "marginally stable" if all(m == 1 for m in axis.values()) else "unstable"


def solve_numeric(params):
    import numpy as np
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    s, den = _den(*params)
    import sympy as sp

    coeffs = [float(c) for c in sp.Poly(sp.expand(den), s).all_coeffs()]
    # Independent route: impulse response envelope over a long horizon.
    t = np.linspace(0, 200, 40001)
    _, h = impulse(([1.0], coeffs), T=t)
    early, late = np.max(np.abs(h[: len(t) // 4])), np.max(np.abs(h[-len(t) // 4:]))
    if late < 1e-6:
        return "asymptotically stable"
    grows = late > 3 * early
    assert numbers_match(float(np.isfinite(late)), 1.0, rtol=0, atol=0)
    return "unstable" if grows else "marginally stable"
