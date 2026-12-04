"""Peak sensitivity at an interior frequency (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Peak sensitivity at an interior frequency",
    family="sensitivity-margin-inversion", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"S=1/(1+L)": "feedback polarity"}


def render(seed):
    rng = Random(seed)
    n, d, c = rng.randint(3, 9), rng.randint(2, 5), rng.randint(5, 30)
    b, g = n*d, (n-1)*d
    return (
        rf"A unity negative-feedback loop has $L(s)=-{g}s/(s^2+{b}s+{c})$ "
        r"and $S=1/(1+L)$. Define the stability margin as "
        r"$m=\inf_{\omega\geq 0}|1+L(j\omega)|$. "
        "What is the exact value of $1/m^2$? Give one integer.", (b, g, c)
    )


def solve_symbolic(params):
    from fractions import Fraction

    b, g, c = params
    assert b > g > 0 and c > 0
    # |S|^2=(v+b^2)/(v+(b-g)^2), v=(c/w-w)^2 >= 0.
    # It decreases in v and v=0 is attained.
    return Fraction(b, b-g)**2


def solve_numeric(params):
    from scipy.optimize import minimize_scalar
    from verify._lib.answer import numbers_match

    b, g, c = params

    def peak(gain):
        def distance(w):
            s = 1j*w
            return abs(1-gain*s/(s*s+b*s+c))
        fit = minimize_scalar(distance, bounds=(0, 2*c), method="bounded",
                              options={"xatol": 1e-12})
        assert fit.success and 0 < fit.fun < 1
        return fit.fun**-2

    result = peak(g)
    assert not numbers_match(result, peak(g-1), rtol=1e-8, atol=1e-9)
    return result
