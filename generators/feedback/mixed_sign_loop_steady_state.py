"""Steady-state output of a loop with an inner positive-feedback loop and a subtracted disturbance.

Conventions: config/conventions.md (signs are exactly as stated at each summing junction; zero
initial conditions; steady state of a stable closed loop under step inputs).

Blocks: e = r - k_h y (outer negative feedback through a sensor gain k_h);
v = e + h y1 (inner POSITIVE feedback); y1 = k1/(s + a) v; w = y1 - d; y = k2/(s + b) w.
Both step inputs carry signs (r = R0, d = D0 with R0 or D0 negative), so every junction sign
matters: y_ss = G2(0)(T1(0) R0 - D0)/(1 + G2(0) T1(0) k_h) with T1(0) = k1/(a - k1 h).

Slip guards applied in render(seed): every closed-loop pole is stable; the inner loop alone is
stable; the answer differs by more than 5 percent from each single-sign slip (inner feedback
taken as negative, disturbance added instead of subtracted, sensor sign flipped); the answer is
at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Steady-state response of a multi-loop block diagram",
    "family": "mixed-sign-loop-steady-state",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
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


def _yss(k1, a, h, k2, b, kh, r0, d0, inner=1, dsign=-1, ssign=1):
    t1 = k1 / (a - inner * k1 * h)
    g2 = k2 / b
    return g2 * (t1 * r0 + dsign * d0) / (1 + g2 * t1 * ssign * kh)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k1 = Fraction(rng.choice(["2", "3", "4", "5"]))
        a = Fraction(rng.choice(["3", "4", "5", "6"]))
        h = Fraction(rng.choice(["0.25", "0.5", "0.4", "0.2"]))
        k2 = Fraction(rng.choice(["1", "2", "3", "4"]))
        b = Fraction(rng.choice(["1", "2", "3"]))
        kh = Fraction(rng.choice(["0.5", "1", "1.5", "2"]))
        r0 = Fraction(rng.choice(["2", "3", "-2", "4"]))
        d0 = Fraction(rng.choice(["-1", "-2", "1.5", "-3"]))
        if a - k1 * h <= 0:
            continue
        # Closed-loop characteristic polynomial: (s + a - k1 h)(s + b) + k1 k2 kh.
        c1, c0 = a - k1 * h + b, (a - k1 * h) * b + k1 * k2 * kh
        if c1 <= 0 or c0 <= 0:
            continue
        y = _yss(k1, a, h, k2, b, kh, r0, d0)
        slips = [_yss(k1, a, h, k2, b, kh, r0, d0, inner=-1),
                 _yss(k1, a, h, k2, b, kh, r0, d0, dsign=1),
                 _yss(k1, a, h, k2, b, kh, r0, d0, ssign=-1)]
        if y == 0 or any(s == y or abs(s - y) < 0.05 * abs(y) for s in slips):
            continue
        if y.denominator in (1, 2, 4, 5, 8) or not _rounding_safe(float(y)):
            continue
        break
    prompt = (
        "A feedback system is built from the following blocks and summing junctions, with "
        "signs exactly as written. The outer error is $e=r-"
        f"{_dec(kh)}\\,y$. An inner loop forms $v=e+{_dec(h)}\\,y_{{1}}$ (positive feedback) "
        f"and $Y_{{1}}(s)=\\dfrac{{{_dec(k1)}}}{{s+{_dec(a)}}}V(s)$. A disturbance is subtracted "
        f"after the inner loop, $w=y_{{1}}-d$, and the plant gives "
        f"$Y(s)=\\dfrac{{{_dec(k2)}}}{{s+{_dec(b)}}}W(s)$. Time is in seconds. With zero initial "
        f"conditions, the inputs are steps applied at $t=0$: $r(t)={_dec(r0)}$ and "
        f"$d(t)={_dec(d0)}$ for $t\\geq 0$. The closed loop is stable. Find the steady-state "
        "value of $y(t)$ as $t\\to\\infty$. Give it as a single number to 4 significant figures."
    )
    return prompt, tuple(str(v) for v in (k1, a, h, k2, b, kh, r0, d0))


def solve_symbolic(params):
    import sympy as sp

    k1, a, h, k2, b, kh, r0, d0 = (sp.Rational(v) for v in params)
    s = sp.Symbol("s")
    e, v, y1, w, y = sp.symbols("E V Y1 W Y")
    big_r, big_d = r0 / s, d0 / s
    sol = sp.solve([sp.Eq(e, big_r - kh * y), sp.Eq(v, e + h * y1),
                    sp.Eq(y1, k1 / (s + a) * v), sp.Eq(w, y1 - big_d),
                    sp.Eq(y, k2 / (s + b) * w)], [e, v, y1, w, y], dict=True)[0]
    # Final value theorem (closed loop stable): lim s Y(s).
    return sp.limit(s * sol[y], s, 0)


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    k1, a, h, k2, b, kh, r0, d0 = (float(Fraction(v)) for v in params)
    # Independent route: state-space simulation; states y1 and y.
    # y1' = -a y1 + k1 (r - kh y + h y1); y' = -b y + k2 (y1 - d).
    a_mat = np.array([[-a + k1 * h, -k1 * kh], [k2, -b]])
    forcing = np.array([k1 * r0, -k2 * d0])
    assert np.all(np.linalg.eigvals(a_mat).real < 0)
    decay = -np.max(np.linalg.eigvals(a_mat).real)
    t = 40.0 / decay
    aug = np.zeros((3, 3))
    aug[:2, :2] = a_mat
    aug[:2, 2] = forcing
    y_t = expm(aug * t)[1, 2]
    y_later = expm(aug * (t + 5.0))[1, 2]
    assert numbers_match(y_t, y_later, rtol=1e-12, atol=1e-14)
    return float(y_t)
