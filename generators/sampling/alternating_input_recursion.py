"""Sample value of a second-order difference equation with initial conditions and input (-1)^k.

Conventions: config/conventions.md (discrete time; y[k] defined for k >= -2 with the stated
initial values; u[k] = 0 for k < 0).

y[k] = a1 y[k-1] + a2 y[k-2] + b1 u[k-1] + b2 u[k-2] for k >= 0, y[-1], y[-2] given (nonzero,
opposite signs), u[k] = (-1)^k for k >= 0. The answer y[5] accumulates many sign alternations.

Slip guards applied in render(seed): a1, a2 or b2 negative; the answer differs by more than
5 percent from the slips (input taken as a unit step, initial conditions ignored, u[k-1] read
as u[k]); the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Difference equations with initial conditions",
    "family": "alternating-input-recursion",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
    "sig_figs": 4,
}
CONVENTIONS = {
    "$u[k]=0$ for $k<0$": "$u[k]=0$ for $k<0$",
    "4 significant figures": "4 significant figures",
}

TARGET = 5


def _dec(x):
    return format(float(Fraction(x)), "g")


def _signed(x, first=False):
    x = Fraction(x)
    text = _dec(abs(x))
    if first:
        return text if x >= 0 else "-" + text
    return f"+{text}" if x >= 0 else f"-{text}"


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _run(a1, a2, b1, b2, ym1, ym2, inp=None, shift=1, ics=True):
    def u(k):
        if k < 0:
            return Fraction(0)
        return Fraction((-1) ** k) if inp is None else Fraction(1)

    y = {-1: ym1 if ics else 0, -2: ym2 if ics else 0}
    for k in range(TARGET + 1):
        y[k] = a1 * y[k - 1] + a2 * y[k - 2] + b1 * u(k - shift) + b2 * u(k - shift - 1)
    return y[TARGET]


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a1 = Fraction(rng.choice(["0.5", "-0.5", "0.3", "-0.4", "0.8"]))
        a2 = Fraction(rng.choice(["-0.2", "0.3", "-0.5", "0.4"]))
        b1 = Fraction(rng.choice(["1", "2", "-1"]))
        b2 = Fraction(rng.choice(["-0.5", "1.5", "-2", "0.5"]))
        ym1 = Fraction(rng.choice(["1", "2", "-1", "3"]))
        ym2 = Fraction(rng.choice(["-1", "-2", "1", "0.5"]))
        if ym1 * ym2 >= 0 or not (a1 < 0 or a2 < 0 or b2 < 0):
            continue
        y = _run(a1, a2, b1, b2, ym1, ym2)
        slips = [_run(a1, a2, b1, b2, ym1, ym2, inp="step"),
                 _run(a1, a2, b1, b2, ym1, ym2, ics=False),
                 _run(a1, a2, b1, b2, ym1, ym2, shift=0)]
        if y == 0 or any(abs(s - y) < 0.05 * abs(y) for s in slips):
            continue
        if not _rounding_safe(float(y)):
            continue
        break
    prompt = (
        "A discrete-time system obeys the difference equation\n"
        "$$\n"
        f"y[k]={_signed(a1, True)}\\,y[k-1]{_signed(a2)}\\,y[k-2]{_signed(b1)}\\,u[k-1]"
        f"{_signed(b2)}\\,u[k-2],\\qquad k\\geq 0\n"
        "$$\n"
        f"with initial values $y[-1]={_dec(ym1)}$ and $y[-2]={_dec(ym2)}$. The input is "
        "$u[k]=(-1)^{k}$ for $k\\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a "
        "single number to 4 significant figures."
    )
    return prompt, tuple(str(v) for v in (a1, a2, b1, b2, ym1, ym2))


def solve_symbolic(params):
    import sympy as sp

    a1, a2, b1, b2, ym1, ym2 = (sp.Rational(v) for v in params)
    # Closed form via the one-sided z-transform with initial conditions.
    z, k = sp.symbols("z k")
    big_u = z / (z + 1)
    big_y = (b1 * big_u / z + b2 * big_u / z**2 + a1 * ym1 + a2 * (ym2 + ym1 / z)) / (
        1 - a1 / z - a2 / z**2)
    series = sp.series(big_y.subs(z, 1 / k), k, 0, TARGET + 1).removeO()
    return sp.nsimplify(series.coeff(k, TARGET))


def solve_numeric(params):
    import numpy as np
    from scipy.signal import lfilter, lfiltic

    from verify._lib.answer import numbers_match

    a1, a2, b1, b2, ym1, ym2 = (float(Fraction(v)) for v in params)
    # Independent route: SciPy's direct-form filter with initial conditions from lfiltic.
    b = [0.0, b1, b2]
    a = [1.0, -a1, -a2]
    u = np.array([(-1.0) ** k for k in range(TARGET + 1)])
    zi = lfiltic(b, a, y=[ym1, ym2], x=[0.0, 0.0])
    y, _ = lfilter(b, a, u, zi=zi)
    direct = a1 * y[TARGET - 1] + a2 * y[TARGET - 2] + b1 * u[TARGET - 1] + b2 * u[TARGET - 2]
    assert numbers_match(direct, y[TARGET], rtol=1e-12, atol=1e-12)
    return float(y[TARGET])
