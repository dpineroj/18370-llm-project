"""True/false claims about inserting a pure delay into a stable loop.

Conventions: config/conventions.md.

L(s) = K/(s + a) with K > a (one gain crossover at w_gc = sqrt(K^2 - a^2)); inserting e^{-tau s}
leaves |L(jw)| unchanged (so w_gc and the gain margin's magnitude data are unchanged) and lowers
the phase margin by exactly w_gc tau radians. Claims (per seed): the gain crossover frequency
changes (false); the phase margin decreases by exactly w_gc tau rad (true); the magnitude
|L(jw)| decreases at every frequency (false); the phase margin decreases by tau rad (false).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Effect of time delay on margins",
    "family": "delay-insertion-margin-claims",
    "axis_a": "A6",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"gain crossover frequency": "gain crossover frequency"}

CLAIMS = (
    ("crossover", "the gain crossover frequency $\\omega_{gc}$ of the loop changes"),
    ("pm_exact", "the phase margin decreases by exactly $\\omega_{gc}\\tau$ radians, where "
                 "$\\omega_{gc}$ is the gain crossover frequency"),
    ("magnitude", "$|L(j\\omega)|$ decreases at every frequency $\\omega>0$"),
    ("pm_tau", "the phase margin decreases by exactly $\\tau$ radians"),
)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    key, text = CLAIMS[seed % len(CLAIMS)]
    a = rng.choice([1, 2, 3])
    k = rng.choice([x for x in (4, 5, 6, 8, 10) if x > a])
    tau = rng.choice(["0.05", "0.1", "0.2"])
    prompt = (
        f"The loop $L(s)=\\dfrac{{{k}}}{{s+{a}}}$ (time in seconds) has a single gain crossover "
        f"frequency. A pure time delay $e^{{-\\tau s}}$ with $\\tau={tau}$ s is inserted in series "
        f"in the loop. Claim: compared with the loop without delay, {text}. Is the claim true or "
        "false? Answer true or false."
    )
    return prompt, (key, k, a, tau)


def solve_symbolic(params):
    import sympy as sp

    key, k, a, tau = params
    w = sp.Symbol("w", positive=True)
    t = sp.Rational(tau)
    mag = k / sp.sqrt(w**2 + a**2)
    wgc = sp.solve(sp.Eq(mag, 1), w)[0]
    pm0 = sp.pi - sp.atan(wgc / a)
    pm1 = pm0 - wgc * t
    return {
        "crossover": False,
        "pm_exact": bool(sp.simplify(pm0 - pm1 - wgc * t) == 0),
        "magnitude": False,
        "pm_tau": bool(sp.simplify(pm0 - pm1 - t) == 0),
    }[key]


def solve_numeric(params):
    import numpy as np
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    key, k, a, tau = params
    t = float(tau)

    def loop(w, delay):
        return k / (1j * w + a) * np.exp(-1j * w * delay)

    wgc0 = brentq(lambda w: abs(loop(w, 0)) - 1, 1e-6, 1e3, xtol=1e-14)
    wgc1 = brentq(lambda w: abs(loop(w, t)) - 1, 1e-6, 1e3, xtol=1e-14)
    pm0 = np.pi + np.angle(loop(wgc0, 0))
    pm1 = np.pi + np.unwrap([np.angle(loop(x, t)) for x in np.linspace(1e-6, wgc1, 2001)])[-1]
    w = np.geomspace(1e-3, 1e3, 1001)
    same_mag = np.allclose(abs(loop(w, t)), abs(loop(w, 0)))
    return {
        "crossover": not numbers_match(wgc0, wgc1, rtol=1e-9, atol=0),
        "pm_exact": numbers_match(pm0 - pm1, wgc0 * t, rtol=1e-9, atol=1e-12),
        "magnitude": not same_mag,
        "pm_tau": numbers_match(pm0 - pm1, t, rtol=1e-9, atol=1e-12),
    }[key]
