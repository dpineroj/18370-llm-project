"""Damping ratio from the logarithmic decrement of a free oscillation.

Conventions: config/conventions.md.

Successive peaks one period apart have ratio e^{delta}, delta = 2 pi zeta/sqrt(1 - zeta^2),
so zeta = delta/sqrt(4 pi^2 + delta^2).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Damping from measured decay",
    "family": "log-decrement-damping",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {"damping ratio": "damping ratio"}

# Ratio exponent shown, and its sympy form.
CASES = [("2\\pi/\\sqrt{3}", "2*pi/sqrt(3)"), ("2\\pi/\\sqrt{15}", "2*pi/sqrt(15)"),
         ("2\\pi/\\sqrt{8}", "2*pi/sqrt(8)"), ("2\\pi", "2*pi")]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    prompt = (
        "A mass-spring-damper system released from a displaced position at rest oscillates "
        "freely, and the ratio of each displacement peak to the next peak one period later is "
        f"$e^{{{CASES[k][0]}}}$. Assuming a linear second-order model with $0<\\zeta<1$, what "
        "is its damping ratio $\\zeta$? Give the exact value."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    z = sp.Symbol("zeta", positive=True)
    delta = sp.sympify(CASES[k][1])
    sol = [v for v in sp.solve(sp.Eq(2 * sp.pi * z / sp.sqrt(1 - z**2), delta), z) if v < 1]
    assert len(sol) == 1
    return sp.nsimplify(sp.simplify(sol[0]))


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    target = float(sp.sympify(CASES[k][1]))

    def log_ratio(zeta):
        sol = solve_ivp(lambda t, x: [x[1], -2 * zeta * x[1] - x[0]], (0, 40), [1.0, 0.0],
                        dense_output=True, rtol=1e-12, atol=1e-14)
        t = np.linspace(0, 40, 400001)
        x = sol.sol(t)[0]
        peaks = [i for i in range(1, len(t) - 1) if x[i] > x[i - 1] and x[i] >= x[i + 1]]
        return float(np.log(x[peaks[0]] / x[peaks[1]]))

    zeta = brentq(lambda z: log_ratio(z) - target, 0.05, 0.75, xtol=1e-10)
    delta = sp.sympify(CASES[k][1])
    exact = sp.nsimplify(sp.simplify(delta / sp.sqrt(4 * sp.pi**2 + delta**2)))
    assert numbers_match(zeta, float(exact), rtol=1e-5, atol=0)
    return exact
