"""Interstage disturbance transfer after cancellation. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Interstage disturbance transfer after cancellation",
    "family": "interstage-disturbance",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "single fraction": "Reduced scalar transfer in the Laplace variable s.",
    "initial rest": "Both blocks have zero initial states.",
    "interstage disturbance": "Disturbance enters between the two specified blocks.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    gain = 2 * n
    assert gain - n == n and n > 0
    return (
        f"In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, "
        f"$y=G_2(v+d)$, $u=-{gain}y$, where $G_1=(s+{n})/(s-{n})$ and $G_2=1/(s+{n})$ "
        "in Laplace notation. Derive the reduced transfer from the interstage disturbance "
        "$d$ to the output $y$. Give the exact ratio $Y(s)/D(s)$ as a single fraction in $s$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    g1 = (s + n) / (s - n)
    g2 = 1 / (s + n)
    return sp.factor(g2 / (1 + 2 * n * g1 * g2))


def solve_numeric(n):
    import sympy as sp
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    # Realize G1 as x' = n*x + u, v = 2*n*x + u. G2 gives y' = -n*y + v + d.
    # Substitute the feedback into both equations before extracting the transfer.
    num, den = ss2tf([[n, -2 * n], [2 * n, -3 * n]], [[0], [1]], [[0, 1]], [[0]])
    s = sp.Symbol("s")

    def polynomial(coefficients):
        # Integer state matrices give integer polynomial coefficients.
        assert all(numbers_match(c, round(c), atol=1e-9, rtol=0) for c in coefficients)
        return sp.Poly.from_list([round(c) for c in coefficients], s).as_expr()

    return polynomial(num[0]) / polynomial(den)
