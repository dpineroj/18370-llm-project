"""Residue of a real mode. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Residue of a real mode",
    "family": "residue-extraction",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "initial rest": "Use the zero-state impulse response.",
    "unit impulse": "Input impulse has unit area.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"At initial rest a continuous-time plant has "
        f"$G(s)=(s+{n + 3})/[(s+{n})(s+{n + 2})]$ in normalized units. For a unit "
        f"impulse, what coefficient multiplies $e^{{-{n}t}}$ in the output for $t>0$? "
        f"Give the exact signed coefficient.",
        n,
    )


def solve_symbolic(n):
    from fractions import Fraction

    return Fraction(3, 2)


def solve_numeric(n):
    import numpy as np
    from scipy.signal import residue

    from verify._lib.answer import numbers_match

    r, p, _ = residue([1, n + 3], [1, 2 * n + 2, n * (n + 2)])
    i = np.argmin(abs(p + n))
    assert numbers_match(p[i], -n, rtol=0, atol=1e-10)
    return r[i]
