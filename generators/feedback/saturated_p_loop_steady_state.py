"""Steady-state output of a P loop whose actuator saturates.

Conventions: config/conventions.md.

P = 1/(s + 1), controller K, actuator limit +-M, constant r > 0. Unsaturated equilibrium
y = K r/(1 + K) needs u = y <= M; otherwise u = M and y = M. Seeds mix both cases.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Actuator saturation in feedback",
    "family": "saturated-p-loop-steady-state",
    "axis_a": "A10",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"saturates": "saturates"}


def _yss(k, m, r):
    y = k * r / (1 + k)
    return y if y <= m else m


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        k = Fraction(rng.choice([4, 5, 9, 10, 20]))
        m = Fraction(rng.choice(["1", "2", "0.5"]))
        r = Fraction(rng.choice(["0.5", "1", "2", "3", "5"]))
        y = k * r / (1 + k)
        if abs(y - m) > Fraction(1, 10):  # stay clear of the saturation boundary
            break
    prompt = (
        f"The plant $P(s)=\\dfrac{{1}}{{s+1}}$ is driven by a proportional controller with gain "
        f"${k}$ whose output passes through an actuator that saturates at "
        f"$\\pm{format(float(m), 'g')}$, so the plant input is the controller output clipped to "
        f"$[-{format(float(m), 'g')},{format(float(m), 'g')}]$. The loop has unity negative "
        f"feedback and starts at rest. For the constant reference $r={format(float(r), 'g')}$, "
        "what is the steady-state output $y$? Give the exact value."
    )
    return prompt, (str(k), str(m), str(r))


def solve_symbolic(params):
    import sympy as sp

    k, m, r = (sp.Rational(v) for v in params)
    y = sp.Symbol("y", real=True)
    # Equilibrium: y = sat(K (r - y)), with sat clipping to [-M, M].
    lin = sp.solve(sp.Eq(y, k * (r - y)), y)[0]
    if abs(k * (r - lin)) <= m:
        return lin
    return m if k * (r - m) > m else -m


def solve_numeric(params):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    k, m, r = (float(Fraction(v)) for v in params)

    def rhs(_t, x):
        u = np.clip(k * (r - x[0]), -m, m)
        return [-x[0] + u]

    sol = solve_ivp(rhs, (0, 60), [0.0], rtol=1e-11, atol=1e-13, max_step=0.05)
    yv = float(sol.y[0, -1])
    assert numbers_match(yv, float(sol.y[0, -200]), rtol=1e-8, atol=1e-10)
    import sympy as sp

    return sp.nsimplify(round(yv, 9), rational=True, tolerance=1e-8)
