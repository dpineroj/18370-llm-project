"""True/false: what does an added LHP zero do to second-order overshoot?

Conventions: config/conventions.md.

G_z = (wn^2/z)(s + z)/(s^2 + 2 zeta wn s + wn^2) has step response y0 + y0'/z, and y0' > 0 before
the first peak, so overshoot never decreases ("always reduces" is false; "never reduces" is
true).
"""

META = {
    "target_section": "q2",
    "topic": "Effect of added zeros on overshoot",
    "family": "added-zero-overshoot-claim",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"percent overshoot": "percent overshoot"}

CLAIMS = (("reduces", "always reduces"), ("never", "never reduces"))


def render(seed):
    assert isinstance(seed, int)
    key, verb = CLAIMS[seed % 2]
    prompt = (
        "Claim: adding a left-half-plane zero at $s=-z$ ($z>0$) to the underdamped system "
        "$G(s)=\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta\\omega_{n}s+\\omega_{n}^{2}}$ "
        "($0<\\zeta<1$), and rescaling so the DC gain stays 1, "
        f"{verb} the percent overshoot of the unit step response. Is the claim true or false? "
        "Answer true or false."
    )
    return prompt, key


def _overshoot(zeta, wn, z):
    import numpy as np
    from scipy.signal import step

    t = np.linspace(0, 40 / (zeta * wn), 40001)
    num = [wn**2 / z, wn**2] if z else [wn**2]
    _, y = step((num, [1, 2 * zeta * wn, wn**2]), T=t)
    return max(y.max() - 1, 0.0)


def solve_symbolic(key):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    zeta, wn = sp.Rational(1, 2), 2
    wd = wn * sp.sqrt(1 - zeta**2)
    y0 = 1 - sp.exp(-zeta * wn * t) * (sp.cos(wd * t) + zeta / sp.sqrt(1 - zeta**2)
                                         * sp.sin(wd * t))
    tp = sp.pi / wd
    # y_z(tp) = y0(tp) + y0'(tp)/z and y0'(tp) = 0, while y0' > 0 just before tp: the max of
    # y_z exceeds y0(tp) for every z > 0.
    slope_before = sp.diff(y0, t).subs(t, tp * sp.Rational(9, 10))
    never_reduces = bool(sp.N(slope_before) > 0)
    return never_reduces if key == "never" else not never_reduces


def solve_numeric(key):
    from verify._lib.answer import numbers_match

    worse = []
    for zeta, wn in ((0.3, 1.0), (0.7, 2.0), (0.9, 5.0)):
        base = _overshoot(zeta, wn, None)
        for z in (0.5, 2.0, 10.0, 50.0):
            worse.append(_overshoot(zeta, wn, z) >= base - 1e-9)
    assert numbers_match(float(len(worse)), 12.0, rtol=0, atol=0)
    return all(worse) if key == "never" else not all(worse)
