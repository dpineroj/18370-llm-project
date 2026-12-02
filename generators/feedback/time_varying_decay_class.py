"""Stability class of x = 0 for scalar linear time-varying systems xdot = -a(t) x.

Conventions: config/conventions.md.

x(t) = x0 exp(-int_0^t a). a = 1/(1+t): x0/(1+t), asymptotic but not exponential.
a = 1 + t: exponential. a = 1/(1+t)^2: x -> x0/e, stable but not asymptotic.
a = -1/(1+t): x0 (1 + t), unstable.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Stability of time-varying systems",
    "family": "time-varying-decay-class",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D3",
    "choices": (
        "exponentially stable",
        "asymptotically stable but not exponentially stable",
        "stable but not asymptotically stable",
        "unstable",
    ),
}
CONVENTIONS = {"time-varying": "time-varying"}

CASES = (
    ("inv", "-\\dfrac{x}{1+t}"),
    ("lin", "-(1+t)x"),
    ("inv2", "-\\dfrac{x}{(1+t)^{2}}"),
    ("grow", "\\dfrac{x}{1+t}"),
)


def render(seed):
    assert isinstance(seed, int)
    key, rhs = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"Classify the equilibrium $x=0$ of the time-varying system $\\dot x={rhs}$ for "
        "$t\\geq0$, with initial time $t_{0}=0$. "
        "Answer with exactly one of: exponentially stable, asymptotically stable but not "
        "exponentially stable, stable but not asymptotically stable, unstable."
    )
    return prompt, key


def _rate(key, t):
    return {"inv": 1 / (1 + t), "lin": 1 + t, "inv2": 1 / (1 + t) ** 2, "grow": -1 / (1 + t)}[key]


def solve_symbolic(key):
    import sympy as sp

    t, tau = sp.symbols("t tau", nonnegative=True)
    phi = sp.exp(-sp.integrate(_rate(key, tau), (tau, 0, t)))  # x(t)/x0
    lim = sp.limit(phi, t, sp.oo)
    if lim == sp.oo:
        return "unstable"
    if lim != 0:
        return "stable but not asymptotically stable"
    # Exponential iff phi(t) e^{c t} stays bounded for some c > 0 (test c = 1/2).
    if sp.limit(phi * sp.exp(t / 2), t, sp.oo) == 0:
        return "exponentially stable"
    return "asymptotically stable but not exponentially stable"


def solve_numeric(key):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    # Integrate ln|x| directly (d ln x/dt = -a(t)) to avoid underflow for fast decay.
    sol = solve_ivp(lambda t, y: [-_rate(key, t)], (0, 400), [0.0], rtol=1e-11, atol=1e-12,
                    dense_output=True)
    l50, l100, l400 = (float(sol.sol(v)[0]) for v in (50.0, 100.0, 400.0))
    assert numbers_match(float(np.isfinite(l400)), 1.0, rtol=0, atol=0)
    if l400 > np.log(10):
        return "unstable"
    if l400 > np.log(0.1):
        return "stable but not asymptotically stable"
    # Log-decay rate over [50, 100]: bounded below for exponential decay, ~0 for 1/(1+t).
    rate = (l50 - l100) / 50
    return ("exponentially stable" if rate > 0.1
            else "asymptotically stable but not exponentially stable")
