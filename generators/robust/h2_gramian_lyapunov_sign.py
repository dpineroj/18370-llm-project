"""Impulse energy with correlated state excitation (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Impulse energy with correlated state excitation",
    family="h2-gramian-lyapunov-sign", axis_a="A7", axis_b="B1",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"unit impulse": "input normalization"}


def render(seed):
    rng = Random(seed)
    t, d, k = rng.randint(2, 5), rng.randint(2, 6), rng.randint(2, 7)
    a = t*t
    return (
        rf"A continuous-time system starts at zero and obeys $\dot x_1=-{a}x_1+x_2$, "
        rf"$\dot x_2=-{a}x_2+{2*t}u$, $y=-{a*k}x_1+{d}x_2$. "
        r"Define its squared $\mathcal{H}_2$ norm as the integral of $y(t)^2$ "
        "over positive time after a unit impulse in the scalar input. "
        "Give this squared norm as one integer.", (a, 2*t, d, k)
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, b, d, k = params
    assert a > 0 and b*b == 4*a and d*k > 0
    # AW+WA'+BB'=0, starting with the (2,2) entry.
    w22 = Fraction(b*b, 2*a)
    w12 = w22/(2*a)
    w11 = w12/a
    return (a*k)**2*w11 - 2*a*k*d*w12 + d*d*w22


def solve_numeric(params):
    from math import exp
    from scipy.integrate import quad
    from verify._lib.answer import numbers_match

    a, b, d, k = params

    def energy(coupling):
        # Integrate with tau=a*t; the repeated pole gives a linear envelope.
        value, error = quad(lambda tau: (b*(d+coupling*tau)*exp(-tau))**2/a,
                            0, 60, epsabs=1e-12, epsrel=1e-12)
        assert error < 1e-8
        return value

    result = energy(-k)
    assert not numbers_match(result, energy(k), rtol=1e-8, atol=1e-9)
    return result
