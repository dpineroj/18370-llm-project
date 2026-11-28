"""Largest stabilizing gain of a discrete loop, with hardware distractor context.

Conventions: config/conventions.md. Pilot style D (distractor preamble, decisive data mid-question).
"""

META = {
    "target_section": "q3",
    "topic": "Discrete-time closed-loop stability",
    "family": "adc-gain-distractor",
    "axis_a": "A9",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e[k] = r[k] - y[k]",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A microcontroller with a $12$-bit ADC and a $168$ MHz clock runs a "
        r"position loop; an older firmware sampled at $100$ Hz, the new one at "
        r"$1$ kHz, and the quantization noise is negligible at this resolution. "
        r"The identified discrete-time open-loop transfer function at the new "
        r"rate, including hold and sampling, is "
        r"$G(z)=\dfrac{K(z+0.5)}{(z-1)(z-0.5)}$, and the loop is closed with "
        r"unity negative feedback with $K>0$. The closed loop is stable for small "
        r"$K>0$. Find the supremum of the gains $K$ for which it is stable. Give "
        r"the exact value.",
        (0.5, 1, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    zero, p1, p2 = (sp.nsimplify(x) for x in params)
    z, k = sp.symbols("z k")
    char = sp.Poly(sp.expand((z - p1) * (z - p2) + k * (z + zero)), z)
    _, c1, c0 = char.all_coeffs()
    limits = [sp.solve(sp.Eq(c0, 1), k), sp.solve(char.as_expr().subs(z, -1), k)]
    return min(x for group in limits for x in group if x > 0)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    zero, p1, p2 = params
    den = np.poly([p1, p2])

    def radius(k):
        return max(abs(np.roots(np.polyadd(den, k * np.array([1, zero]))))) - 1

    assert radius(0.05) < 0
    limit = brentq(radius, 0.05, 20, xtol=1e-14)
    assert radius(limit * 1.01) > 0 and numbers_match(radius(limit), 0.0, atol=1e-9, rtol=0)
    return round(limit, 9)
