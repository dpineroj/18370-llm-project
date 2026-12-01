"""Range of the integral gain keeping a PI loop on a two-lag plant stable.

Conventions: config/conventions.md.

P(s) = 1/((s+a)(s+b)), C(s) = k_p + k_i/s, unity negative feedback: closed loop
s^3 + (a+b)s^2 + (ab + k_p)s + k_i. With k_p fixed, stability needs 0 < k_i < (a+b)(ab+k_p).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "PI tuning limits",
    "family": "pi-integral-gain-stability-range",
    "axis_a": "A8",
    "axis_b": "B4",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"unity negative feedback": "unity negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, b = sorted(rng.sample([1, 2, 3, 4, 5], 2))
    kp = rng.choice([1, 2, 3, 5, 6, 10])
    prompt = (
        f"The plant $P(s)=\\dfrac{{1}}{{(s+{a})(s+{b})}}$ is controlled by "
        f"$C(s)={kp}+\\dfrac{{k_{{i}}}}{{s}}$ in unity negative feedback. The closed loop is "
        "stable exactly for $k_{i}$ in an open interval $(k_{1},k_{2})$. Give the exact "
        "ordered pair $(k_{1},k_{2})$."
    )
    return prompt, (a, b, kp)


def solve_symbolic(params):
    import sympy as sp

    a, b, kp = params
    ki = sp.Symbol("k_i", real=True)
    s = sp.Symbol("s")
    c = sp.Poly(sp.expand(s * (s + a) * (s + b) + kp * s + ki), s).all_coeffs()
    region = sp.S.Reals
    for cond in (c[3] > 0, c[1] * c[2] - c[3] > 0):
        region = region.intersect(sp.solve_univariate_inequality(cond, ki, relational=False))
    return (region.start, region.end)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    a, b, kp = params

    def abscissa(ki):
        return float(np.max(np.roots([1.0, a + b, a * b + kp, ki]).real))

    hi = brentq(abscissa, 1e-6, 1e4, xtol=1e-13)
    assert numbers_match(abscissa(1e-9) < 0, True, rtol=0, atol=0)
    assert numbers_match(abscissa(-1e-3) > 0, True, rtol=0, atol=0)
    return (0, hi)
