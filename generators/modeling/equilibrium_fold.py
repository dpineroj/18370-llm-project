"""Two positive equilibria of a pumped vessel. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Two positive equilibria of a pumped vessel",
    "family": "equilibrium-fold",
    "axis_a": "A1",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {
    "nonnegative": "Only physical liquid levels count.",
    "constant inflow": "Equilibrium balance of input and drainage.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. "
        f"In normalized time its level satisfies $\\dot x=q-{n}x/(1+x)^2$. For which "
        "inflows are there two distinct positive equilibrium levels? The interval is "
        "$0<q<U$ with both endpoints excluded. Give the exact upper endpoint.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    # Outflow increases up to x=1 and then decreases to zero.
    return Fraction(n, 4)


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # Equilibrium quadratic has coefficients q,2q-n,q. At the fold its roots coincide.
    def disc(q):
        return (2 * q - n) ** 2 - 4 * q * q

    q = brentq(disc, 0, n)
    assert numbers_match(-(2 * q - n) / (2 * q), 1, rtol=0, atol=1e-10)
    return q
