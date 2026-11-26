"""Lead zero for a specified peak-phase frequency. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Lead zero for a specified peak-phase frequency",
    "family": "lead-peak",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "phase lead": "Continuous phase measured relative to DC.",
    "rad/s": "Positive angular frequency.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 0 < n < 4 * n
    return (
        f"A lead network has $C(s)=(s+z)/(s+{4 * n})$ with $0<z<{4 * n}$ in inverse "
        f"seconds. Choose $z$ so that the phase lead relative to DC is greatest at "
        f"{2 * n} rad/s. Give the exact positive zero parameter $z$ in inverse seconds.",
        n,
    )


def solve_symbolic(n):
    # Differentiate atan(w/z)-atan(w/p): at its unique interior maximum w**2=pz.
    return (2 * n) ** 2 // (4 * n)


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    # A common phase at frequencies w/r and w*r brackets the peak symmetrically on a log scale.
    w = 2 * n
    p = 4 * n

    def tangent(v, z):
        value = (1j * v + z) / (1j * v + p)
        return value.imag / value.real

    z = brentq(lambda z: tangent(w / 2, z) - tangent(2 * w, z), 0.01, p - 0.01)
    assert numbers_match(tangent(w / 2, z), tangent(2 * w, z), atol=1e-10, rtol=0)
    return z
