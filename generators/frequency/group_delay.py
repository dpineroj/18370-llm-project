"""Group delay from an unwrapped phase slope. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Group delay from an unwrapped phase slope",
    "family": "group-delay",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "unwrapped phase": "Radians on a continuous branch.",
    "group delay": "Negative local phase derivative.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A stable filter has nonzero magnitude near 4 rad/s. Its unwrapped phase "
        f"decreases locally at {n} radians per rad/s. Give the group delay at that "
        f"frequency, defined as minus the phase derivative with respect to angular "
        f"frequency, exactly in seconds.",
        n,
    )


def solve_symbolic(n):
    return n


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    # Measure the phase slope of a unit phasor with the specified local phase law.
    h = 1e-4
    ratio = np.exp(-1j * n * h) / np.exp(1j * n * h)
    lag = -np.angle(ratio) / (2 * h)
    assert numbers_match(abs(ratio), 1, rtol=0, atol=1e-12)
    return lag
