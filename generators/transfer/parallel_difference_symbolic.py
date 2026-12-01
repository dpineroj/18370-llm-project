"""Transfer function of the difference of two first-order blocks, symbolic in a and b.

Conventions: config/conventions.md.

a/(s+a) - b/(s+b) = (a - b) s/((s+a)(s+b)) (unit DC gains cancel, leaving a zero at the origin);
1/(s+a) - 1/(s+b) = (b - a)/((s+a)(s+b)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Parallel interconnections",
    "family": "parallel-difference-symbolic",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"a\\neq b": "a\\neq b"}


def render(seed):
    assert isinstance(seed, int)
    unit_dc = Random(seed).randrange(2) == 1
    g1, g2 = (("\\dfrac{a}{s+a}", "\\dfrac{b}{s+b}") if unit_dc
              else ("\\dfrac{1}{s+a}", "\\dfrac{1}{s+b}"))
    prompt = (
        f"Two blocks $G_{{1}}(s)={g1}$ and $G_{{2}}(s)={g2}$, with $a>0$, $b>0$ and $a\\neq b$, "
        "are driven by the same input, and the overall output is the output of $G_{1}$ minus "
        "the output of $G_{2}$. Give the transfer function from the input to the overall output "
        "as a single simplified rational expression in $s$, $a$ and $b$."
    )
    return prompt, unit_dc


def solve_symbolic(unit_dc):
    import sympy as sp

    s, a, b = sp.symbols("s a b", positive=True)
    g1, g2 = (a / (s + a), b / (s + b)) if unit_dc else (1 / (s + a), 1 / (s + b))
    return sp.factor(sp.cancel(g1 - g2))


def solve_numeric(unit_dc):
    import control as ct
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, a, b = sp.symbols("s a b", positive=True)
    expr = ((a - b) * s if unit_dc else (b - a)) / ((s + a) * (s + b))
    for av, bv in ((1.0, 3.0), (5.0, 0.5)):
        g1 = ct.tf([av if unit_dc else 1.0], [1.0, av])
        g2 = ct.tf([bv if unit_dc else 1.0], [1.0, bv])
        diff = g1 - g2
        for sv in (0.7j, 2.0 + 1.0j):
            got = complex(expr.subs({s: sv, a: av, b: bv}))
            assert numbers_match(abs(got - complex(diff(sv))), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
