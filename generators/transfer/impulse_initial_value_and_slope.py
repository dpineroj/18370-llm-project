"""Initial value and initial slope of an impulse response via the initial value theorem.

Conventions: config/conventions.md.

g(0+) = lim s G(s); g'(0+) = lim s (s G(s) - g(0+)) as s -> infinity (relative degree 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial value theorem",
    "family": "impulse-initial-value-and-slope",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"impulse response": "impulse response"}

CASES = [("2s+5", (2, 5), (1, 3)), ("s+4", (1, 4), (1, 2)), ("3s+1", (3, 1), (2, 4))]


def render(seed):
    assert isinstance(seed, int)
    num, _, (p, q) = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"The impulse response of $G(s)=\\dfrac{{{num}}}{{(s+{p})(s+{q})}}$ is $g(t)$. Give "
        "$g(0^{+})$ and $\\dot{g}(0^{+})$ as an ordered pair. Give exact values."
    )
    return prompt, CASES.index(next(c for c in CASES if c[0] == num))


def solve_symbolic(k):
    import sympy as sp

    _, (b1, b0), (p, q) = CASES[k]
    t, s = sp.symbols("t s", positive=True)
    G = (b1 * s + b0) / ((s + p) * (s + q))
    g = sp.inverse_laplace_transform(G, s, t)
    g0 = sp.limit(g, t, 0, "+")
    dg0 = sp.limit(sp.diff(g, t), t, 0, "+")
    return (sp.nsimplify(g0), sp.nsimplify(dg0))


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.signal import tf2ss

    from verify._lib.answer import numbers_match

    _, (b1, b0), (p, q) = CASES[k]
    A, B, C, D = tf2ss([b1, b0], np.polymul([1, p], [1, q]))
    g0 = (C @ B).item()
    dg0 = (C @ A @ B).item()
    # Cross-check against a finite difference of g(t) = C e^{At} B near t = 0.
    from scipy.linalg import expm

    h = 1e-6
    g_h = (C @ expm(A * h) @ B).item()
    assert numbers_match((g_h - g0) / h, dg0, rtol=1e-4, atol=1e-6)
    return (sp.nsimplify(round(g0, 9)), sp.nsimplify(round(dg0, 9)))
