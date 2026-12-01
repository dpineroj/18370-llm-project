"""PD gains placing the closed-loop poles of an unstable plant with negative high-frequency gain.

Conventions: config/conventions.md (unity negative feedback e = r - y; C(s) = k_p + k_d s).

P(s) = g/(s(s - a)) with g < 0 and a > 0. Closed loop: s^2 + (g k_d - a)s + g k_p, so
matching s^2 + 2 sigma s + sigma^2 + w^2 gives k_d = (2 sigma + a)/g and
k_p = (sigma^2 + w^2)/g; both gains are negative.

Slip guards applied in render(seed): the pair obtained with the plant pole sign flipped
(-a instead of a) differs, and the pair obtained with |g| differs, from the answer; both gains
are non-integers.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "PD pole placement for an unstable plant",
    "family": "pd-negative-plant-gain",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "$C(s)=k_p+k_d s$": "$C(s)=k_p+k_d s$",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _gains(g, a, sigma, w):
    return (sigma * sigma + w * w) / g, (2 * sigma + a) / g


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = -Fraction(rng.choice(["2", "3", "4", "6", "8"]))
        a = Fraction(rng.choice(["0.5", "1", "1.5", "2", "3"]))
        sigma = Fraction(rng.choice(["1", "1.5", "2", "2.5", "3"]))
        w = Fraction(rng.choice(["1", "2", "2.5", "3"]))
        kp, kd = _gains(g, a, sigma, w)
        if kp.denominator == 1 or kd.denominator == 1 or (2 * sigma - a) == 0:
            continue
        break
    prompt = (
        f"The plant $P(s)=\\dfrac{{-{_dec(-g)}}}{{s(s-{_dec(a)})}}$ is controlled by a PD "
        "controller $C(s)=k_p+k_d s$ in unity negative feedback, with error $e=r-y$. Choose "
        "the real gains $k_p$ and $k_d$ so that the closed-loop poles are exactly "
        f"$s=-{_dec(sigma)}\\pm j{_dec(w)}$. Give the answer as the exact ordered pair "
        "$(k_p,k_d)$."
    )
    return prompt, tuple(str(v) for v in (g, a, sigma, w))


def solve_symbolic(params):
    import sympy as sp

    g, a, sigma, w = (sp.Rational(v) for v in params)
    s, kp, kd = sp.symbols("s k_p k_d")
    char = sp.expand(s * (s - a) + g * (kp + kd * s))
    target = sp.expand((s + sigma) ** 2 + w**2)
    sol = sp.solve(sp.Poly(char - target, s).all_coeffs(), [kp, kd], dict=True)
    assert len(sol) == 1
    return (sol[0][kp], sol[0][kd])


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    g, a, sigma, w = (float(Fraction(v)) for v in params)
    pole = complex(-sigma, w)
    # Independent route: 1 + P(pole) C(pole) = 0 is linear in (kp, kd).
    rhs = -pole * (pole - a) / g
    mat = np.array([[1.0, pole.real], [0.0, pole.imag]])
    kp, kd = np.linalg.solve(mat, np.array([rhs.real, rhs.imag]))
    roots = np.roots([1.0, g * kd - a, g * kp])
    assert any(numbers_match(abs(r - pole), 0.0, rtol=0, atol=1e-9) for r in roots)
    return (float(kp), float(kd))
