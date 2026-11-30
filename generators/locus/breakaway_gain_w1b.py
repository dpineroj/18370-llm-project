"""Gain at the breakaway point of a two-pole locus.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Root locus breakaway gain",
    "family": "breakaway-gain-two-pole-w1b",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "K > 0 root locus"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"For the positive gain root locus of $1+\dfrac{K}{s(s+4)}=0$, the two branches "
        r"meet on the real axis and break away. Give the exact value of $K$ at the "
        r"breakaway point.",
        4,
    )


def solve_symbolic(p):
    import sympy as sp

    s = sp.Symbol("s")
    gain = -s * (s + p)
    point = sp.solve(sp.diff(gain, s), s)[0]
    return gain.subs(s, point)


def solve_numeric(p):
    from scipy.optimize import minimize_scalar

    from verify._lib.answer import numbers_match

    # On the real segment (-p, 0), K(s) = -s(s+p) peaks at the breakaway point.
    res = minimize_scalar(
        lambda s: s * (s + p), bounds=(-p, 0), method="bounded", options={"xatol": 1e-12}
    )
    gain = -res.fun
    assert numbers_match(res.x, -p / 2, atol=1e-6, rtol=0)
    return round(gain, 9)
