"""Prediction with a delayed copy of measurement noise (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Prediction with a delayed copy of measurement noise",
    family="delayed-noise-innovation", axis_a="A9", axis_b="B1",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"through index $k-2$": "prediction timing"}


def render(seed):
    rng = Random(seed)
    a = rng.randint(2, 6)
    b = rng.randint(a+1, a+6)
    return (
        rf"A sampled disturbance is $y[k]=w[k]+{a+b}w[k-1]+{a*b}w[k-2]$, "
        r"where the $w[k]$ are independent, zero-mean, unit-variance random "
        r"variables for all integer $k$. Before seeing $y[k-1]$ or $y[k]$, "
        r"predict $y[k]$ using the telemetry available through index $k-2$. "
        "Only the output is observed. What is the infimum of the mean squared "
        "prediction error over finite linear combinations of available outputs? "
        "Give one integer.", (a, b)
    )


def solve_symbolic(params):
    a, b = params
    assert 1 < a < b
    # Reflect both zeros: (a+z^-1)(b+z^-1) has identical power spectrum,
    # and its stable causal inverse recovers past white innovations.
    # Innovations at k and k-1 are both outside the telemetry window.
    return (a*b)**2+(a+b)**2


def solve_numeric(params):
    from scipy.linalg import solve_toeplitz
    import numpy as np
    from verify._lib.answer import numbers_match

    a, b = params

    def residual(last, n):
        h = np.array([1., a+b, last])
        cov = np.correlate(h, h, mode="full")[2:]
        row = np.pad(cov, (0, n-3))
        target = np.r_[row[2:], 0., 0.]
        coefficients = solve_toeplitz(row, target)
        return row[0]-target@coefficients

    value = residual(a*b, 80)
    assert numbers_match(value, residual(a*b, 120), rtol=0, atol=1e-10)
    assert not numbers_match(value, residual(a*b+1, 80), rtol=1e-8, atol=1e-8)
    return value
