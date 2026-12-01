"""True/false: are the closed-loop zeros exactly the forward-path zeros?

Conventions: config/conventions.md.

Y/R = G/(1 + G H). With unity sensor (H = 1) the closed-loop zeros are the zeros of G (no
cancellation in the seeds), so the claim is true. With a dynamic sensor H = 1/(tau s + 1) the
pole of H becomes an extra closed-loop zero, so the claim is false.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Closed-loop zeros",
    "family": "closed-loop-zero-claim",
    "axis_a": "A2",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"negative feedback": "negative feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    z, p1, p2 = rng.choice([1, 2, 3]), rng.choice([4, 5, 6]), rng.choice([7, 8, 10])
    tau = rng.choice([2, 4, 5]) if seed % 2 else None
    sensor = (f"a sensor $H(s)=\\dfrac{{1}}{{{tau}s+1}}$" if tau
              else "a unity sensor $H(s)=1$")
    prompt = (
        f"The plant $G(s)=\\dfrac{{10(s+{z})}}{{(s+{p1})(s+{p2})}}$ is placed in negative feedback "
        f"with {sensor}, so $Y(s)/R(s)=G/(1+GH)$. Claim: the zeros of $Y(s)/R(s)$ are exactly the "
        "zeros of $G(s)$. Is the claim true or false? Answer true or false."
    )
    return prompt, (z, p1, p2, tau)


def solve_symbolic(params):
    import sympy as sp

    z, p1, p2, tau = params
    s = sp.Symbol("s")
    g = 10 * (s + z) / ((s + p1) * (s + p2))
    h = 1 / (tau * s + 1) if tau else sp.Integer(1)
    num, _ = sp.fraction(sp.cancel(g / (1 + g * h)))
    return set(sp.roots(sp.Poly(num, s)).keys()) == {-z}


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    z, p1, p2, tau = params
    # Independent route: polynomial arithmetic, numerator of G/(1+GH) = Ng Dh.
    ng = 10 * np.array([1.0, z])
    dh = np.array([float(tau), 1.0]) if tau else np.array([1.0])
    zeros = np.roots(np.polymul(ng, dh))
    only_plant = len(zeros) == 1 and numbers_match(float(zeros[0].real), -z, rtol=0, atol=1e-9)
    return bool(only_plant)
