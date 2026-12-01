"""True/false: does digital (ZOH) implementation keep a stable P loop stable for every T?

Conventions: config/conventions.md.

P = 1/(s + 1), gain k: ZOH loop pole z = e^{-T} - k (1 - e^{-T}). For k = 3 and large T it tends
to -3 (unstable), so "every T" is false; for small T it is near 1 - (1 + k)T inside the circle,
so "all sufficiently small T" is true.
"""

META = {
    "target_section": "q2",
    "topic": "Sampling period and closed-loop stability",
    "family": "sampling-period-stability-claim",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"zero-order hold": "zero-order hold"}

CLAIMS = (
    ("every", "keeps the loop stable for every sampling period $T>0$"),
    ("small", "keeps the loop stable for every sufficiently small sampling period $T>0$"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        "Claim: if a continuous-time unity-feedback loop with a proportional controller $k$ "
        "around a first-order plant $P(s)=\\dfrac{1}{s+1}$ is stable for some $k>0$, then "
        "implementing the same gain digitally (sampler, gain $k$, zero-order hold) "
        f"{text}. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    t = sp.Symbol("T", positive=True)
    k = 3
    pole = sp.exp(-t) - k * (1 - sp.exp(-t))
    if key == "every":
        return bool(sp.Abs(sp.limit(pole, t, sp.oo)) < 1)
    # For any k > 0: pole = 1 - (1 + k) T + O(T^2), so it lies inside the unit circle for small T.
    kk = sp.Symbol("k", positive=True)
    pole_k = sp.exp(-t) - kk * (1 - sp.exp(-t))
    slope = sp.limit((pole_k - 1) / t, t, 0)
    return bool(sp.simplify(slope + 1 + kk) == 0 and sp.limit(pole_k, t, 0) == 1)


def solve_numeric(key):
    import numpy as np
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    ok = []
    for k in (0.5, 3.0, 20.0):
        for tv in ((1e-3, 1e-2) if key == "small" else (1e-3, 0.5, 2.0, 10.0)):
            nd, dd, _ = cont2discrete(([1.0], [1.0, 1.0]), tv, method="zoh")
            cl = np.polyadd(dd, k * np.ravel(nd))
            ok.append(max(abs(np.roots(cl))) < 1)
    assert numbers_match(float(len(ok)), 6.0 if key == "small" else 12.0, rtol=0, atol=0)
    return all(ok)
