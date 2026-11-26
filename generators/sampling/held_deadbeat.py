"""Deadbeat gain with a two-tick hold. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Deadbeat gain with a two-tick hold",
    "family": "held-deadbeat",
    "axis_a": "A9",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {
    "held unchanged": "The same input acts on both updates.",
    "arbitrary initial": "One gain must reset every initial state.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 1
    return (
        f"A dimensionless sampled system obeys $x[k+1]=-{n}x[k]+u[k]$, one update per "
        "second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep "
        "it held unchanged for that update and the next. For arbitrary initial $x[0]$, "
        "choose the real gain that makes $x[2]=0$. Give the exact signed gain.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # Lift the plant over the full held interval: x2=n**2*x0+(1-n)u.
    return Fraction(n * n, 1 - n)


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def final(g, x):
        u = -g * x
        for _ in range(2):
            x = -n * x + u
        return x

    g = brentq(lambda g: final(g, 1.0), -2 * n * n, 2 * n * n)
    assert numbers_match(final(g, -3.0), 0, rtol=0, atol=1e-10)
    return g
