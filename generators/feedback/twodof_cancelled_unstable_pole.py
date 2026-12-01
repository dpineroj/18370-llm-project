"""Output under an input disturbance when a 2-DOF controller cancels an unstable plant pole.

Conventions: config/conventions.md (e = r_f - y with prefiltered reference; internal stability
needs every retained internal mode stable; zero-state responses).

Setup: P(s) = b/((s - p)(s + c)), feedback controller C(s) = k(s - p)/(s(s + a)), prefilter
F(s) = f/(s + f). T_yr = F * kb/(s(s+a)(s+c) + kb) is stable and well damped, and the
controller has integral action, but G_yd = P/(1 + PC) keeps the pole at s = +p.

Anti-shortcut guards applied in render(seed):
- every pole of T_yr is real or has damping ratio >= 0.6 (the cancelled loop looks healthy);
- the hidden-mode term matters: dropping the e^{pt} residue changes the answer by more
  than 25 percent (the "integral action rejects step disturbances" shortcut fails);
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Internal stability of a two-degree-of-freedom loop",
    "family": "two-dof-cancelled-unstable-pole",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "$e=r_f-y$": "$e=r_f-y$",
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


def _cubic(a, b, c, k):
    import numpy as np

    return np.polyadd(np.poly([0.0, -a, -c]), [k * b])


def _admissible(p, b, c, a, k, f, t):
    import math

    import numpy as np

    cubic = _cubic(a, b, c, k)
    roots = np.roots(cubic)
    gaps = [abs(x - y) for i, x in enumerate(roots) for y in roots[i + 1 :]]
    if np.any(roots.real >= -0.05) or min(gaps) < 1e-3:
        return False
    for r in roots:
        if abs(r.imag) > 1e-12 and -r.real / abs(r) < 0.6:
            return False
    num = [b, b * a]
    # Y(s) = b(s+a)/((s-p) cubic(s)) for a unit step d (the controller's s cancels 1/s).
    full = np.polymul([1.0, -p], cubic)
    rts = np.roots(full)
    d = np.polyder(full)
    true = float(sum(np.polyval(num, r) / np.polyval(d, r) * np.exp(r * t) for r in rts).real)
    hidden = np.polyval(num, p) / np.polyval(cubic, p) * math.exp(p * t)
    if abs(hidden) < 0.25 * abs(true):
        return False
    return _rounding_safe(true) and 0.01 < abs(true) < 5000


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        p = rng.choice(["0.2", "0.25", "0.3", "0.4", "0.5"])
        b = rng.choice(["1", "2", "3", "4", "5"])
        c = rng.choice(["1", "2", "3", "4"])
        a = rng.choice(["2", "3", "4", "5", "6", "8"])
        k = rng.choice(["0.5", "1", "1.5", "2", "3", "4", "5", "6"])
        f = rng.choice(["1", "2", "3", "4"])
        t = rng.choice(["2", "2.5", "3", "4", "5", "6"])
        if _admissible(*(float(Fraction(x)) for x in (p, b, c, a, k, f, t))):
            break
    prompt = (
        "A two-degree-of-freedom control loop has plant, feedback controller and reference "
        "prefilter\n"
        "$$\n"
        f"P(s)=\\dfrac{{{_dec(b)}}}{{(s-{_dec(p)})(s+{_dec(c)})}},\\quad "
        f"C(s)=\\dfrac{{{_dec(k)}(s-{_dec(p)})}}{{s(s+{_dec(a)})}},\\quad "
        f"F(s)=\\dfrac{{{_dec(f)}}}{{s+{_dec(f)}}}\n"
        "$$\n"
        "The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the "
        "controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the "
        "controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is "
        "in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and "
        f"$d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at "
        f"$t={_dec(t)}$ s. Give $y({_dec(t)})$ as a single number to 4 significant figures."
    )
    return prompt, (p, b, c, a, k, f, t)


def solve_symbolic(params):
    import sympy as sp

    p, b, c, a, k, f, t = (sp.Rational(x) for x in params)
    s = sp.Symbol("s")
    plant = b / ((s - p) * (s + c))
    ctrl = k * (s - p) / (s * (s + a))
    # Y/D = P/(1 + PC); keep it unreduced except for the common factor s (step input 1/s).
    num = b * (s + a)
    den = sp.expand((s - p) * (s * (s + a) * (s + c) + k * b))
    assert sp.simplify(num / den - plant / (1 + plant * ctrl) / s) == 0
    poly = sp.Poly(den, s)
    roots = poly.all_roots()
    assert len(set(roots)) == 4
    dden = sp.diff(den, s)
    value = sum(num.subs(s, r) / dden.subs(s, r) * sp.exp(r * t) for r in roots)
    return sp.re(sp.N(value, 40))


def solve_numeric(params):
    import control as ct
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.loops import assert_internally_stable

    p, b, c, a, k, f, t = (float(Fraction(x)) for x in params)
    plant = ct.ss(ct.tf([b], np.poly([p, -c])))
    ctrl = ct.ss(ct.tf([k, -k * p], [1.0, a, 0.0]))
    try:
        assert_internally_stable(plant, ctrl)
    except AssertionError:
        hidden = True
    else:
        hidden = False
    assert hidden
    ap, bp, cp = plant.A, plant.B, plant.C
    ac, bc, cc = ctrl.A, ctrl.B, ctrl.C
    assert np.allclose(plant.D, 0) and np.allclose(ctrl.D, 0)
    n_p, n_c = ap.shape[0], ac.shape[0]
    # r = 0, so e = -y; plant input u + d with u = Cc xc.
    a_cl = np.block([[ap, bp @ cc], [-bc @ cp, ac]])
    b_cl = np.vstack([bp, np.zeros((n_c, 1))])
    n = n_p + n_c
    aug = np.zeros((n + 1, n + 1))
    aug[:n, :n] = a_cl
    aug[:n, n:] = b_cl
    state = expm(aug * t)[:n, n]
    return float((cp @ state[:n_p]).item())
