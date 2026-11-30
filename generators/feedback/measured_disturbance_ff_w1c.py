"""DC gain of an ideal feedforward from a measured disturbance.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Feedforward from measured disturbances",
    "family": "measured-disturbance-feedforward-w1c",
    "axis_a": "A10",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "ideal feedforward": "F = -Pd/P cancels the disturbance",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A measured disturbance $d$ affects the output through $P_d(s)=\dfrac{1}{s+3}$ and "
        r"the control input acts through $P(s)=\dfrac{2}{s+1}$, so $Y=Pu+P_dd$. The ideal "
        r"feedforward $u=F(s)d$ with $F=-P_d/P$ cancels $d$. Give $F(0)$ exactly.",
        ((1, 3), (2, 1)),
    )


def solve_symbolic(params):
    import sympy as sp

    (kd, pd), (kp, pp) = params
    s = sp.Symbol("s")
    f = -(kd / (s + pd)) / (kp / (s + pp))
    return sp.simplify(f.subs(s, 0))


def solve_numeric(params):
    from verify._lib.answer import numbers_match

    (kd, pd), (kp, pp) = params
    f0 = -(kd / pd) / (kp / pp)
    assert numbers_match(kp / pp * f0 + kd / pd, 0.0, atol=1e-12, rtol=0)
    return f0
