"""Constant term of physical parabolic tracking error (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Constant term of physical parabolic tracking error",
    family="prefilter-parabolic-bias", axis_a="A3", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"r-y": "physical tracking error"}


def render(seed):
    rng = Random(seed)
    a, b = rng.sample(range(2, 8), 2)
    gain = b*b
    amplitude = a*a*gain
    return (
        rf"A zero-initial-state servo has $F(s)={a}/(s+{a})$ and "
        rf"$L(s)={gain}(1+s)/s^2$. Its signals satisfy $Y=L(FR-Y)$ "
        rf"in the Laplace domain. Starting at $t=0$, apply $r(t)={amplitude}t^2$. "
        "The physical tracking error $r-y$ has the asymptote "
        r"$m t+b+o(1)$ as $t\to\infty$. Give the signed intercept $b$ as one integer.",
        (a, gain, amplitude)
    )


def solve_symbolic(params):
    from fractions import Fraction

    a, gain, amplitude = params
    assert a > 0 and gain > 0 and gain != a*a
    # 1-F*T = s/a + (1/gain-1/a^2)*s^2 + O(s^3); R=2*amplitude/s^3.
    return 2*amplitude*(Fraction(1, gain)-Fraction(1, a*a))


def solve_numeric(params):
    import mpmath as mp
    from verify._lib.answer import numbers_match

    a, gain, amplitude = params

    def intercept(weight):
        # States [1,t,r,filtered r,z1,z2]. L maps (filtered r-y) to
        # y=gain*(z1+z2) through a chain of two integrators.
        mat = mp.zeros(6)
        mat[1, 0] = 1
        mat[2, 1] = 2*weight
        mat[3, 2], mat[3, 3] = a, -a
        mat[4, 5] = 1
        mat[5, 3], mat[5, 4], mat[5, 5] = 1, -gain, -gain

        def error(t):
            state = mp.expm(t*mat)[:, 0]
            return state[2]-gain*(state[4]+state[5])
        with mp.workdps(35):
            return float(2*error(48)-error(96))

    value = intercept(amplitude)
    assert numbers_match(value, round(value), rtol=0, atol=2e-6)
    assert not numbers_match(value, intercept(amplitude/2), rtol=0, atol=1e-6)
    return round(value)
