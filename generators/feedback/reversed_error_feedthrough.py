"""Count stable gain settings with explicit polarity per config/conventions.md."""

from random import Random

import sympy as sp

META = dict(
    target_section="q3",
    topic="Internal stability of feedback with direct feedthrough",
    family="reversed-error-feedthrough-gain-count",
    axis_a="A2",
    axis_b="B1",
    axis_c="C2",
    axis_d="D1",
)
CONVENTIONS = {"e=y-r": "measured output minus reference", "u=Ke": "controller polarity"}


def render(seed):
    rng = Random(seed)
    m = 2 * rng.randint(2, 9)
    a = rng.choice([m, m + 1, 2 * m])
    question = (
        rf"A continuous-time plant obeys $\dot x=-{a}x+u$ and $y=x+u/{m}$. "
        rf"The controller uses $e=y-r$, $u=Ke$, and $r=0$. Its dial offers "
        rf"every integer gain from $0$ through ${2 * m}$ inclusive. "
        "A setting is admissible if each initial state determines a unique instantaneous "
        "control input and every initial state decays to zero. How many dial settings "
        "are admissible? Give one integer."
    )
    return question, (a, m)


def solve_symbolic(params):
    a, m = params
    # Below the singularity, stability requires K < am/(a+m).
    # Above it the feedback contribution to the pole is negative.
    return sp.ceiling(sp.Rational(a * m, a + m)) + m


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    a, m = params
    count = 0
    for gain in range(2 * m + 1):
        # For x=1, solve the two sensor/controller equations for (y,u).
        matrix = [[m, -1], [-gain, 1]]
        if np.linalg.matrix_rank(matrix) < 2:
            continue
        _, control = np.linalg.solve(matrix, [m, 0])
        marginal = numbers_match(control, a, rtol=0, atol=1e-9)
        count += int(control < a and not marginal)
    return count
