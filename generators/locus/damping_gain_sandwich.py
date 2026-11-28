"""Gain giving dominant poles of damping ratio 0.5 on a cubic root locus, sandwiched context.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Root locus gain for a damping ratio",
    "family": "damping-gain-sandwich",
    "axis_a": "A5",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "1 + K L(s) = 0",
    "damping ratio": "zeta = -Re(p)/|p| for the complex pair",
    "ordered pair": "answer format (a, b)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A winch for a research vessel is driven by a hydraulic motor rated at "
        r"$15$ kW, with a drum of diameter $0.6$ m; none of these details enter the "
        r"model below. In normalized units the loop is $1+K\,L(s)=0$ with "
        r"$L(s)=\dfrac{1}{s(s+4)(s+8)}$ in unity negative feedback and $K>0$. The "
        r"design places the complex pair of closed-loop poles on the branch "
        r"leaving the real axis between $0$ and $-4$, at damping ratio exactly "
        r"$0.5$. A second candidate with damping ratio $0.7$ was also evaluated "
        r"and rejected as too slow, and for the chosen design the third "
        r"closed-loop pole lies to the left of $-8$. For damping ratio exactly "
        r"$0.5$, report the ordered pair $(K,\sigma)$, where $\sigma$ is the common "
        r"real part of that complex pair. Give exact values.",
        (4, 8),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b = params
    x = sp.Symbol("x", positive=True)  # pair at -x +- j x sqrt(3)
    p = -x + sp.I * x * sp.sqrt(3)
    expr = sp.expand(p * (p + a) * (p + b))
    xs = [r for r in sp.solve(sp.im(expr), x) if 0 < r < a]
    assert len(xs) == 1
    pole = -xs[0] + sp.I * xs[0] * sp.sqrt(3)
    gain = sp.simplify(-sp.expand(pole * (pole + a) * (pole + b)))
    return sp.Tuple(sp.nsimplify(gain), -xs[0])


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b = params

    # Independent route: sweep K, track the complex pair, solve for zeta = 0.5.
    def zeta_minus_half(k):
        roots = np.roots(np.polyadd(np.poly([0, -a, -b]), [0, 0, 0, k]))
        pair = [r for r in roots if r.imag > 1e-9][0]
        return -pair.real / abs(pair) - 0.5

    k = brentq(zeta_minus_half, 30, 150, xtol=1e-12)  # breakaway gain is about 25
    roots = np.roots(np.polyadd(np.poly([0, -a, -b]), [0, 0, 0, k]))
    pair = [r for r in roots if r.imag > 1e-9][0]
    third = [r.real for r in roots if abs(r.imag) < 1e-9][0]
    assert third < -b and numbers_match(-pair.real / abs(pair), 0.5, atol=1e-9, rtol=0)
    return (k, pair.real)
