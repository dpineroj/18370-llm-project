"""One modal coefficient of the step response of a negative-gain system with an RHP zero.

Conventions: config/conventions.md (zero initial conditions; unit step input; the step
response is written as y(t) = c0 + c1 e^{-p1 t} + c2 e^{-p2 t} + c3 e^{-p3 t}).

G(s) = K(s - z)/((s + p1)(s + p2)(s + p3)) with K < 0 and z > 0. The coefficient of e^{-p2 t}
is K(-p2 - z)/((-p2)(p1 - p2)(p3 - p2)); each factor carries a sign.

Slip guards applied in render(seed): p1 < p2 < p3 (the asked mode is the middle one, whose
residue has a negative factor p1 - p2); the answer differs by more than 5 percent from the
slips (zero taken as s + z, dropping the 1/s factor's -p2, or using p2 - p1); the answer is at
least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Partial-fraction step response",
    "family": "rhp-zero-step-residue",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "zero initial conditions": "zero initial conditions",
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


def _coef(k, z, p1, p2, p3, zsign=-1, step=True, order=1):
    s = -p2
    value = k * (s + zsign * z) / ((p1 - p2) * order * (p3 - p2))
    return value / s if step else value


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k = -Fraction(rng.choice(["2", "3", "5", "6", "8", "12"]))
        z = Fraction(rng.choice(["1", "2", "3", "0.5", "1.5"]))
        p1, p2, p3 = sorted(Fraction(x) for x in rng.sample(["0.5", "1", "2", "3", "4", "5"], 3))
        c = _coef(k, z, p1, p2, p3)
        slips = [_coef(k, z, p1, p2, p3, zsign=1), _coef(k, z, p1, p2, p3, step=False),
                 _coef(k, z, p1, p2, p3, order=-1)]
        if c == 0 or any(abs(s - c) < 0.05 * abs(c) for s in slips):
            continue
        if c.denominator in (1, 2, 4, 5, 8) or not _rounding_safe(float(c)):
            continue
        break
    prompt = (
        "A system has transfer function\n"
        "$$\n"
        f"G(s)=\\dfrac{{-{_dec(-k)}(s-{_dec(z)})}}{{(s+{_dec(p1)})(s+{_dec(p2)})"
        f"(s+{_dec(p3)})}}\n"
        "$$\n"
        "with time in seconds. Its unit step response from zero initial conditions has the form "
        f"$y(t)=c_{{0}}+c_{{1}}e^{{-{_dec(p1)}t}}+c_{{2}}e^{{-{_dec(p2)}t}}"
        f"+c_{{3}}e^{{-{_dec(p3)}t}}$ "
        "for $t\\geq 0$. Find the coefficient $c_{2}$. Give it as a single number to 4 "
        "significant figures."
    )
    return prompt, tuple(str(v) for v in (k, z, p1, p2, p3))


def solve_symbolic(params):
    import sympy as sp

    k, z, p1, p2, p3 = (sp.Rational(v) for v in params)
    s = sp.Symbol("s")
    y = k * (s - z) / ((s + p1) * (s + p2) * (s + p3) * s)
    return sp.simplify(((s + p2) * y).subs(s, -p2))


def solve_numeric(params):
    import numpy as np
    from scipy.signal import residue

    from verify._lib.answer import numbers_match

    k, z, p1, p2, p3 = (float(Fraction(v)) for v in params)
    # Independent route: numerical partial fractions of G(s)/s.
    num = k * np.array([1.0, -z])
    den = np.poly([0.0, -p1, -p2, -p3])
    r, p, _ = residue(num, den)
    idx = int(np.argmin(np.abs(p + p2)))
    assert numbers_match(float(p[idx].real), -p2, rtol=0, atol=1e-9)
    return float(r[idx].real)
