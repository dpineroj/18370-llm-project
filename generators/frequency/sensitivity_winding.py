"""Discrete-time Nyquist winding. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q3",
    topic="Discrete-time Nyquist winding",
    family="sensitivity-winding-around-one",
    axis_a="A6",
    axis_b="B1",
    axis_c="C3",
    axis_d="D1",
)
CONVENTIONS = {
    "unity negative feedback": "S=1/(1+L)",
    "counterclockwise": "positive winding and positive contour traversal",
    "about the point": "winding of S?1",
    "$L(z)=": "The displayed double pole and numerator specify the entire discrete loop.",
    "$S(z)=": "Sensitivity is the reciprocal of 1+L.",
    "$2\\pi$": "One full unit-circle traversal.",
}


def render(seed):
    # K=2a eliminates the linear term in the closed-loop characteristic polynomial.
    a = 2 if seed == 0 else Random(seed).randint(2, 6)
    assert a > 1 and a * (a - 1) > 1
    return (
        f"A discrete-time unity negative feedback loop has $L(z)={2 * a}(z-1/2)/(z-{a})^2$ "
        "and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\\theta}$ once "
        "counterclockwise as $\\theta$ increases from zero to $2\\pi$. What is the "
        "signed winding number of the curve $S(z)$ about the point $+1$ in the "
        "complex plane? Count counterclockwise turns positively. Give one integer.",
        a,
    )


def solve_symbolic(params):
    a = params
    # S-1 = -2a(z-1/2)/(z^2+a^2-a), with no cancellations.
    assert a * (a - 1) > 1
    zeros_inside = int(abs(0.5) < 1)
    poles_inside = 2 * int(a * (a - 1) < 1)
    return zeros_inside - poles_inside


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z = np.exp(1j * np.linspace(0, 2 * np.pi, 1025))
    loop = 2 * params * (z - 0.5) / (z - params) ** 2
    relative = 1 / (1 + loop) - 1
    angles = np.angle(relative[1:] / relative[:-1])
    assert min(abs(relative)) > 1e-4 and max(abs(angles)) < 0.1
    turns = sum(angles) / (2 * np.pi)
    assert numbers_match(turns, round(turns), rtol=0, atol=1e-11)
    return round(turns)
