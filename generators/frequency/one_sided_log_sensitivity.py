"""One-sided logarithmic sensitivity integral (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="One-sided logarithmic sensitivity integral",
    family="one-sided-log-sensitivity", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"natural logarithm": "integrand normalization"}


def render(seed):
    rng = Random(seed)
    p, a, b = rng.sample(range(2, 10), 3)
    c = a+b+p+rng.randint(1, 5)
    slope = a+b+p-c
    return (
        rf"A unity negative-feedback loop has $L(s)=({a*b+p*c}{slope:+d}s)"
        rf"/[(s-{p})(s+{c})]$. Set $S(s)=1/(1+L(s))$. "
        r"Using the natural logarithm and angular frequency, evaluate "
        r"$(2/\pi)\int_0^\infty \ln|S(j\omega)|\,d\omega$. Give one integer.",
        (p, c, a*b+p*c, slope)
    )


def solve_symbolic(params):
    import sympy as sp

    p, c, constant, slope = params
    s = sp.Symbol("s")
    denominator = (s-p)*(s+c)+constant+slope*s
    roots = sp.roots(denominator, s)
    assert sum(roots.values()) == 2 and all(root < 0 for root in roots)
    # Integrating log ratios of first-order factors gives differences of
    # absolute real parts; reflection of the unstable zero preserves magnitude.
    return p+c-sum(abs(root)*m for root, m in roots.items())


def solve_numeric(params):
    from math import log1p, pi
    from scipy.integrate import quad
    from verify._lib.answer import numbers_match

    p, c, constant, slope = params

    def integral(linear):
        def log_magnitude(w):
            s = 1j*w
            loop = (constant+linear*s)/((s-p)*(s+c))
            return -0.5*log1p(2*loop.real+abs(loop)**2)
        value, error = quad(log_magnitude, 0, float("inf"), epsabs=1e-10)
        assert error < 1e-6
        return 2*value/pi

    value = integral(slope)
    assert not numbers_match(value, integral(slope+1), rtol=0, atol=1e-7)
    return value
