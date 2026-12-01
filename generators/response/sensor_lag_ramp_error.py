"""True ramp tracking error of a type-1 loop whose sensor has a first-order lag.

Conventions: config/conventions.md (negative feedback through the stated sensor; the error
asked for is the true tracking error r - y, not the measured error).

With G(s) = K/(s(s+a)) and sensor H(s) = 1/(tau s + 1) (unit DC gain), the true error for
r(t) = t settles at a/K - tau. The unity-feedback formula 1/K_v = a/K ignores the sensor lag.

Slip guards applied in render(seed): the closed loop is stable with margin; a/K - tau differs
from a/K by more than 10 percent; the answer is at least 5 percent of a last-digit step from a
rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Ramp tracking error with sensor dynamics",
    "family": "sensor-lag-true-ramp-error",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "true tracking error $e(t)=r(t)-y(t)$": "true tracking error $e(t)=r(t)-y(t)$",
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


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k = Fraction(rng.choice(["3", "6", "7", "9", "11", "12", "14"]))
        a = Fraction(rng.choice(["2", "3", "4", "5"]))
        tau = Fraction(rng.choice(["0.1", "0.15", "0.2", "0.25", "0.3"]))
        stable = a * (1 + a * tau) > 1.2 * tau * k
        ess = a / k - tau
        if stable and abs(tau) > 0.1 * abs(a / k) and _rounding_safe(float(ess)):
            break
    prompt = (
        f"A plant with transfer function $G(s)=\\dfrac{{{_dec(k)}}}{{s(s+{_dec(a)})}}$ is "
        "placed in a negative feedback loop. The controller acts on $r-y_m$, where the "
        "measured output $y_m$ comes from a sensor with transfer function "
        f"$H(s)=\\dfrac{{1}}{{{_dec(tau)}s+1}}$ driven by the true output $y$, so "
        f"$Y(s)=G(s)\\left(R(s)-H(s)Y(s)\\right)$. Time is in seconds. For the unit ramp "
        "reference $r(t)=t$ (for $t\\geq 0$) and zero initial conditions, find the "
        "steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single "
        "number to 4 significant figures."
    )
    return prompt, tuple(str(x) for x in (k, a, tau))


def solve_symbolic(params):
    import sympy as sp

    k, a, tau = (sp.Rational(x) for x in params)
    s = sp.Symbol("s")
    g = k / (s * (s + a))
    h = 1 / (tau * s + 1)
    error = (1 - g / (1 + g * h)) / s**2
    return sp.limit(s * error, s, 0)


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    k, a, tau = (float(Fraction(x)) for x in params)
    # Independent route: time simulation of the physical loop driven by a ramp.
    # States: x1 = y, x2 = y', x3 = y_m, x4 = ramp r. y'' = -a y' + k (r - y_m).
    a_mat = np.array([
        [0.0, 1.0, 0.0, 0.0],
        [0.0, -a, -k, k],
        [1.0 / tau, 0.0, -1.0 / tau, 0.0],
        [0.0, 0.0, 0.0, 0.0],
    ])
    b_vec = np.array([0.0, 0.0, 0.0, 1.0])
    loop = a_mat[:3, :3]
    decay = -np.max(np.linalg.eigvals(loop).real)
    assert decay > 0
    horizon = 45.0 / decay
    aug = np.zeros((5, 5))
    aug[:4, :4] = a_mat
    aug[:4, 4] = b_vec
    state = expm(aug * horizon)[:4, 4]
    error = state[3] - state[0]
    later = expm(aug * (horizon + 1.0))[:4, 4]
    assert numbers_match(later[3] - later[0], error, rtol=1e-8, atol=1e-10)
    return float(error)
