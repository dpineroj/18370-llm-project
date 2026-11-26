"""Causal response to an impulse derivative. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Causal response to an impulse derivative",
    "family": "impulse-derivative",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {
    "exact expression": "Return the ordinary waveform as a function of normalized time.",
    "initial rest": "The state is zero before the distributional input.",
    "Dirac impulse": "Derivative is with respect to normalized time.",
    "strictly positive time": "Only the ordinary post-impulse waveform is requested.",
}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"In normalized continuous time a causal system at initial rest for $t<0$ obeys "
        f"$y''+{2 * n}y'+{n * n}y=\\delta'(t)$, where the right side is the derivative of "
        "the unit Dirac impulse. Derive the response at strictly positive time. "
        "Give the exact expression for $y(t)$ for $t>0$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    # Differentiating the causal impulse response adds no delta since its value at zero is zero.
    return sp.factor(sp.diff(t * sp.exp(-n * t), t))


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    # Distributional jump matching gives y(0+)=1 and y'(0+)=-2n.
    matrix = np.array([[0, 1], [-n * n, -2 * n]])
    initial = np.array([1, -2 * n])
    # A double pole gives the basis exp(p*t), t*exp(p*t).
    pole = int(np.trace(matrix)) // 2
    assert np.linalg.matrix_rank(matrix - pole * np.eye(2)) == 1
    times = np.array([0.0, 0.5 / n])
    samples = np.array([(expm(matrix * t) @ initial)[0] for t in times])
    a, b = np.linalg.solve(np.column_stack((np.ones(2), times)), samples * np.exp(-pole * times))
    # a=y(0+) and b=y'(0+)-p*a are integral for this parameter family.
    assert all(numbers_match(c, round(c), atol=1e-9, rtol=0) for c in (a, b))
    t = sp.Symbol("t", positive=True)
    return (round(a) + round(b) * t) * sp.exp(pole * t)
