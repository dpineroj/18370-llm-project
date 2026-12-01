"""True/false: what does ZOH discretization preserve (stability of poles vs minimum-phase zeros)?

Conventions: config/conventions.md.

Poles map as z = e^{pT}, so a stable plant stays stable for every T (true). Zeros do not: the
minimum-phase plant 1/s^3 (and 1/(s+1)^3 at small T) gets the sampling zero -2 - sqrt 3, outside
the unit circle, so "every minimum-phase plant stays minimum phase" is false.
"""

META = {
    "target_section": "q2",
    "topic": "Sampling zeros and poles",
    "family": "zoh-discretization-preservation-claim",
    "axis_a": "A9",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"zero-order-hold": "zero-order-hold"}

CLAIMS = (
    ("zeros", "the zero-order-hold discretization $G(z)$ of every minimum-phase continuous-time "
              "plant $G(s)$ is minimum phase (all zeros of $G(z)$ strictly inside the unit "
              "circle) for every sampling period $T>0$"),
    ("poles", "the zero-order-hold discretization $G(z)$ of every stable continuous-time "
              "plant $G(s)$ is stable (all poles of $G(z)$ strictly inside the unit circle) for "
              "every sampling period $T>0$"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = f"Claim: {text}. Is the claim true or false? Answer true or false."
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    z, t, q = sp.symbols("z T q", positive=True)
    if key == "poles":
        p = sp.Symbol("p", negative=True)
        return bool(sp.Abs(sp.exp(p * t)).rewrite(sp.exp).simplify().is_positive
                    and sp.ask(sp.Q.negative(p * t)))
    # ZOH of 1/s^3: (1 - 1/z) Z{t^3/6 sampled}; sum k^3 q^k via q d/dq applied three times.
    s0 = 1 / (1 - q)
    for _ in range(3):
        s0 = q * sp.diff(s0, q)
    gz = sp.factor(sp.simplify((1 - 1 / z) * (t**3 / 6) * s0.subs(q, 1 / z)))
    num = sp.fraction(gz)[0]
    zeros = sp.Poly(num, z).all_roots()
    return all(abs(r) < 1 for r in zeros)


def solve_numeric(key):
    import numpy as np
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    if key == "poles":
        rng = np.random.default_rng(5)
        for _ in range(200):
            poles = -rng.uniform(0.01, 10, 3)
            tv = rng.uniform(0.001, 5)
            _, den, _ = cont2discrete(([1.0], np.poly(poles)), tv, method="zoh")
            assert numbers_match(float(max(abs(np.roots(den))) < 1), 1.0, rtol=0, atol=0)
        return True
    num, _, _ = cont2discrete(([1.0], np.poly([-1.0, -1.0, -1.0])), 0.01, method="zoh")
    zeros = np.roots(np.trim_zeros(np.ravel(num), "f"))
    return bool(max(abs(zeros)) < 1)
