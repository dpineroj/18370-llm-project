"""Initial motion of an upper complex pole. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Initial motion of an upper complex pole",
    "family": "departure-quadrant",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "Use 1+L=0.",
    "positive gain": "Right derivative at zero gain.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized unity negative feedback loop has "
        f"$L(s)=K/[(s+{n + 2})((s+{n})^2+1)]$. As positive gain increases from zero, "
        f"does the pole initially at $-{n}+j$ move toward larger real part? Answer "
        f"true or false.",
        n,
    )


def solve_symbolic(n):
    p = complex(-n, 1)
    derivative = -1 / (2 * (p + n) * (p + n + 2))
    return derivative.real > 0


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    den = np.polymul([1, n + 2], [1, 2 * n, n * n + 1])
    den = den.astype(float)
    den[-1] += 1e-4
    p = np.roots(den)
    upper = p[np.argmax(p.imag)]
    assert numbers_match(upper.imag, 1, rtol=0, atol=0.001)
    return bool(upper.real > -n)
