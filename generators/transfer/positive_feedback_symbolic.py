"""Closed loop with positive feedback through a constant gain h, symbolic.

Conventions: config/conventions.md.

Y = G (R + h Y) gives Y/R = G/(1 - G h): K/(s + a) -> K/(s + a - K h);
K/(s(s + a)) -> K/(s^2 + a s - K h).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Positive feedback loops",
    "family": "positive-feedback-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"positive-feedback": "positive-feedback"}


def render(seed):
    assert isinstance(seed, int)
    second = Random(seed).randrange(2) == 1
    g = "\\dfrac{K}{s(s+a)}" if second else "\\dfrac{K}{s+a}"
    prompt = (
        f"The plant $G(s)={g}$ is placed in a positive-feedback loop with constant feedback gain "
        "$h$: the plant input is the reference $r$ plus $h\\,y$. Give $Y(s)/R(s)$ as a "
        "simplified rational expression in $s$, $K$, $a$ and $h$."
    )
    return prompt, second


def solve_symbolic(second):
    import sympy as sp

    s, k, a, h = sp.symbols("s K a h")
    y, r = sp.symbols("Y R")
    g = k / (s * (s + a)) if second else k / (s + a)
    sol = sp.solve(sp.Eq(y, g * (r + h * y)), y)[0]
    return sp.factor(sp.cancel(sol / r))


def solve_numeric(second):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, k, a, h = sp.symbols("s K a h")
    expr = k / (s**2 + a * s - k * h) if second else k / (s + a - k * h)
    for kv, av, hv in ((2.0, 3.0, 0.5), (1.5, 0.4, -2.0)):
        g = ct.tf([kv], [1.0, av, 0.0] if second else [1.0, av])
        loop = ct.feedback(g, hv, sign=1)
        for sv in (0.7j, 2.0 + 1.0j):
            got = complex(expr.subs({s: sv, k: kv, a: av, h: hv}))
            assert numbers_match(abs(got - complex(loop(sv))), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
