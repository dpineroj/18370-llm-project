"""Phase margin at a measured crossover. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase margin at a measured crossover",
    "family": "phase-reserve",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {
    "unique unity-gain": "The supplied crossing is the only one.",
    "unwrapped": "Phase uses the stated continuous branch.",
    "negative feedback": "Critical phase is minus 180 degrees.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    phase = -180 + 10 * n
    assert -180 < phase < 0
    return (
        f"A continuous-time negative feedback loop has a unique unity-gain crossover at "
        f"{2 * n} rad/s. There the unwrapped open-loop phase is {phase} degrees. What additional "
        "phase lag at that crossover would bring the phase to minus 180 degrees? "
        "Give the phase margin as a positive number of degrees.",
        n,
    )


def solve_symbolic(n):
    return 180 + (-180 + 10 * n)


def solve_numeric(n):
    import numpy as np

    from verify._lib.answer import numbers_match

    response = np.exp(1j * np.deg2rad(-180 + 10 * n))
    lag = -np.angle(-1 / response, deg=True)
    assert numbers_match(abs(response * np.exp(-1j * np.deg2rad(lag)) + 1), 0, atol=1e-12, rtol=0)
    return lag
