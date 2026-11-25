"""Finite observability of sampled dynamics, following config/conventions.md."""

from random import Random

META = dict(
    axis_a="A7",
    axis_b="B3",
    axis_c="C3",
    axis_d="D2",
    target_section="q3",
    topic="Observability under periodic sampling",
    family="periodic-observability",
)
CONVENTIONS = {"zero input": "autonomous state evolution"}


def render(seed):
    step = Random(seed).randint(2, 13)
    return (
        "A system with zero input advances its two-dimensional real state each tick by "
        "a counterclockwise rotation through $\\pi/4$ radians. A sensor reports only "
        f"the first coordinate at ticks $0,{step},{2 * step},\\ldots$. Can the initial "
        "state be recovered uniquely for every initial condition from this noise-free "
        "sequence? Answer true or false.",
        step,
    )


def solve_symbolic(params):
    # Two samples suffice iff their measurement rows are non-collinear.
    return params % 4 != 0


def solve_numeric(params):
    import numpy as np

    from verify._lib.falsify import find_counterexample

    rot = np.array([[1.0, -1.0], [1.0, 1.0]]) / np.sqrt(2)
    transition = np.linalg.matrix_power(rot, params)
    rows = np.vstack(([1.0, 0.0], transition[0]))
    # The only initially invisible direction is e2. Cayley-Hamilton makes
    # a direction invisible forever iff the first two observations vanish.
    return (
        find_counterexample(lambda x: np.linalg.norm(rows @ x) > 1e-10, [np.array([0.0, 1.0])])
        is None
    )
