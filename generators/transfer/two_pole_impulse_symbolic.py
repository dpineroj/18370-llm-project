"""Impulse response of a two-pole system with a zero, as an exact expression in t.

Conventions: config/conventions.md.

G(s) = K(s + z)/((s + p1)(s + p2)) with distinct numeric p1, p2: g(t) = sum of two exponentials,
coefficients K(z - p_i)/(p_j - p_i).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Inverse Laplace transform",
    "family": "two-pole-zero-impulse-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k = rng.choice([1, 2, 3, 4, 5])
        z = rng.choice([1, 2, 3, 4, 6])
        p1, p2 = sorted(rng.sample([1, 2, 3, 4, 5, 6], 2))
        if z not in (p1, p2):
            break
    prompt = (
        f"A system with transfer function $G(s)=\\dfrac{{{k}(s+{z})}}{{(s+{p1})(s+{p2})}}$ (time "
        "in seconds) starts from zero initial conditions and receives a unit impulse at $t=0$. "
        "Find its output $g(t)$ for $t>0$ as an exact expression in $t$."
    )
    return prompt, (k, z, p1, p2)


def solve_symbolic(params):
    import sympy as sp

    k, z, p1, p2 = params
    s, t = sp.symbols("s t", positive=True)
    g = sp.inverse_laplace_transform(k * (s + z) / ((s + p1) * (s + p2)), s, t)
    return sp.expand(sp.simplify(g.subs(sp.Heaviside(t), 1)))


def solve_numeric(params):
    import sympy as sp
    from scipy.signal import impulse

    from verify._lib.answer import numbers_match

    k, z, p1, p2 = params
    t = sp.Symbol("t", positive=True)
    # Independent route: residues at each pole by the cover-up rule, checked against SciPy.
    expr = sp.expand(sp.Rational(k * (z - p1), p2 - p1) * sp.exp(-p1 * t)
                     + sp.Rational(k * (z - p2), p1 - p2) * sp.exp(-p2 * t))
    grid = [i / 1000 for i in range(1501)]
    _, yy = impulse(([k, k * z], [1, p1 + p2, p1 * p2]), T=grid)
    for tv, yv in ((0.05, yy[50]), (0.4, yy[400]), (1.5, yy[1500])):
        assert numbers_match(float(expr.subs(t, tv)), float(yv), rtol=1e-6, atol=1e-9)
    return expr
