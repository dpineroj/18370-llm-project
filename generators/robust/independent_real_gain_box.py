"""Robust stability over two independent real gains (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Robust stability over two independent real gains",
    family="independent-real-gain-box", axis_a="A4", axis_b="B4",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"independently": "two real uncertainty blocks"}


def render(seed):
    rng = Random(seed)
    b, c, hyp = rng.choice([(3, 4, 5), (5, 12, 13), (7, 24, 25)])
    a = hyp*rng.randint(2, 8)
    return (
        rf"A continuous-time two-channel servo obeys $\dot x=-{a}x+{b}u-{2*c}v$, "
        rf"$\dot y=-{a}y+{c//2}u+{b}v$, with $u=d_1 x$ and $v=d_2 y$. "
        r"The two real calibration errors are constant and vary independently "
        r"over $[-r,r]$. Find the smallest nonnegative integer $r$ for which "
        "some admissible pair gives a closed-loop state pole with nonnegative "
        "real part. Give one integer.",
        (a, b, c)
    )


def solve_symbolic(params):
    from math import isqrt

    a, b, c = params
    h = isqrt(b*b+c*c)
    assert h*h == b*b+c*c and a % h == 0 and 0 < b < h
    # Trace is negative below a/b. Determinant is bilinear, hence its
    # minimum is at a corner. Equal-sign corners give (a +/- br)^2+c^2r^2;
    # mixed-sign corners give a^2-h^2*r^2.
    return a//h


def solve_numeric(params):
    import numpy as np
    from itertools import product
    from scipy.optimize import brentq
    from verify._lib.answer import numbers_match

    a, b, c = params

    def boundary(upper_cross):
        def max_real(r):
            rates = []
            for u, v in product((-r, r), repeat=2):
                matrix = [[-a+b*u, -upper_cross*v], [c*u/2, -a+b*v]]
                rates.extend(np.linalg.eigvals(matrix).real)
            return max(rates)
        return brentq(max_real, 0, 2*a/b)

    value = boundary(2*c)
    assert not numbers_match(value, boundary(c), rtol=1e-8, atol=1e-9)
    return value
