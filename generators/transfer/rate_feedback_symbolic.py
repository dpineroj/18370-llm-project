"""Closed loop with position-plus-rate feedback H(s) = 1 + b s, symbolic in K, a and b.

Conventions: config/conventions.md.

Y/R = P/(1 + P H). For P = K/(s(s+a)): K/(s^2 + (a + K b) s + K).
For P = K/(s+a): K/((1 + K b) s + a + K).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Feedback-path dynamics",
    "family": "rate-feedback-closed-loop-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"H(s)=1+bs": "H(s)=1+bs"}


def render(seed):
    assert isinstance(seed, int)
    second = Random(seed).randrange(2) == 1
    plant = "\\dfrac{K}{s(s+a)}" if second else "\\dfrac{K}{s+a}"
    prompt = (
        f"A plant $P(s)={plant}$ is in the forward path of a negative-feedback loop whose "
        "feedback path is $H(s)=1+bs$ (position plus rate feedback). The reference $r$ enters "
        "the summing junction directly, so the plant input is $r$ minus the output of $H$ "
        "acting on $y$. Give $Y(s)/R(s)$ as a simplified rational expression in $s$, $K$, $a$ "
        "and $b$."
    )
    return prompt, second


def solve_symbolic(second):
    import sympy as sp

    s, k, a, b = sp.symbols("s K a b", positive=True)
    p = k / (s * (s + a)) if second else k / (s + a)
    return sp.factor(sp.cancel(p / (1 + p * (1 + b * s))))


def solve_numeric(second):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, k, a, b = sp.symbols("s K a b", positive=True)
    expr = (k / (s**2 + (a + k * b) * s + k) if second
            else k / ((1 + k * b) * s + a + k))
    for kv, av, bv in ((2.0, 1.0, 0.5), (7.0, 3.0, 0.1)):
        p = ct.tf([kv], [1.0, av, 0.0] if second else [1.0, av])
        loop = ct.feedback(p, ct.tf([bv, 1.0], [1.0]))
        for sv in (0.5j, 1.5 + 2.0j):
            got = complex(expr.subs({s: sv, k: kv, a: av, b: bv}))
            assert numbers_match(abs(got - complex(loop(sv))), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
