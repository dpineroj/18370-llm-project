"""Whether an integrator is BIBO stable.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "BIBO stability",
    "family": "integrator-bibo-claim-w1b",
    "axis_a": "A4",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"BIBO stable": "every bounded input gives a bounded output"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A pure integrator has transfer function $G(s)=1/s$ and impulse response "
        r"$h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because "
        r"its impulse response is bounded. Answer true or false.",
        1,
    )


def solve_symbolic(k):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    return bool(sp.integrate(sp.Abs(k), (t, 0, sp.oo)).is_finite)


def solve_numeric(k):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    # A unit step (bounded) drives the integrator output without bound.
    sol = solve_ivp(lambda t, y: [k], (0, 1e6), [0.0], rtol=1e-12)
    assert numbers_match(sol.y[0][-1], k * 1e6, atol=1e-3, rtol=0)
    return bool(sol.y[0][-1] < 1e3)
