"""Feedback sign with a reverse-acting actuator. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Feedback sign with a reverse-acting actuator",
    "family": "sensor-polarity",
    "axis_a": "A1",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"reverse-acting": "An increase in command decreases the controlled variable."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "A reverse-acting valve lowers pressure when its command increases. At "
        "fixed reference, its controller increases the valve command when "
        f"measured pressure rises. The positive pressure sensor gain is {n}. "
        "True or false: this controller action opposes a small upward pressure "
        "perturbation because the valve drives pressure downward. Answer true or "
        "false.",
        n,
    )


def solve_symbolic(n):
    return -n < 0


def solve_numeric(n):
    from functools import partial

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    def change(pressure):
        return -n * pressure

    return bool(change(0.01) < 0 and close(change(0), 0))
