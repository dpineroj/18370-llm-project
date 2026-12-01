"""Z-transform of a sampled decaying exponential (optionally times k), symbolic in T.

Conventions: config/conventions.md.

x(t) = e^{-a t} sampled at t = kT gives x[k] = (e^{-aT})^k, X(z) = z/(z - e^{-aT}); the variant
x(t) = t e^{-a t} gives X(z) = T e^{-aT} z/(z - e^{-aT})^2. One-sided transform
X(z) = sum_{k >= 0} x[k] z^{-k}.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Z-transform of sampled signals",
    "family": "sampled-exponential-z-transform",
    "axis_a": "A9",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"$X(z)=\\sum_{k=0}^{\\infty}x[k]z^{-k}$": "$X(z)=\\sum_{k=0}^{\\infty}x[k]z^{-k}$"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([1, 2, 3, 5])
    ramp = seed % 2 == 1
    sig = f"t\\,e^{{-{a}t}}" if ramp else f"e^{{-{a}t}}"
    prompt = (
        f"The signal $x(t)={sig}$ for $t\\geq 0$ is sampled every $T$ seconds, giving "
        "$x[k]=x(kT)$. Using the one-sided transform $X(z)=\\sum_{k=0}^{\\infty}x[k]z^{-k}$, find "
        "$X(z)$ as a closed-form expression in $z$ and $T$."
    )
    return prompt, (a, ramp)


def solve_symbolic(params):
    import sympy as sp

    a, ramp = params
    z, t = sp.symbols("z T", positive=True)
    q = sp.Symbol("q")
    base = 1 / (1 - q)
    expr = (t * q * sp.diff(base, q) if ramp else base).subs(q, sp.exp(-a * t) / z)
    return sp.simplify(sp.together(expr))


def solve_numeric(params):
    import sympy as sp

    from verify._lib.answer import numbers_match

    a, ramp = params
    z, t = sp.symbols("z T", positive=True)
    r = sp.exp(-a * t)
    expr = t * r * z / (z - r) ** 2 if ramp else z / (z - r)
    # Independent route: partial sums of the defining series at sample values.
    for zv, tv in ((1.7, 0.3), (2.5, 0.1)):
        partial = sum((k * tv if ramp else 1.0) * float(sp.exp(-a * k * tv)) * zv ** (-k)
                      for k in range(400))
        assert numbers_match(float(expr.subs({z: zv, t: tv})), partial, rtol=1e-10, atol=0)
    return sp.simplify(sp.together(expr))
