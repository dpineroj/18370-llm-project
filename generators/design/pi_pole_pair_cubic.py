"""PI gains that place a complex closed-loop pole pair on a type-1 plant (third pole forced).

Conventions: config/conventions.md (unity negative feedback e = r - y; C(s) = k_p + k_i/s).

Closed loop: s^3 + a s^2 + c k_p s + c k_i = (s + alpha)(s^2 + 2 sigma s + sigma^2 + w_d^2)
with alpha = a - 2 sigma forced by the s^2 coefficient, so
k_p = (sigma^2 + w_d^2 + 2 sigma alpha)/c and k_i = alpha (sigma^2 + w_d^2)/c.

Slip guards applied in render(seed): the forced third pole alpha is positive and differs from
sigma; the common slip of ignoring the third pole (k_p = (sigma^2 + w_d^2)/c,
k_i = 0 or matching only a quadratic) gives a different pair; both gains are non-integers.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "PI pole placement with a forced third pole",
    "family": "pi-pole-pair-cubic",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "$C(s)=k_p+k_i/s$": "$C(s)=k_p+k_i/s$",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _gains(a, c, sigma, wd):
    alpha = a - 2 * sigma
    rad = sigma * sigma + wd * wd
    return (rad + 2 * sigma * alpha) / c, alpha * rad / c


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a = Fraction(rng.choice(["5", "6", "7", "8", "9", "10", "12"]))
        c = Fraction(rng.choice(["2", "3", "4", "5", "6"]))
        sigma = Fraction(rng.choice(["1", "1.5", "2", "2.5"]))
        wd = Fraction(rng.choice(["1", "1.5", "2", "3"]))
        alpha = a - 2 * sigma
        kp, ki = _gains(a, c, sigma, wd)
        if alpha <= 0 or alpha == sigma or kp.denominator == 1 or ki.denominator == 1:
            continue
        break
    prompt = (
        f"A plant $P(s)=\\dfrac{{{_dec(c)}}}{{s(s+{_dec(a)})}}$ is controlled by a PI "
        "controller $C(s)=k_p+k_i/s$ in unity negative feedback. Choose $k_p$ and $k_i$ so "
        f"that two of the closed-loop poles are exactly $s=-{_dec(sigma)}\\pm j{_dec(wd)}$. "
        "Give the answer as the exact ordered pair $(k_p,k_i)$."
    )
    return prompt, tuple(str(x) for x in (a, c, sigma, wd))


def solve_symbolic(params):
    import sympy as sp

    a, c, sigma, wd = (sp.Rational(x) for x in params)
    s, kp, ki, alpha = sp.symbols("s k_p k_i alpha")
    char = sp.expand(s * (s + a) * s + c * (kp * s + ki))
    target = sp.expand((s + alpha) * (s**2 + 2 * sigma * s + sigma**2 + wd**2))
    eqs = sp.Poly(char - target, s).all_coeffs()
    sol = sp.solve(eqs, [kp, ki, alpha], dict=True)
    assert len(sol) == 1
    return (sol[0][kp], sol[0][ki])


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, c, sigma, wd = (float(Fraction(x)) for x in params)
    pole = complex(-sigma, wd)
    # Independent route: 1 + P C = 0 at the pole, i.e. pole^2 (pole + a) + c (kp pole + ki) = 0,
    # two real equations that are linear in (kp, ki).
    rhs = -(pole**2) * (pole + a)
    mat = np.array([[c * pole.real, c], [c * pole.imag, 0.0]])
    kp, ki = np.linalg.solve(mat, np.array([rhs.real, rhs.imag]))
    roots = np.roots([1.0, a, c * kp, c * ki])
    assert any(numbers_match(abs(r - pole), 0.0, rtol=0, atol=1e-9) for r in roots)
    assert np.all(roots.real < 0)
    return (float(kp), float(ki))
