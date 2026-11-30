"""Gain margin of a third-order loop behind an irrelevant process preamble.

Conventions: config/conventions.md. Pilot style D (distractor context first).
"""

META = {
    "target_section": "q3",
    "topic": "Gain margin",
    "family": "distractor-heater-gain-margin",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "gain margin": "1 / |L(j w_pc)| at the phase crossover, as a ratio",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"An industrial oven has a 2 kW heating element, thermocouples with a 0.8 s response "
        r"time and