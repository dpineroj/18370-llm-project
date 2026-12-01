"""Largest tolerable transport delay of a loop with a zero (exact delay margin).

Conventions: config/conventions.md (unity negative feedback; phase margin measured at the
unique gain crossover; stability means every root of 1 + L(s) = 0 has negative real part).

Anti-shortcut guards applied in render(seed):
- the delay-free loop has exactly one gain crossover and a stable closed loop;
- at the boundary the delay carries tau_max*w_gc = PM in [1.15, 2.35] rad with
  |PM - pi/2| >= 0.25;
- the first-order Pade boundary 2 tan(PM/2)/w_gc misses tau_max by at least 8 percent and
  the second-order Pade boundary misses it by at least 0.2 percent (an 8 percent Pade-2 gap
  is infeasible for PM <= 2.35 rad);
- the answer sits at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Delay margin of a loop with a zero",
    "family": "delay-margin-with-loop-zero",
    "axis_a": "A6",
    "axis_b": "B4",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "every root of $1+L(s)=0$ has negative real part": (
        "every root of $1+L(s)=0$ has negative real part"
    ),
    "4 significant figures": "4 significant figures",
}

GAINS = ["4", "5", "6", "8", "10", "12", "15", "20", "25", "30"]
ZEROS = ["0.5", "0.8", "1", "1.5", "2", "2.5", "3"]
POLES = ["0.5", "1", "1.5", "2", "3", "4", "5", "6", "8", "10"]


def _dec(text):
    return format(float(Fraction(text)), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _crossover_polynomial(k, z, poles):
    """Coefficients (in u = w^2) of |D(jw)|^2 - k^2 |N(jw)|^2."""
    import numpy as np

    den = np.poly1d([1.0])
    for p in poles:
        den *= np.poly1d([1.0, p * p])
    return den - np.poly1d([k * k, k * k * z * z])


def _boundary(k, z, poles):
    import math

    import numpy as np

    roots = _crossover_polynomial(k, z, poles).r
    pos = [r.real for r in roots if abs(r.imag) < 1e-12 and r.real > 0]
    if len(pos) != 1:
        return None
    w = math.sqrt(pos[0])
    pm = math.pi + math.atan(w / z) - sum(math.atan(w / p) for p in poles)
    cl = np.polyadd(np.poly([-p for p in poles]), [k, k * z])
    if not np.all(np.roots(cl).real < -1e-6):
        return None
    return w, pm


def _admissible(k, z, poles):
    import math

    out = _boundary(float(k), float(z), [float(p) for p in poles])
    if out is None:
        return False
    w, pm = out
    if not (1.15 <= pm <= 2.35) or abs(pm - math.pi / 2) < 0.25:
        return False
    tau = pm / w
    tan_half = math.tan(pm / 2)
    tau1 = 2 * tan_half / w
    x2 = (-0.5 + math.sqrt(0.25 + tan_half**2 / 3)) / (tan_half / 6)
    tau2 = x2 / w
    if abs(tau1 / tau - 1) < 0.08 or abs(tau2 / tau - 1) < 0.002:
        return False
    return _rounding_safe(tau)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k = rng.choice(GAINS)
        z = rng.choice(ZEROS)
        poles = sorted(rng.sample(POLES, 3), key=Fraction)
        if z in poles:
            continue
        if _admissible(Fraction(k), Fraction(z), [Fraction(p) for p in poles]):
            break
    den = "".join(f"(s+{_dec(p)})" for p in poles)
    prompt = (
        "A loop transfer function used in unity negative feedback is\n"
        "$$\n"
        f"L(s)=\\dfrac{{{_dec(k)}(s+{_dec(z)})e^{{-\\tau s}}}}{{{den}}}\n"
        "$$\n"
        "where time is in seconds and $\\tau\\geq 0$ is a transport delay in seconds. "
        "The closed loop is called stable when every root of $1+L(s)=0$ has negative real "
        "part; it is stable for $\\tau=0$. Find the supremum $\\tau_{\\max}$ of the delays such "
        "that the closed loop is stable for every $\\tau$ with $0\\leq\\tau<\\tau_{\\max}$. "
        "Give $\\tau_{\\max}$ in seconds as a single number to 4 significant figures."
    )
    return prompt, (k, z, *poles)


def solve_symbolic(params):
    import sympy as sp

    k, z, p1, p2, p3 = (sp.Rational(x) for x in params)
    u = sp.Symbol("u", positive=True)
    # Gain crossover: k^2 (u + z^2) = (u + p1^2)(u + p2^2)(u + p3^2), u = w^2, exact roots.
    crossover = sp.Poly(
        sp.expand((u + p1**2) * (u + p2**2) * (u + p3**2) - k**2 * (u + z**2)), u
    )
    positive = [r for r in sp.real_roots(crossover) if r > 0]
    assert len(positive) == 1
    w = sp.sqrt(positive[0])
    margin = sp.pi + sp.atan(w / z) - sp.atan(w / p1) - sp.atan(w / p2) - sp.atan(w / p3)
    return sp.N(margin / w, 40)


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    k, z, *poles = (float(Fraction(x)) for x in params)

    def rational(w):
        s = 1j * w
        return k * (s + z) / np.prod([s + p for p in poles], axis=0)

    # Independent route: magnitude bracketing on a grid, then unwrapped phase.
    grid = np.linspace(1e-6, 200.0, 2000001)
    mag = np.abs(rational(grid)) - 1
    flips = np.nonzero(np.sign(mag[:-1]) != np.sign(mag[1:]))[0]
    assert len(flips) == 1
    i = int(flips[0])
    wgc = brentq(lambda x: abs(rational(x)) - 1, grid[i], grid[i + 1], xtol=1e-15, rtol=1e-15)
    path = np.append(grid[: i + 1], wgc)
    phase = np.unwrap(np.angle(rational(path)))[-1]
    tau = (np.pi + phase) / wgc
    assert numbers_match(abs(rational(wgc) * np.exp(-1j * wgc * tau) + 1), 0, rtol=0, atol=1e-9)
    return tau
