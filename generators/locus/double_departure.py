"""Local directions at a repeated starting pole. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Local directions at a repeated starting pole",
    "family": "double-departure",
    "axis_a": "A5",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"positive gain": "Gain increases from zero."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A normalized unity negative feedback loop has "
        f"$L(s)=K/[(s+{n})^2(s+{n + 2})]$. True or false: at the double pole "
        f"$s=-{n}$, both positive gain root-locus branches have vertical "
        "tangents as they leave at $K=0$. Answer true or false.",
        n,
    )


def solve_symbolic(n):
    # With local offset w, w^2 tends to -K/2, giving purely imaginary leading directions.
    return (-(n + 2 - n)) < 0


def solve_numeric(n):
    from functools import partial

    import numpy as np

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    h = 1e-8
    roots = np.roots([1, 2, 0, h])
    near = sorted(roots, key=abs)[:2]
    assert close(abs(near[0]), np.sqrt(h / 2))
    return bool(all(abs(z.real) < 1e-3 * abs(z.imag) for z in near))
