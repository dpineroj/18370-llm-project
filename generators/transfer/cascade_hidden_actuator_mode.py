"""Internal signal of a cascade whose unstable actuator pole is cancelled downstream.

Conventions: config/conventions.md (unity negative feedback e = r - y; internal stability
needs every retained internal mode stable; zero-state responses).

Setup: v = P1(s)(u + d) with P1 = 1/(s - p), y = P2(s) v with P2 = g(s - p)/((s + c1)(s + c2)),
u = k(r - y). The reference-to-output map T_yr = kg/((s+c1)(s+c2)+kg) is stable and well
damped, but G_vd = P1/(1 + P1 P2 k) keeps the pole at s = +p.

Anti-shortcut guards applied in render(seed):
- T_yr has both poles in the left half-plane with damping ratio >= 0.7 (or real), so the
  cancelled form looks healthy;
- the hidden-mode term matters: dropping the e^{pt} residue changes the answer by more
  than 25 percent (the "it is stable, so v stays small" shortcut fails);
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Internal stability with a hidden unstable mode",
    "family": "cascade-hidden-actuator-mode",
    "axis_a": "A4",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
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


def _step_value(num, den, t):
    """Zero-state unit-step response of num/den at time t via residues (floats)."""
    import numpy as np

    full = np.polymul(den, [1.0, 0.0])
    roots = np.roots(full)
    deriv = np.polyder(full)
    return float(sum(np.polyval(num, r) / np.polyval(deriv, r) * np.exp(r * t) for r in roots).real)


def _admissible(p, g, c1, c2, k, t):
    import math

    import numpy as np

    quad = [1.0, c1 + c2, c1 * c2 + k * g]
    roots = np.roots(quad)
    # Distinct closed-loop poles (no critically damped double root), all stable.
    if np.any(roots.real >= 0) or abs(quad[1] ** 2 - 4 * quad[2]) < 1e-6:
        return False
    if np.any(np.abs(roots.imag) > 1e-12):
        wn = math.sqrt(quad[2])
        if quad[1] / (2 * wn) < 0.7:
            return False
    num = np.poly([-c1, -c2])
    true = _step_value(num, np.polymul([1.0, -p], quad), t)
    # Contribution of the hidden mode e^{pt}; dropping it must change the answer a lot.
    hidden = np.polyval(num, p) / (p * np.polyval(quad, p)) * math.exp(p * t)
    if abs(hidden) < 0.25 * abs(true):
        return False
    return _rounding_safe(true) and 0.01 < abs(true) < 5000


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        p = rng.choice(["0.2", "0.25", "0.3", "0.4", "0.5", "0.6"])
        g = rng.choice(["1", "2", "3", "4", "5"])
        c1, c2 = sorted(rng.sample(["1", "1.5", "2", "3", "4", "5", "6"], 2), key=Fraction)
        k = rng.choice(["0.5", "1", "1.5", "2", "2.5", "3", "4"])
        t = rng.choice(["2", "2.5", "3", "3.5", "4", "5"])
        f = [float(Fraction(x)) for x in (p, g, c1, c2, k, t)]
        if _admissible(*f):
            break
    prompt = (
        "A plant is a cascade of two blocks. The actuator block maps the plant input "
        "$u_p$ to an internal signal $v$ by\n"
        "$$\n"
        f"V(s)=\\dfrac{{1}}{{s-{_dec(p)}}}U_p(s)\n"
        "$$\n"
        "and the output block maps $v$ to the measured output $y$ by\n"
        "$$\n"
        f"Y(s)=\\dfrac{{{_dec(g)}(s-{_dec(p)})}}{{(s+{_dec(c1)})(s+{_dec(c2)})}}V(s)\n"
        "$$\n"
        f"A proportional controller closes a unity negative feedback loop: "
        f"$u={_dec(k)}(r-y)$, and an input disturbance $d$ enters at the plant input, "
        "so $u_p=u+d$. With $r(t)=0$ for all $t$, zero initial conditions in every block, "
        "and $d(t)$ a unit step applied at $t=0$, find the value of the internal signal "
        f"$v(t)$ at $t={_dec(t)}$ s. Give $v({_dec(t)})$ as a single number to 4 significant "
        "figures."
    )
    return prompt, (p, g, c1, c2, k, t)


def solve_symbolic(params):
    import sympy as sp

    p, g, c1, c2, k, t = (sp.Rational(x) for x in params)
    s = sp.Symbol("s")
    plant1 = 1 / (s - p)
    loop = k * plant1 * g * (s - p) / ((s + c1) * (s + c2))
    # v/d = P1/(1 + L); keep the unreduced numerator and denominator so the s = p pole stays.
    num = sp.expand((s + c1) * (s + c2))
    den = sp.expand(s * (s - p) * ((s + c1) * (s + c2) + k * g))
    assert sp.simplify(num / den - plant1 / (1 + loop) / s) == 0
    roots = sp.roots(sp.Poly(den, s))
    assert all(m == 1 for m in roots.values()) and len(roots) == 4
    dden = sp.diff(den, s)
    value = sum(num.subs(s, r) / dden.subs(s, r) * sp.exp(r * t) for r in roots)
    return sp.re(sp.N(value, 40))


def solve_numeric(params):
    import control as ct
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.loops import assert_internally_stable

    p, g, c1, c2, k, t = (float(Fraction(x)) for x in params)
    p1 = ct.ss([[p]], [[1.0]], [[1.0]], [[0.0]])
    p2 = ct.ss(ct.tf([g, -g * p], np.poly([-c1, -c2])))
    # The physical cascade keeps the hidden actuator mode; the shared helper must refuse it.
    try:
        assert_internally_stable(ct.series(p1, p2), ct.ss([], [], [], [[k]]))
    except AssertionError:
        hidden = True
    else:
        hidden = False
    assert hidden
    a2, b2, c2m = p2.A, p2.B, p2.C
    n2 = a2.shape[0]
    # States [v, x2]: v' = p v + (-k y + d), x2' = A2 x2 + B2 v, y = C2 x2.
    a = np.block([[np.array([[p]]), -k * c2m], [b2, a2]])
    b = np.vstack([[1.0], np.zeros((n2, 1))])
    aug = np.zeros((n2 + 2, n2 + 2))
    aug[: n2 + 1, : n2 + 1] = a
    aug[: n2 + 1, n2 + 1 :] = b
    state = expm(aug * t)[: n2 + 1, n2 + 1]
    return float(state[0])
