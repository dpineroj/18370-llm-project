"""Unwrapped phase of a signed return ratio (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Unwrapped phase of a signed return ratio",
    family="signed-bode-feedback-phase", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"starts at": "phase branch"}


def render(seed):
    rng = Random(seed)
    a, m = rng.randint(2, 9), rng.randint(2, 5)
    return (
        rf"A positive-feedback amplifier has characteristic equation $1-G(s)=0$ "
        rf"with $G(s)=-2((1-s/{a})/(1+s/{a}))^{m}/(1+s/{a})^2$. "
        r"Write the same equation as $1+L(s)=0$ with $L=-G$. "
        r"The phase of $L(j\omega)$ starts at zero degrees at DC and is "
        "continued continuously as frequency increases. Give its signed phase "
        "in degrees at the positive unity-magnitude crossover as one integer.", (a, m)
    )


def solve_symbolic(params):
    a, m = params
    assert a > 0 and m >= 2
    # |L|=2/(1+(w/a)^2); at w=a each all-pass factor contributes -90 degrees.
    return -90*(m+1)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq
    from verify._lib.answer import numbers_match

    a, m = params

    def phase(order):
        def loop(w):
            v = 1j*w/a
            return 2*((1-v)/(1+v))**order/(1+v)**2
        wc = brentq(lambda w: abs(loop(w))-1, 0, 3*a)
        samples = loop(np.linspace(0, wc, 257))
        return np.rad2deg(np.unwrap(np.angle(samples))[-1])

    result = phase(m)
    assert not numbers_match(result, phase(m+1), rtol=0, atol=1e-7)
    return result
