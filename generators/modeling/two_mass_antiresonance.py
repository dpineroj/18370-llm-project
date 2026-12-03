"""Antiresonance (imaginary-axis zeros) of a two-mass spring system, collocated output.

Conventions: config/conventions.md.

Force on mass i, output position of mass i: X_i/F = (m_j s^2 + k)/(s^2 (m_1 m_2 s^2 + k(m_1+m_2))),
so the zeros sit at s = +-i sqrt(k/m_j), where j is the other mass.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Two-mass flexible system",
    "family": "two-mass-antiresonance",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"stiffness": "stiffness"}


def render(seed):
    assert isinstance(seed, int)
    i = Random(seed).choice([1, 2])
    prompt = (
        "Two masses $m_{1}$ and $m_{2}$ slide without friction and are joined by a spring of "
        f"stiffness $k$. A force $f$ acts on $m_{{{i}}}$, and the output is the position of "
        f"$m_{{{i}}}$. The transfer function from $f$ to that position has a pair of zeros on "
        "the imaginary axis at $s=\\pm i\\omega_{z}$. Give $\\omega_{z}$ in rad/s as an "
        "expression in $m_{1}$, $m_{2}$ and $k$."
    )
    return prompt, i


def solve_symbolic(i):
    import sympy as sp

    s = sp.Symbol("s")
    m1, m2, k = sp.symbols("m_1 m_2 k", positive=True)
    M = sp.Matrix([[m1 * s**2 + k, -k], [-k, m2 * s**2 + k]])
    f = sp.Matrix([1, 0]) if i == 1 else sp.Matrix([0, 1])
    x = M.LUsolve(f)
    num = sp.factor(sp.fraction(sp.cancel(x[i - 1]))[0])
    roots = sp.solve(num, s)
    w = {sp.simplify(sp.im(r)) for r in roots}
    pos = [v for v in w if v.is_positive]
    assert len(pos) == 1
    return sp.simplify(pos[0])


def solve_numeric(i):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    m1s, m2s, ks = sp.symbols("m_1 m_2 k", positive=True)
    expr = sp.sqrt(ks / (m2s if i == 1 else m1s))
    for m1, m2, k in ((1.0, 2.0, 3.0), (2.5, 0.5, 4.0)):
        # Frequency response from simulation-free modal sum: find |X_i/F| minimum on a grid.
        w = np.linspace(0.01, 10, 400001)
        s = 1j * w
        det = (m1 * s**2 + k) * (m2 * s**2 + k) - k**2
        num = (m2 * s**2 + k) if i == 1 else (m1 * s**2 + k)
        g = np.abs(num / det)
        wz = w[np.argmin(g)]
        exact = float(expr.subs({m1s: m1, m2s: m2, ks: k}))
        assert numbers_match(wz, exact, rtol=1e-4, atol=0)
    return expr
