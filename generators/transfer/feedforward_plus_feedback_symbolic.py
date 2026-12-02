"""Block-diagram reduction with a feedforward path, symbolic in G, H and F.

Conventions: config/conventions.md.

F added at the plant output: Y = G (R - H Y) + F R -> (G + F)/(1 + G H).
F added at the plant input: Y = G (R - H Y + F R) -> G (1 + F)/(1 + G H).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Feedforward in block diagrams",
    "family": "feedforward-plus-feedback-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"sensor $H$": "sensor $H$"}


def render(seed):
    assert isinstance(seed, int)
    at_input = Random(seed).randrange(2) == 1
    where = ("added to the plant input (alongside the error signal)" if at_input
             else "added directly to the plant output")
    prompt = (
        "A plant $G$ is in a negative-feedback loop with sensor $H$ in the feedback path: the "
        "plant input is $r$ minus the sensor output. In addition, the reference $r$ is passed "
        f"through a block $F$ and {where}; the sensor measures the overall output $y$. Give "
        "$Y/R$ as a simplified expression in $G$, $H$ and $F$."
    )
    return prompt, at_input


def solve_symbolic(at_input):
    import sympy as sp

    g, h, f, y, r = sp.symbols("G H F Y R")
    eq = sp.Eq(y, g * (r - h * y + f * r)) if at_input else sp.Eq(y, g * (r - h * y) + f * r)
    return sp.factor(sp.solve(eq, y)[0] / r)


def solve_numeric(at_input):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    g, h, f = sp.symbols("G H F")
    expr = g * (1 + f) / (1 + g * h) if at_input else (g + f) / (1 + g * h)
    gt, ht, ft = ct.tf([2.0], [1.0, 3.0]), ct.tf([1.0], [0.5, 1.0]), ct.tf([1.0, 1.0], [1.0, 4.0])
    sysm = (ct.feedback(gt, ht) * (1 + ft) if at_input
            else ct.feedback(gt, ht) + ft * ct.feedback(1, gt * ht))
    for sv in (0.5j, 1.0 + 2.0j):
        vals = {g: complex(gt(sv)), h: complex(ht(sv)), f: complex(ft(sv))}
        got = complex(expr.subs(vals))
        assert numbers_match(abs(got - complex(sysm(sv))), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
