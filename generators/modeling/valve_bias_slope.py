"""Small-signal loop gain at a valve. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Small-signal loop gain at a valve",
    "family": "valve-bias-slope",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"small-signal": "Use the derivative at the specified equilibrium."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A tank servo in normalized units has inlet flow $u^2$, outlet flow $h$, "
        f"and level dynamics $\\dot h=u^2-h$. At equilibrium $u={n}$ a "
        "small-signal controller commands $\\delta u=-2\\delta h$. Give the signed "
        "coefficient multiplying $\\delta h$ in the linearized closed-loop level "
        "equation as one integer.",
        n,
    )


def solve_symbolic(n):
    return -4 * n - 1


def solve_numeric(n):
    from functools import partial

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    def rate(e):
        return (n - 2 * e) ** 2 - (n * n + e)

    h = 0.01
    gain = (rate(h) - rate(-h)) / (2 * h)
    assert close(gain, round(gain))
    return round(gain)
