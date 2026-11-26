"""Bumpless switching with weighted proportional action. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Bumpless switching with weighted proportional action",
    "family": "bumpless-preload",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"before integration": "Evaluate output using the preloaded accumulator first."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A sampled PI servo transfers from manual output {3 * n} V to automatic mode. "
        f"In normalized signal units the first automatic command before integration "
        f"is $u=2(r/2-y)+I$, in volts. The reference and measurement are both {n}. "
        f"Choose the stored integral contribution so that the switch produces no "
        f"command jump. Give $I$ in volts as one integer.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    return 3 * n - 2 * (sp.Rational(n, 2) - n)


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def jump(preload):
        return 2 * (n / 2 - n) + preload - 3 * n

    root = brentq(jump, -10 * n, 10 * n)
    assert numbers_match(root, round(root), rtol=0, atol=1e-10)
    return round(root)
