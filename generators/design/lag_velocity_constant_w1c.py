"""Velocity error constant after adding a lag compensator.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Lag compensation",
    "family": "lag-velocity-constant-w1c",
    "axis_a": "A8",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "velocity error constant": "Kv = lim s L(s) as s -> 0",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A loop $P(s)=\dfrac{4}{s(s+2)}$ is augmented with the lag compensator "
        r"$C(s)=\dfrac{s+0.1}{s+0.01}$, so $L=CP$. Give the velocity error constant "
        r"$K_v=\lim_{s\to 0} sL(s)$ exactly.",
        (4, 2, 0.1, 0.01),
    )


def solve_symbolic(params):
    import sympy as sp

    k, a, z, p = (sp.nsimplify(x) for x in params)
    s = sp.Symbol("s")
    return sp.limit(s * (s + z) / (s + p) * k / (s * (s + a)), s, 0)


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    g, a, z, p = params
    vals = [
        w * abs(g * (1j * w + z) / ((1j * w + p) * 1j * w * (1j * w + a))) for w in (1e-7, 1e-8)
    ]
    assert numbers_match(vals[0], vals[1], atol=1e-5, rtol=0)
    return round(vals[1], 6)
