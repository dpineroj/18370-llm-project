"""Sampling zero of the zero-order-hold equivalent of a two-lag plant.

Conventions: config/conventions.md (G(z) = (1 - z^{-1}) Z{G(s)/s} for a zero-order hold and
ideal sampler with period T; discrete default x[k+1] = A x[k] + B u[k]).

G(s) = 1/((s+a)(s+b)) gives a pulse transfer function with one finite zero z0 in (-1, 0); its
value mixes e^{-aT} and e^{-bT} through residues, so a slip in any residue moves it.

Slip guards applied in render(seed): a != b; the zero differs by more than 5 percent from the
value -e^{-aT} and from -e^{-bT}; the answer is at least 5 percent of a last-digit step from a
rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Zero-order-hold discretization",
    "family": "zoh-two-lag-sampling-zero",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "zero-order hold": "zero-order hold",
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


def _zero(a, b, t):
    import math

    p, q = math.exp(-a * t), math.exp(-b * t)
    # Residue form: numerator of G(z) is n1 z + n0 (common denominator (z-p)(z-q)).
    ra, rb, r0 = 1 / (a * (a - b)), 1 / (b * (b - a)), 1 / (a * b)
    # (z-1)/z * z * [r0/(z-1) + ra/(z-p) + rb/(z-q)] -> r0 (z-p)(z-q) + (z-1)[ra (z-q) + rb (z-p)]
    c2 = r0 + ra + rb
    c1 = -r0 * (p + q) - ra * (q + 1) - rb * (p + 1)
    c0 = r0 * p * q + ra * q + rb * p
    assert abs(c2) < 1e-12 * max(abs(r0), 1)
    return -c0 / c1, p, q


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        a, b = sorted(rng.sample(["0.5", "1", "2", "3", "4", "5"], 2), key=Fraction)
        t = rng.choice(["0.1", "0.2", "0.25", "0.4", "0.5", "0.8", "1"])
        fa, fb, ft = (float(Fraction(x)) for x in (a, b, t))
        z0, p, q = _zero(fa, fb, ft)
        if any(abs(z0 + m) < 0.05 * abs(z0) for m in (p, q)):
            continue
        if _rounding_safe(z0):
            break
    prompt = (
        f"The plant $G(s)=\\dfrac{{1}}{{(s+{_dec(a)})(s+{_dec(b)})}}$ (time in seconds) is "
        "driven through a zero-order hold, and its output is sampled by an ideal sampler "
        f"synchronized with the hold, with sampling period $T={_dec(t)}$ s. The resulting "
        "pulse transfer function $G(z)$ from the hold input sequence to the sampled output "
        "has exactly one finite zero. Find that zero. Give it as a single real number to 4 "
        "significant figures."
    )
    return prompt, (a, b, t)


def solve_symbolic(params):
    import sympy as sp

    a, b, t = (sp.Rational(x) for x in params)
    z, s = sp.symbols("z s")
    # Z{G(s)/s} via residues at s = 0, -a, -b; then multiply by (1 - 1/z).
    terms = 0
    for pole in (0, -a, -b):
        residue = sp.limit((s - pole) / (s * (s + a) * (s + b)), s, pole)
        terms += residue * z / (z - sp.exp(pole * t))
    pulse = sp.cancel(sp.together((1 - 1 / z) * terms))
    num = sp.Poly(sp.fraction(pulse)[0], z)
    assert num.degree() == 1
    root = sp.solve(num.as_expr(), z)[0]
    return sp.N(root, 40)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import cont2discrete, ss2tf

    from verify._lib.answer import numbers_match

    a, b, t = (float(Fraction(x)) for x in params)
    # Independent route: exact ZOH discretization of a state-space realization.
    a_mat = np.array([[0.0, 1.0], [-a * b, -(a + b)]])
    b_mat = np.array([[0.0], [1.0]])
    c_mat = np.array([[1.0, 0.0]])
    ad, bd, cd, dd, _ = cont2discrete((a_mat, b_mat, c_mat, np.zeros((1, 1))), t, method="zoh")
    num, den = ss2tf(ad, bd, cd, dd)
    num = np.trim_zeros(num[0], "f")
    assert len(num) == 2
    zero = -num[1] / num[0]
    assert numbers_match(np.polyval(num, zero), 0.0, rtol=0, atol=1e-14)
    return float(zero)
