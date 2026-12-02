"""True/false: effect of doubling the natural frequency at fixed damping ratio.

Conventions: config/conventions.md.

y(t) for wn' = 2 wn is y(2t): times halve (settling, peak time), amplitudes stay the same, so the
percent overshoot is unchanged ("halves the overshoot" false, "halves the settling time" true).
"""

META = {
    "target_section": "q2",
    "topic": "Time scaling of second-order responses",
    "family": "natural-frequency-scaling-claim",
    "axis_a": "A3",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"0<\\zeta<1": "0<\\zeta<1"}

CLAIMS = (("overshoot", "halves the percent overshoot"),
          ("settling", "halves the 2% settling time"))


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Claim: for the standard second-order system $\\dfrac{\\omega_{n}^{2}}{s^{2}+2\\zeta"
        "\\omega_{n}s+\\omega_{n}^{2}}$ with fixed $0<\\zeta<1$, doubling $\\omega_{n}$ "
        f"{text} of the unit step response. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s, t, w = sp.symbols("s t omega_n", positive=True)
    zeta = sp.Rational(1, 2)
    g = w**2 / (s**2 + 2 * zeta * w * s + w**2)
    # G with 2 wn equals G(s/2) for wn: the response is time-compressed by 2.
    scaled = sp.simplify(g.subs(w, 2 * w) - g.subs(s, s / 2))
    assert scaled == 0
    return key == "settling"


def solve_numeric(key):
    import numpy as np
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    def metrics(wn, zeta=0.4):
        t = np.linspace(0, 60 / wn, 60001)
        _, y = step(([wn**2], [1, 2 * zeta * wn, wn**2]), T=t)
        outside = np.nonzero(np.abs(y - 1) > 0.02)[0]
        return y.max() - 1, t[outside[-1] + 1]

    (os1, ts1), (os2, ts2) = metrics(1.5), metrics(3.0)
    assert numbers_match(os2, os1, rtol=1e-6, atol=0)
    if key == "overshoot":
        return bool(abs(os2 - os1 / 2) < 1e-6)
    return bool(abs(ts2 - ts1 / 2) < 1e-3 * ts1)
