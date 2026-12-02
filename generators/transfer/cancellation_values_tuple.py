"""Values of a zero location that produce a pole-zero cancellation, as an ordered tuple.

Conventions: config/conventions.md.

(s + a)/((s + p1)(s + p2)) cancels exactly when a = p1 or a = p2.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Pole-zero cancellation",
    "family": "cancellation-values-tuple",
    "axis_a": "A2",
    "axis_b": "B4",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"ordered tuple": "ordered tuple"}


def render(seed):
    assert isinstance(seed, int)
    p1, p2 = sorted(Random(seed).sample([0, 1, 2, 3, 4, 6], 2))
    den = "".join("s" if p == 0 else f"(s+{p})" for p in (p1, p2))
    prompt = (
        f"For which real values of $a$ does $G(s)=\\dfrac{{s+a}}{{{den}}}$ have a pole-zero "
        "cancellation? Give all such values as an ordered tuple in increasing order."
    )
    return prompt, (p1, p2)


def solve_symbolic(params):
    import sympy as sp

    p1, p2 = params
    s, a = sp.symbols("s a")
    den = (s + p1) * (s + p2)
    # Cancellation iff the zero -a is a root of the denominator: resultant in s vanishes.
    res = sp.resultant(s + a, den, s)
    return tuple(sorted(sp.solve(res, a)))


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    p1, p2 = params
    hits = []
    for av in np.arange(-10.0, 10.0001, 0.5):
        roots = np.roots(np.poly([-p1, -p2]))
        if np.min(np.abs(roots + av)) < 1e-9:
            hits.append(av)
    assert numbers_match(float(len(hits)), 2.0, rtol=0, atol=0)
    return tuple(sp.Integer(int(h)) for h in hits)
