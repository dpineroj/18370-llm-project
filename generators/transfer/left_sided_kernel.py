"""Anticausal bilateral Laplace inversion. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Anticausal bilateral Laplace inversion",
    "family": "left-sided-kernel",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"bilateral": "Transform integrates over the entire real line."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized LTI filter has bilateral Laplace impulse-response transform "
        f"$H(s)=1/(s+{n})$ with region of convergence $\\mathrm{{Re}}(s)<-{n}$. For "
        f"strictly negative $t$, give the exact expression for its impulse response "
        f"$h(t)$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return -sp.exp(-n * t)


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.integrate import quad

    from verify._lib.answer import numbers_match

    t = sp.Symbol("t")
    s0 = -n - 1
    # Recover the left exponential's signed weight from its transform integral.
    moment = quad(lambda v: np.exp((-n - s0) * v), -np.inf, 0)[0]
    weight = (1 / (s0 + n)) / moment
    assert numbers_match(weight, round(weight), rtol=0, atol=1e-10)
    return round(weight) * sp.exp(-n * t)
