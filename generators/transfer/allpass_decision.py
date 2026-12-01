"""Decide whether a rational G(s) has unit magnitude at every frequency (all-pass).

Conventions: config/conventions.md.

|j w - a| = |j w + a| for real a, so (s - a)/(s + a) and its mirrored second-order products are
all-pass (true). Mismatched magnitudes (s - a)/(s + b), b != a, or a gain other than +-1 give
false.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "All-pass transfer functions",
    "family": "allpass-decision",
    "axis_a": "A2",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"all-pass": "all-pass"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    kind = seed % 4
    a, b = rng.sample([1, 2, 3, 4, 5], 2)
    if kind == 0:
        g, params = f"\\dfrac{{s-{a}}}{{s+{a}}}", (1, (a,), (a,))
    elif kind == 1:
        g, params = f"\\dfrac{{s-{a}}}{{s+{b}}}", (1, (a,), (b,))
    elif kind == 2:
        g, params = (f"\\dfrac{{(s-{a})(s-{b})}}{{(s+{a})(s+{b})}}", (1, (a, b), (a, b)))
    else:
        g, params = f"\\dfrac{{2(s-{a})}}{{s+{a}}}", (2, (a,), (a,))
    prompt = (
        f"Does $G(s)={g}$ satisfy $|G(j\\omega)|=1$ for every real $\\omega$ (that is, is it an "
        "all-pass transfer function)? Answer true or false."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    k, zs, ps = params
    w = sp.Symbol("omega", real=True)
    s = sp.I * w
    g = k * sp.prod([s - z for z in zs]) / sp.prod([s + p for p in ps])
    mag2 = sp.simplify(sp.expand(g * sp.conjugate(g)))
    return bool(sp.simplify(mag2 - 1) == 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    k, zs, ps = params
    w = np.geomspace(1e-3, 1e3, 2001)
    s = 1j * w
    g = k * np.prod([s - z for z in zs], axis=0) / np.prod([s + p for p in ps], axis=0)
    dev = float(np.max(np.abs(np.abs(g) - 1)))
    assert numbers_match(float(np.isfinite(dev)), 1.0, rtol=0, atol=0)
    return dev < 1e-9
