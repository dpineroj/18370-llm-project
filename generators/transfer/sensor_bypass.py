"""Transfer from state equations. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Transfer from state equations",
    family="parallel-sensor-transfer",
    axis_a="A2",
    axis_b="B2",
    axis_c="C2",
    axis_d="D2",
)
CONVENTIONS = {
    "zero initial states": "zero-state transfer",
    "Laplace variable": "continuous time",
    "measured output": "includes both state paths",
    "$\\dot x_1=": "First continuous state is driven by u with the displayed decay coefficient.",
    "$\\dot x_2=": "Second state is driven by the first at the stated decay rate.",
    "$y=": "Output weights are the displayed coefficients.",
    "$u$": "Scalar external input.",
}


def render(seed):
    rng = Random(seed)
    a, b, g = rng.randint(1, 3), rng.randint(5, 8), rng.randint(2, 5)
    assert 0 < a < b and b + g > a
    return (
        f"With zero initial states, a continuous-time system satisfies "
        f"$\\dot x_1=-{a}x_1+u$, $\\dot x_2=x_1-{b}x_2$. Its measured output is "
        f"$y=x_1+{g}x_2$. Using Laplace variable $s$, find the transfer from "
        "$u$ to $y$. Give $Y(s)/U(s)$ as one exact rational function.",
        (a, b, g),
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, g = params
    s = sp.Symbol("s")
    return (s + b + g) / ((s + a) * (s + b))


def solve_numeric(params):
    import numpy as np
    import sympy as sp
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    a, b, g = params
    num, den = ss2tf([[-a, 0], [1, -b]], [[1], [0]], [[1, g]], [[0]])
    # Integer matrices give integer characteristic and numerator coefficients.
    assert all(numbers_match(v, round(v), rtol=0, atol=1e-9) for v in np.r_[num[0], den])
    s = sp.Symbol("s")
    return (
        sp.Poly.from_list(list(map(round, num[0])), s).as_expr()
        / sp.Poly.from_list(list(map(round, den)), s).as_expr()
    )
