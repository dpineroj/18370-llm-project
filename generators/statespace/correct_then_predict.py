"""Observer gain for correction before prediction. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Observer gain for correction before prediction",
    "family": "correct-then-predict",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {
    "before prediction": "Correct the current estimate, then propagate it.",
    "noiseless": "The current sensor reports the specified fraction of state.",
    "every prior error": "One-step deadbeat for arbitrary estimation errors.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 1
    return (
        f"A noiseless scalar plant multiplies its dimensionless state by {n + 1} each tick "
        f"and reports the current state divided by {n}. An observer makes its correction "
        "before prediction: it adds gain $g$ times the current measurement minus its "
        "predicted measurement (the entire innovation is multiplied by $g$) to the "
        f"current prior estimate, then multiplies the corrected estimate by {n + 1}. "
        "Choose the gain that makes the next prior estimate exact for every prior error. "
        "Give the exact integer $g$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    g = sp.Symbol("g")
    error = (n + 1) * (1 - g / sp.Integer(n))
    return sp.solve(error, g)[0]


def solve_numeric(n):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    def next_error(g, state, prior):
        corrected = prior + g * (state / n - prior / n)
        return (n + 1) * state - (n + 1) * corrected

    g = brentq(lambda v: next_error(v, 3.0, -2.0), 0, 2 * n)
    assert numbers_match(next_error(g, -4.0, 7.0), 0, rtol=0, atol=1e-10)
    return g
