"""Sensitivity functions for parameter variation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sensitivity functions for parameter variation",
    "family": "plant-elasticity",
    "axis_a": "A10",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "Feedback is subtracted without sensor scaling."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the "
        f"reference-to-output transfer. The scalar $a>0$ varies in both occurrences. "
        f"Evaluate the normalized parameter sensitivity $(a/T)\\partial T/\\partial a$ "
        f"at $a={n}$. Give an exact rational function of $s$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s, a = sp.symbols("s a")
    T = a / (s + 2 * a)
    return sp.factor((a * sp.diff(T, a) / T).subs(a, n))


def solve_numeric(n):
    import sympy as sp

    from verify._lib.answer import numbers_match

    s = sp.Symbol("s")
    h = 1e-18
    # Identify denominator offset from relative changes in measured closed-loop gain.
    x = n
    a = n + 1j * h
    g = a / (x + a)
    t = g / (1 + g)
    elasticity = n * t.imag / (h * t.real)
    offset = x / elasticity - x
    assert numbers_match(offset, round(offset), atol=1e-9, rtol=0)
    return s / (s + round(offset))
