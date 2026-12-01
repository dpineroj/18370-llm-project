"""Small-signal DC gain of a cubic-damping system with a quadratic output map.

Conventions: config/conventions.md (linearization about an equilibrium; small-signal DC gain
of the linearized model from delta u to delta y).

System: x' = -x^3 - b x + c u, y = x^2, operating input u0. The equilibrium x0 is the unique
real root of x^3 + b x - c u0 = 0 (b > 0), and the gain is 2 x0 c / (3 x0^2 + b).

Slip guards applied in render(seed): x0 is irrational; the gain differs by more than 5 percent
from the slips c/(3 x0^2 + b) (forgetting the output map) and 2 x0 c / (x0^2 + b) (forgetting
the factor 3); the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Linearization about an operating point",
    "family": "cubic-drag-output-gain",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
    "sig_figs": 4,
}
CONVENTIONS = {
    "small-signal DC gain": "small-signal DC gain",
    "4 significant figures": "4 significant figures",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _equilibrium(b, c, u0):
    import numpy as np

    roots = np.roots([1.0, 0.0, b, -c * u0])
    real = [r.real for r in roots if abs(r.imag) < 1e-9]
    assert len(real) == 1
    return real[0]


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        b = Fraction(rng.choice(["0.5", "1", "1.5", "2", "3"]))
        c = Fraction(rng.choice(["1", "2", "3", "4", "5"]))
        u0 = Fraction(rng.choice(["1", "1.5", "2", "2.5", "3", "4"]))
        x0 = _equilibrium(float(b), float(c), float(u0))
        if abs(x0 - round(x0)) < 1e-9 or abs(x0 * 2 - round(x0 * 2)) < 1e-9:
            continue
        fb, fc = float(b), float(c)
        gain = 2 * x0 * fc / (3 * x0 * x0 + fb)
        slips = [fc / (3 * x0 * x0 + fb), 2 * x0 * fc / (x0 * x0 + fb)]
        if any(abs(s - gain) < 0.05 * gain for s in slips):
            continue
        if _rounding_safe(gain):
            break
    prompt = (
        "A first-order system with cubic damping has state $x$, input $u$ and output $y$:\n"
        "$$\n"
        f"\\dot x=-x^{{3}}-{_dec(b)}x+{_dec(c)}u,\\qquad y=x^{{2}}\n"
        "$$\n"
        f"It operates at the equilibrium produced by the constant input $u_0={_dec(u0)}$. "
        "Linearize the system about this equilibrium and find the small-signal DC gain "
        "$\\delta y/\\delta u$ of the linearized model (the steady-state change in $y$ per "
        "unit small constant change in $u$). Give it as a single number to 4 significant "
        "figures."
    )
    return prompt, tuple(str(x) for x in (b, c, u0))


def solve_symbolic(params):
    import sympy as sp

    b, c, u0 = (sp.Rational(x) for x in params)
    x, u = sp.symbols("x u", real=True)
    f = -(x**3) - b * x + c * u
    roots = sp.real_roots(sp.Poly(f.subs(u, u0), x))
    assert len(roots) == 1
    x0 = roots[0]
    a_lin = sp.diff(f, x).subs(x, x0)
    b_lin = sp.diff(f, u)
    c_lin = sp.diff(x**2, x).subs(x, x0)
    return sp.N(-c_lin * b_lin / a_lin, 40)


def solve_numeric(params):
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    b, c, u0 = (float(Fraction(x)) for x in params)

    def f(x, u):
        return -(x**3) - b * x + c * u

    # Independent route: bracketed equilibrium plus complex-step derivatives.
    x0 = brentq(lambda x: f(x, u0), -100.0, 100.0, xtol=1e-15, rtol=1e-15)
    h = 1e-30
    fx = (f(complex(x0, h), u0)).imag / h
    fu = (f(x0, complex(u0, h))).imag / h
    dy_dx = ((complex(x0, h)) ** 2).imag / h
    gain = dy_dx * (-fu / fx)
    assert numbers_match(f(x0, u0), 0.0, rtol=0, atol=1e-12)
    return gain
