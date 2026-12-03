"""True/false claims about a Smith predictor with an exact model.

Conventions: config/conventions.md.

With a stable G and an exact model, the loop is u = C/(1 + C G (1 - e^{-sT})) e and the closed
loop is T_ry = C G e^{-sT} / (1 + C G). Claim 0: characteristic equation 1 + C G = 0 (true).
Claim 1: the response from r to y contains no delay (false). Claim 2: every C that stabilizes the
delay-free loop also stabilizes the predictor loop (true, for stable G and exact model).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Smith predictor",
    "family": "smith-predictor-claims",
    "axis_a": "A8",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"Smith predictor": "Smith predictor"}

CLAIMS = {
    0: "the closed-loop characteristic equation is $1+C(s)G(s)=0$, so it contains no delay "
       "term",
    1: "the transfer function from the reference $r$ to the output $y$ contains no delay, so "
       "the output starts responding at the instant the reference steps",
    2: "every controller $C$ that stabilizes the delay-free unity loop $1+C(s)G(s)=0$ also "
       "gives a stable closed loop with the Smith predictor",
}


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(3)
    prompt = (
        "A Smith predictor is used for the plant $P(s)=G(s)e^{-sT}$, where $G$ is stable and "
        "rational and $T>0$, and the predictor uses an exact model of both $G$ and $T$. The "
        "controller $C(s)$ is rational. Claim: "
        f"{CLAIMS[k]}. Is the claim true or false?"
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    s, t = sp.symbols("s T", positive=True)
    c, g = sp.symbols("C G")
    delay = sp.exp(-s * t)
    k_eff = c / (1 + c * g * (1 - delay))
    cl = sp.simplify(k_eff * g * delay / (1 + k_eff * g * delay))
    expected = c * g * delay / (1 + c * g)
    assert sp.simplify(cl - expected) == 0
    # exact=True keeps exp(-sT) in the numerator instead of rewriting it as 1/exp(sT).
    num, den = sp.fraction(expected, exact=True)
    if k == 0:
        return bool(not den.has(sp.exp))
    if k == 1:
        return bool(not num.has(sp.exp))
    # Same denominator as the delay-free loop; the delay is only a numerator factor.
    return bool(sp.simplify(den - (1 + c * g)) == 0)


def _simulate(gain, delay, predictor, dt=1e-3, t_end=30.0):
    """G = 1/(s + 1) with input delay, proportional C = gain, unit step reference."""
    import numpy as np

    n, nd = int(t_end / dt), int(round(delay / dt))
    u = np.zeros(n)
    xm_hist = np.zeros(n)
    y = np.zeros(n)
    xp = xm = 0.0
    for i in range(n):
        y[i] = xp
        xm_hist[i] = xm
        xm_del = xm_hist[i - nd] if i >= nd else 0.0
        feedback = xp + (xm - xm_del) if predictor else xp
        u[i] = gain * (1.0 - feedback)
        u_del = u[i - nd] if i >= nd else 0.0
        xp += dt * (-xp + u_del)
        xm += dt * (-xm + u[i])
        if abs(xp) > 1e6:
            break
    return np.arange(n) * dt, y


def solve_numeric(k):
    import numpy as np

    from verify._lib.answer import numbers_match

    gain, delay = 20.0, 1.0
    # Claim 0: frequency-domain identity on a grid.
    w = np.logspace(-2, 2, 400)
    s = 1j * w
    g, d = 1 / (s + 1), np.exp(-s * delay)
    k_eff = gain / (1 + gain * g * (1 - d))
    assert np.allclose(1 + k_eff * g * d, (1 + gain * g) / (1 + gain * g * (1 - d)))
    t, y = _simulate(gain, delay, predictor=True)
    # Claim 1: nothing reaches y before t = T.
    starts_immediately = bool(np.max(np.abs(y[t < delay - 0.01])) > 1e-12)
    # Claim 2: C = 20 stabilizes 1 + C G; the plain delayed loop is unstable, the predictor
    # loop settles at C/(1 + C).
    _, y_plain = _simulate(gain, delay, predictor=False, t_end=15.0)
    assert np.max(np.abs(y_plain)) > 10
    settles = bool(numbers_match(y[-1], gain / (1 + gain), rtol=1e-3, atol=0)
                   and np.max(np.abs(y)) < 2)
    return {0: True, 1: starts_immediately, 2: settles}[k]
