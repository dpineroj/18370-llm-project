"""Continuous phase of a loop with right-half-plane factors, started on the principal branch.

Conventions: config/conventions.md (phase in degrees; a continuous phase branch). The branch is
fixed in the prompt: phi(w) is continuous for w > 0 and its limit as w -> 0+ lies in
(-180, 180]. L(0) is real and nonzero, so phi(0+) is 0 when L(0) > 0 and 180 when L(0) < 0.

From w = 0 to w the factors change the phase continuously by
  LHP zero (s + c): +atan(w/c)      LHP pole (s + p): -atan(w/p)
  RHP zero (s - b): -atan(w/b)      RHP pole (s - a): +atan(w/a)
  pair s^2 + 2 z wn s + wn^2 in the denominator: -atan2(2 z wn w, wn^2 - w^2)
  delay e^{-sT}: -w T rad.

Anti-shortcut guards applied in render(seed):
- L(0) < 0, so starting the branch at -180 instead of +180 is off by 360 degrees;
- the answer differs by at least 5 degrees from: the -180 start; treating each RHP factor as
  its LHP mirror; the true value reduced to (-180, 180]; and the delay dropped;
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

import math
from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Continuous phase with right-half-plane factors",
    "family": "principal-branch-phase",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "continuous in": "continuous in",
    "lies in the interval $(-180^\\circ,180^\\circ]$": "lies in the interval $(-180^\\circ,180^\\circ]$",
    "4 significant figures": "4 significant figures",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _sample(rng):
    return {
        "k": rng.choice(["2", "5", "10", "20", "40"]),
        "rhp_pole": rng.choice(["0.5", "1", "2", "3", "4"]),
        "rhp_zero": rng.choice([None, "1", "2", "5", "8"]),
        "lhp_zero": rng.choice([None, "0.5", "3", "6"]),
        "lhp_poles": tuple(sorted(rng.sample(["0.2", "1", "2", "4", "10", "20"],
                                             rng.choice([1, 2])), key=Fraction)),
        "pair": rng.choice([None, ("0.2", "3"), ("0.3", "5"), ("0.5", "2")]),
        "delay": rng.choice(["0.05", "0.1", "0.2", "0.3", "0.5"]),
        "w": rng.choice(["1.5", "2", "3", "4", "5", "6", "8"]),
    }


def _dc_sign(g):
    sign = 1
    if g["rhp_zero"]:
        sign = -sign
    return -sign  # the RHP pole (s - a) is negative at s = 0; all other factors positive


def _phase_parts(g, w):
    """(start, list of per-factor continuous changes in degrees) using floats."""
    d = math.degrees
    parts = [d(math.atan(w / float(Fraction(g["rhp_pole"]))))]
    if g["rhp_zero"]:
        parts.append(-d(math.atan(w / float(Fraction(g["rhp_zero"])))))
    if g["lhp_zero"]:
        parts.append(d(math.atan(w / float(Fraction(g["lhp_zero"])))))
    parts += [-d(math.atan(w / float(Fraction(p)))) for p in g["lhp_poles"]]
    if g["pair"]:
        z, wn = (float(Fraction(v)) for v in g["pair"])
        parts.append(-d(math.atan2(2 * z * wn * w, wn * wn - w * w)))
    parts.append(-d(w * float(Fraction(g["delay"]))))
    start = 0.0 if _dc_sign(g) > 0 else 180.0
    return start, parts


def _rounding_safe(value, sig=4, margin=0.05):
    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    return abs(scaled - math.floor(scaled) - 0.5) >= margin and "e" not in f"{value:.{sig}g}"


def _admissible(g):
    if _dc_sign(g) > 0:
        return False
    w = float(Fraction(g["w"]))
    start, parts = _phase_parts(g, w)
    true = start + sum(parts)
    a = math.degrees(math.atan(w / float(Fraction(g["rhp_pole"]))))
    mirror = true - 2 * a
    if g["rhp_zero"]:
        mirror += 2 * math.degrees(math.atan(w / float(Fraction(g["rhp_zero"]))))
    wrapped = (true + 180) % 360 - 180
    wrapped = 180.0 if wrapped == -180 else wrapped
    slips = [true - 360, mirror, mirror - 360, wrapped, true - parts[-1]]
    if any(abs(true - s) < 5 for s in slips):
        return False
    return _rounding_safe(true)


def _tf_text(g):
    num = _dec(g["k"])
    if g["rhp_zero"]:
        num += f"(s-{_dec(g['rhp_zero'])})"
    if g["lhp_zero"]:
        num += f"(s+{_dec(g['lhp_zero'])})"
    den = f"(s-{_dec(g['rhp_pole'])})" + "".join(f"(s+{_dec(p)})" for p in g["lhp_poles"])
    if g["pair"]:
        z, wn = (Fraction(v) for v in g["pair"])
        den += f"(s^{{2}}+{_dec(2 * z * wn)}s+{_dec(wn * wn)})"
    return f"\\dfrac{{{num}}}{{{den}}}\\,e^{{-{_dec(g['delay'])}s}}"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = _sample(rng)
        if _admissible(g):
            break
    prompt = (
        "A loop transfer function, with time in seconds, is\n"
        "$$\n"
        f"L(s)={_tf_text(g)}.\n"
        "$$\n"
        "Let $\\varphi(\\omega)$ be the phase of $L(j\\omega)$ in degrees, chosen continuous in "
        "$\\omega$ for $\\omega>0$, where the limit of $\\varphi(\\omega)$ as $\\omega\\to 0^{+}$ "
        "lies in the interval $(-180^\\circ,180^\\circ]$. Find $\\varphi(" + _dec(g["w"]) + ")$, "
        "with $\\omega$ in rad/s. Give it in degrees to 4 significant figures."
    )
    return prompt, tuple(sorted((k, v) for k, v in g.items()))


def solve_symbolic(params):
    import sympy as sp

    g = dict(params)
    w = sp.Rational(g["w"])
    q = sp.Rational
    total = q(0) if _dc_sign(g) > 0 else q(180)
    deg = 180 / sp.pi
    total += deg * sp.atan(w / q(g["rhp_pole"]))
    if g["rhp_zero"]:
        total -= deg * sp.atan(w / q(g["rhp_zero"]))
    if g["lhp_zero"]:
        total += deg * sp.atan(w / q(g["lhp_zero"]))
    for p in g["lhp_poles"]:
        total -= deg * sp.atan(w / q(p))
    if g["pair"]:
        z, wn = q(g["pair"][0]), q(g["pair"][1])
        total -= deg * sp.atan2(2 * z * wn * w, wn**2 - w**2)
    total -= deg * w * q(g["delay"])
    return total


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    g = dict(params)
    f = lambda x: float(Fraction(x))  # noqa: E731
    # Independent route: evaluate L(jw) on a fine grid and unwrap its angle from w -> 0+.
    w_end = f(g["w"])
    w = np.linspace(1e-9, w_end, 400001)
    s = 1j * w
    val = f(g["k"]) * np.exp(-f(g["delay"]) * s) / (s - f(g["rhp_pole"]))
    if g["rhp_zero"]:
        val = val * (s - f(g["rhp_zero"]))
    if g["lhp_zero"]:
        val = val * (s + f(g["lhp_zero"]))
    for p in g["lhp_poles"]:
        val = val / (s + f(p))
    if g["pair"]:
        z, wn = f(g["pair"][0]), f(g["pair"][1])
        val = val / (s * s + 2 * z * wn * s + wn * wn)
    start = np.degrees(np.angle(val[0]))
    start = 180.0 if numbers_match(start, -180.0, rtol=0, atol=1e-6) else start
    assert -180 < start <= 180
    phase = np.degrees(np.unwrap(np.angle(val)))
    return float(phase[-1] - phase[0] + start)
