"""Stabilizability. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Stabilizability",
    family="common-actuator-stabilizability",
    axis_a="A7",
    axis_b="B3",
    axis_c="C3",
    axis_d="D2",
)
CONVENTIONS = {
    "one real input": "same actuator in both equations",
    "static state feedback": "both states available",
    "every initial state": "internal asymptotic stability",
    "$\\dot x_1=": "First row of the state equation including its input coefficient.",
    "$\\dot x_2=": "Second row of the state equation including its input coefficient.",
    "real gains": "Both state feedback coefficients are free real scalars.",
}


def render(seed):
    rng = Random(seed)
    a, lam = rng.randint(2, 5), rng.choice([-3, -2, 1])
    assert a != lam and lam != 0
    return (
        f"A continuous-time system with one real input $u$ obeys "
        f"$\\dot x_1={a}x_1+u$, $\\dot x_2={a - lam}x_1{lam:+d}x_2+u$. "
        "Can static state feedback $u=-k_1x_1-k_2x_2$ with real gains make the state "
        "converge to zero from every initial state? Answer true or false.",
        (a, lam),
    )


def solve_symbolic(params):
    a, lam = params
    # x2-x1 is autonomous; k1=a+1,k2=0 stabilizes the remaining coordinate.
    return lam < 0


def solve_numeric(params):
    import numpy as np

    from verify._lib.falsify import find_counterexample

    a, lam = params
    matrix = np.array([[a, 0], [a - lam, lam]])
    unstable = [p for p in np.linalg.eigvals(matrix) if p.real >= 0]
    return (
        find_counterexample(
            lambda p: (
                np.linalg.matrix_rank(np.column_stack((p * np.eye(2) - matrix, np.ones(2)))) == 2
            ),
            unstable,
        )
        is None
    )
