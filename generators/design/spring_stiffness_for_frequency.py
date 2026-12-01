"""Spring stiffness that gives an undamped mass-spring system a required natural frequency.

Conventions: config/conventions.md.

Undamped m x'' + k x = 0 oscillates at w_n = sqrt(k/m) rad/s, i.e. f = w_n/(2 pi) Hz. The
specification is given in hertz, so k = m (2 pi f)^2 (exact, with pi).
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Natural frequency specification",
    "family": "spring-stiffness-for-frequency",
    "axis_a": "A1",
    "axis_b": "B5",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"hertz": "hertz"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    m = Fraction(rng.choice(["0.2", "0.5", "1", "2", "4"]))
    f = Fraction(rng.choice(["0.5", "1", "2", "5", "10"]))
    prompt = (
        f"A mass of {format(float(m), 'g')} kg rests on a frictionless surface and is attached to "
        "a wall by a linear spring. Choose the spring stiffness $k$ (in N/m) so that the free, "
        f"undamped oscillation has frequency {format(float(f), 'g')} hertz (cycles per second). "
        "Give $k$ exactly, in terms of $\\pi$ if needed."
    )
    return prompt, (str(m), str(f))


def solve_symbolic(params):
    import sympy as sp

    m, f = (sp.Rational(x) for x in params)
    k = sp.Symbol("k", positive=True)
    return sp.solve(sp.Eq(sp.sqrt(k / m) / (2 * sp.pi), f), k)[0]


def solve_numeric(params):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    m, f = (float(Fraction(x)) for x in params)
    k = m * (2 * np.pi * f) ** 2
    # Independent check: eigenvalue of the state matrix gives the oscillation frequency.
    ev = np.linalg.eigvals(np.array([[0.0, 1.0], [-k / m, 0.0]]))
    assert numbers_match(float(np.max(ev.imag)) / (2 * np.pi), f, rtol=1e-12, atol=0)
    return sp.Rational(params[0]) * (2 * sp.pi * sp.Rational(params[1])) ** 2
