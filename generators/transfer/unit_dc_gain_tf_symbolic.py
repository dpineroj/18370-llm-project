"""Write G(s) from its poles, zero and a unit DC gain, symbolically.

Conventions: config/conventions.md.

Zero -z, poles -p1, -p2, G(0) = 1: G = p1 p2 (s + z)/(z (s + p1)(s + p2)).
Poles only: G = p1 p2/((s + p1)(s + p2)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Transfer functions from pole-zero data",
    "family": "unit-dc-gain-tf-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"DC gain": "DC gain"}


def render(seed):
    assert isinstance(seed, int)
    zero = Random(seed).randrange(2) == 1
    if zero:
        desc = ("a single finite zero at $s=-z$, poles at $s=-p_{1}$ and $s=-p_{2}$ and no other "
                "poles or zeros (with $z$, $p_{1}$, $p_{2}$ all positive)")
        names = "$s$, $z$, $p_{1}$ and $p_{2}$"
    else:
        desc = ("poles at $s=-p_{1}$ and $s=-p_{2}$ and no finite zeros (with $p_{1}$, $p_{2}$ "
                "positive)")
        names = "$s$, $p_{1}$ and $p_{2}$"
    prompt = (
        f"A transfer function $G(s)$ has {desc}, and its DC gain is $G(0)=1$. Give $G(s)$ as an "
        f"expression in {names}."
    )
    return prompt, zero


def solve_symbolic(zero):
    import sympy as sp

    s, z, p1, p2, k = sp.symbols("s z p_1 p_2 k", positive=True)
    shape = ((s + z) if zero else 1) / ((s + p1) * (s + p2))
    gain = sp.solve(sp.Eq(k * shape.subs(s, 0), 1), k)[0]
    return sp.factor(gain * shape)


def solve_numeric(zero):
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, z, p1, p2 = sp.symbols("s z p_1 p_2", positive=True)
    expr = (p1 * p2 * (s + z) / (z * (s + p1) * (s + p2)) if zero
            else p1 * p2 / ((s + p1) * (s + p2)))
    for zv, a, b in ((2.0, 1.0, 5.0), (0.3, 4.0, 0.7)):
        vals = {z: zv, p1: a, p2: b}
        f = sp.lambdify(s, expr.subs(vals), "numpy")
        assert numbers_match(float(f(0.0)), 1.0, rtol=1e-12, atol=0)
        if zero:
            assert numbers_match(abs(f(-zv)), 0.0, rtol=0, atol=1e-12)
        hf = abs(f(1e8j)) * 1e8 ** (2 - int(zero))
        assert numbers_match(hf, a * b / (zv if zero else 1.0), rtol=1e-4, atol=0)
    return sp.factor(expr)
