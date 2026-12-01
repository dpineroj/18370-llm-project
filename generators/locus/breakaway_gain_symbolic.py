"""Gain at the real-axis breakaway point of a two-pole root locus, symbolic in the pole locations.

Conventions: config/conventions.md.

1 + K/((s+a)(s+b)) = 0 has a double root when (a - b)^2 = 4K, so K_break = (a - b)^2/4; with
a pole at the origin (b = 0) this is a^2/4.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus breakaway gain",
    "family": "breakaway-gain-symbolic",
    "axis_a": "A5",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"breakaway point": "breakaway point"}


def render(seed):
    assert isinstance(seed, int)
    origin = Random(seed).randrange(2) == 1
    if origin:
        loop, cond, names = "\\dfrac{K}{s(s+a)}", "$a>0$", "$a$"
    else:
        loop, cond, names = "\\dfrac{K}{(s+a)(s+b)}", "$b>a>0$", "$a$ and $b$"
    prompt = (
        f"For the root locus of $L(s)={loop}$ with {cond} and $K>0$, give the gain $K$ at the "
        f"breakaway point on the real axis as an expression in {names}."
    )
    return prompt, origin


def solve_symbolic(origin):
    import sympy as sp

    a, b = sp.symbols("a b", positive=True)
    s = sp.Symbol("s")
    den = s * (s + a) if origin else (s + a) * (s + b)
    # Breakaway: dK/ds = 0 with K = -den(s).
    sb = sp.solve(sp.diff(-den, s), s)[0]
    return sp.factor(sp.simplify(-den.subs(s, sb)))


def solve_numeric(origin):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, b = sp.symbols("a b", positive=True)
    expr = a**2 / 4 if origin else (b - a) ** 2 / 4
    for av, bv in ((1.0, 3.0), (2.5, 7.0)):
        bb = 0.0 if origin else bv
        ks = np.linspace(0, 20, 200001)
        disc = (av + bb) ** 2 - 4 * (av * bb + ks)
        kb = ks[np.argmax(disc < 0)]  # first gain with complex closed-loop poles
        target = float(expr.subs({a: av, b: bv}))
        assert numbers_match(kb, target, rtol=0, atol=2e-4)
    return sp.factor(expr)
