"""True/false: does superposition of input responses hold with a nonzero initial condition?

Conventions: config/conventions.md.

xdot = -a x + u with x(0) = x0. The response is e^{-at} x0 + (zero-state response). With x0 != 0,
x1 + x2 double-counts the free response, so the claim fails (false); with x0 = 0 it holds (true).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Linearity and initial conditions",
    "family": "superposition-initial-condition-claim",
    "axis_a": "A1",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"initial condition": "initial condition"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([1, 2, 3])
    x0 = 0 if seed % 2 else rng.choice([1, 2, -1])
    prompt = (
        f"For $\\dot x=-{a if a > 1 else ''}x+u$ with initial condition $x(0)={x0}$, let "
        "$x_{1}(t)$ be the response to an input $u_{1}(t)$ and $x_{2}(t)$ the response to "
        "$u_{2}(t)$, both from this same initial condition. Claim: for every pair of inputs, "
        "the response to $u_{1}+u_{2}$ (again from the same initial condition) is "
        "$x_{1}(t)+x_{2}(t)$. Is the claim true or false? Answer true or false."
    )
    return prompt, (a, x0)


def solve_symbolic(params):
    import sympy as sp

    a, x0 = params
    t, tau = sp.symbols("t tau", positive=True)
    u1, u2 = sp.Integer(1), sp.exp(-tau)

    def resp(u):
        return sp.exp(-a * t) * x0 + sp.integrate(sp.exp(-a * (t - tau)) * u, (tau, 0, t))

    return bool(sp.simplify(resp(u1 + u2) - resp(u1) - resp(u2)) == 0)


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, x0 = params

    def run(u):
        return solve_ivp(lambda t, x: [-a * x[0] + u(t)], (0, 3), [x0], rtol=1e-10,
                         atol=1e-12).y[0, -1]

    def u1(t):
        return 1.0

    def u2(t):
        return np.sin(2 * t)

    total = run(lambda t: u1(t) + u2(t))
    return bool(numbers_match(total, run(u1) + run(u2), rtol=1e-6, atol=1e-8))
