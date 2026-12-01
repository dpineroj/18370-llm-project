"""PD gains that give a mass-spring-damper prescribed natural frequency and damping.

Conventions: config/conventions.md.

m x'' + c x' + k x = u with u = -k_p x - k_d x' (regulation). Closed loop
m s^2 + (c + k_d) s + (k + k_p): k_p = m wn^2 - k, k_d = 2 zeta wn m - c.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "PD design for a mechanical system",
    "family": "pd-mass-spring-natural-frequency",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"$u=-k_{p}x-k_{d}\\dot x$": "$u=-k_{p}x-k_{d}\\dot x$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        m = Fraction(rng.choice(["0.5", "1", "2", "4"]))
        c = Fraction(rng.choice(["0.5", "1", "2", "3"]))
        k = Fraction(rng.choice(["2", "4", "8", "10"]))
        wn = Fraction(rng.choice(["3", "4", "5", "6"]))
        zeta = Fraction(rng.choice(["0.5", "0.6", "0.7", "0.8"]))
        kp, kd = m * wn * wn - k, 2 * zeta * wn * m - c
        if kp > 0 and kd > 0:
            break
    f = lambda x: format(float(x), "g")  # noqa: E731
    prompt = (
        f"A mass-spring-damper obeys ${f(m)}\\ddot x+{f(c)}\\dot x+{f(k)}x=u$ (SI units, $x$ in "
        "meters, $u$ in newtons). It is regulated by the PD law $u=-k_{p}x-k_{d}\\dot x$. Choose "
        f"$k_{{p}}$ and $k_{{d}}$ so that the closed loop has natural frequency "
        f"$\\omega_{{n}}={f(wn)}$ rad/s and damping ratio $\\zeta={f(zeta)}$. Give the exact "
        "ordered pair $(k_{p},k_{d})$."
    )
    return prompt, tuple(str(x) for x in (m, c, k, wn, zeta))


def solve_symbolic(params):
    import sympy as sp

    m, c, k, wn, zeta = (sp.Rational(x) for x in params)
    s, kp, kd = sp.symbols("s k_p k_d")
    char = sp.expand((m * s**2 + (c + kd) * s + (k + kp)) / m)
    target = s**2 + 2 * zeta * wn * s + wn**2
    sol = sp.solve(sp.Poly(char - target, s).all_coeffs(), [kp, kd], dict=True)[0]
    return (sol[kp], sol[kd])


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    m, c, k, wn, zeta = (float(Fraction(x)) for x in params)
    pole = complex(-zeta * wn, wn * np.sqrt(1 - zeta**2))
    # Independent route: the closed-loop pole must satisfy m p^2 + (c+kd) p + (k+kp) = 0.
    rhs = -(m * pole**2 + c * pole + k)
    mat = np.array([[1.0, pole.real], [0.0, pole.imag]])
    kp, kd = np.linalg.solve(mat, np.array([rhs.real, rhs.imag]))
    roots = np.roots([m, c + kd, k + kp])
    assert any(numbers_match(abs(r - pole), 0.0, rtol=0, atol=1e-9) for r in roots)
    return (float(kp), float(kd))
