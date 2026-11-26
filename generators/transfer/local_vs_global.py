"""Opening one loop in a nested servo. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Opening one loop in a nested servo",
    "family": "local-vs-global",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"inner loop stays closed": "Only the outer summing junction is disconnected."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"A normalized servo has $P(s)=1/s$, $C(s)=s/(s+{n})$, $Y=PU$ and $U=C "
        "E-2Y$. Normally $E=R-3Y$. In a loop test the outer junction is opened, "
        "an independent $E$ is injected, and the inner loop stays closed. The "
        "analyzer reports the signed signal that would be subtracted, defined "
        "here as $-3Y/E$. Give that exact signed rational function of $s$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return -3 * s / ((s + n) * (s + 2))


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.signal import ss2tf

    s = sp.Symbol("s")
    num, den = ss2tf([[-n, 0], [-n, -2]], [[1], [1]], [[0, -3]], [[0]])
    assert close(num[0, -1], 0)
    return (
        sp.Poly.from_list([round(v) for v in num[0]], s).as_expr()
        / sp.Poly.from_list([round(v) for v in den], s).as_expr()
    )
