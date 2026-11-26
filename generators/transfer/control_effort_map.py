"""Control effort due to a reference. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Control effort due to a reference",
    "family": "control-effort-map",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"initial rest": "Use zero-state transfer ratios."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        f"At initial rest a normalized servo has $P(s)=1/(s+{n})$, $C(s)=2/s$, "
        "$U=C(R-Y)$ and $Y=PU$. Give the exact reference-to-actuator transfer "
        "$U(s)/R(s)$ as a single rational function.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    s = sp.Symbol("s")
    return 2 * (s + n) / (s * s + n * s + 2)


def solve_numeric(n):
    from functools import partial

    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.signal import ss2tf

    s = sp.Symbol("s")
    b, a = ss2tf([[-n, 2], [-1, 0]], [[0], [1]], [[0, 2]], [[0]])
    assert close(b[0, 0], 0)
    return (
        sp.Poly.from_list([round(x) for x in b[0]], s).as_expr()
        / sp.Poly.from_list([round(x) for x in a], s).as_expr()
    )
