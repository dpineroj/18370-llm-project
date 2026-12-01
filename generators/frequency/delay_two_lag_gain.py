"""Supremum stabilizing gain of a delayed two-lag loop (transcendental phase crossover).

Conventions: config/conventions.md (unity negative feedback; stability means every
characteristic root of 1 + L(s) = 0 lies in the open left half-plane).

Anti-shortcut guards applied in render(seed):
- the delay carries 1.15 <= tau*w_pc <= 2.35 rad of the phase and |tau*w_pc - pi/2| >= 0.25,
  so neither "delay is negligible" nor "delay supplies exactly 90 degrees" works;
- a first-order Pade substitute misses K_max by at least 8 percent;
- a second-order Pade substitute misses K_max by at least 0.2 percent, so it fails at
  four significant figures. (An 8 percent Pade-2 gap is infeasible in this window: the
  largest Pade-2 error found over 1389 admissible draws was 0.98 percent.)
- the answer is at least 5 percent of a last-digit step away from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Stability of a loop with time delay",
    "family": "delay-two-lag-supremum-gain",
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

POLES = ["0.4", "0.5", "0.6", "0.8", "1", "1.2", "1.5", "2", "2.5", "3", "4", "5"]
DELAYS = [f"{Fraction(k, 20)}" for k in range(3, 41)]


def _dec(text):
    value = Fraction(text)
    return format(float(value), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _crossover(tau, poles, delay_phase):
    import numpy as np
    from scipy.optimize import brentq

    def phase_equation(w):
        return delay_phase(tau * w) + sum(np.arctan(w / p) for p in poles) - np.pi

    hi = 1e-3
    while phase_equation(hi) < 0:
        hi *= 1.5
    return brentq(phase_equation, 1e-12, hi, xtol=1e-15, rtol=1e-15)


def _gain(w, poles):
    import math

    return math.prod(math.hypot(w, p) for p in poles)


def _admissible(p1, p2, tau):
    import math

    import numpy as np

    poles = [float(Fraction(p1)), float(Fraction(p2))]
    t = float(Fraction(tau))
    w = _crossover(t, poles, lambda x: x)
    x = t * w
    if not (1.15 <= x <= 2.35) or abs(x - math.pi / 2) < 0.25:
        return False
    k = _gain(w, poles)
    k1 = _gain(_crossover(t, poles, lambda y: 2 * np.arctan(y / 2)), poles)
    k2 = _gain(_crossover(t, poles, lambda y: 2 * np.arctan2(y / 2, 1 - y * y / 12)), poles)
    if abs(k1 / k - 1) < 0.08 or abs(k2 / k - 1) < 0.002:
        return False
    return _rounding_safe(k)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        p1, p2 = sorted(rng.sample(POLES, 2), key=Fraction)
        tau = rng.choice(DELAYS)
        if _admissible(p1, p2, tau):
            break
    prompt = (
        "A process with a pure transport delay is controlled by a proportional gain $K>0$ "
        "in unity negative feedback, so the loop transfer function is\n"
        "$$\n"
        f"L(s)=\\dfrac{{K e^{{-{_dec(tau)} s}}}}{{(s+{_dec(p1)})(s+{_dec(p2)})}}\n"
        "$$\n"
        "with time in seconds. The closed loop is called stable when every root of "
        "$1+L(s)=0$ has negative real part. Find the supremum $K_{\\max}$ of the gains such "
        "that the closed loop is stable for every $K$ with $0<K<K_{\\max}$. Give $K_{\\max}$ "
        "as a single number to 4 significant figures."
    )
    return prompt, (p1, p2, tau)


def solve_symbolic(params):
    import mpmath as mp
    import sympy as sp

    p1, p2, tau = (sp.Rational(x) for x in params)
    mp.mp.dps = 50
    a, b, t = (mp.mpf(sp.Rational(x).p) / sp.Rational(x).q for x in params)

    # Exact transcendental phase condition: tau*w + atan(w/p1) + atan(w/p2) = pi.
    def phase(w):
        return t * w + mp.atan(w / a) + mp.atan(w / b) - mp.pi

    w = mp.findroot(phase, (mp.mpf("1e-20"), mp.pi / t), solver="anderson")
    w_pc = sp.Float(w, 45)
    # |L(j w_pc)| = 1 at K = K_max.
    return sp.sqrt((w_pc**2 + p1**2) * (w_pc**2 + p2**2))


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    p1, p2, tau = (float(Fraction(x)) for x in params)

    def loop(w):
        return np.exp(-1j * tau * w) / ((1j * w + p1) * (1j * w + p2))

    # Independent route: first crossing of the negative real axis by L(jw)/K.
    w = np.linspace(1e-6, 40.0 / tau, 400001)
    vals = loop(w)
    flips = np.nonzero((np.sign(vals.imag[:-1]) != np.sign(vals.imag[1:])) & (vals.real[:-1] < 0))
    i = int(flips[0][0])
    wc = brentq(lambda x: loop(x).imag, w[i], w[i + 1], xtol=1e-15, rtol=1e-15)
    gain = -1.0 / loop(wc).real
    assert numbers_match(abs(gain * loop(wc) + 1), 0.0, rtol=0, atol=1e-10)
    return gain
