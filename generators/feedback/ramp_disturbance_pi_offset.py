"""Steady-state output under a ramp input disturbance with PI control of a first-order plant.

Conventions: config/conventions.md.

P = b/(s + a), C = kp + ki/s, d = t at the plant input, r = 0. Y/D = P/(1 + P C) =
b s/(s^2 + (a + b kp) s + b ki), so y_ss = lim_{s->0} s Y = lim Y/D / s = 1/ki.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Disturbance rejection with integral action",
    "family": "ramp-disturbance-pi-offset",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"plant input": "plant input"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a, b = rng.choice([1, 2, 3]), rng.choice([1, 2, 4])
    kp, ki = rng.choice([1, 2, 3]), rng.choice([2, 3, 4, 5])
    prompt = (
        f"The plant $P(s)=\\dfrac{{{b}}}{{s+{a}}}$ is controlled by "
        f"$C(s)={kp}+\\dfrac{{{ki}}}{{s}}$ in unity negative feedback with reference $r=0$. A "
        "ramp disturbance $d(t)=t$ for $t\\geq0$ is added at the plant input (the plant input "
        "is $u+d$). What is the steady-state value of the output $y$? Give the exact value."
    )
    return prompt, (a, b, kp, ki)


def solve_symbolic(params):
    import sympy as sp

    a, b, kp, ki = params
    s = sp.Symbol("s")
    p, c = b / (s + a), kp + sp.Integer(ki) / s
    yd = sp.cancel(p / (1 + p * c))
    char = sp.Poly(sp.fraction(yd)[1], s)
    assert all(sp.re(r) < 0 for r in char.all_roots())
    return sp.limit(s * yd / s**2, s, 0)


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    a, b, kp, ki = params

    def rhs(t, x):
        y, z = x  # z = integral of the error e = -y
        u = kp * (-y) + ki * z
        return [-a * y + b * (u + t), -y]

    sol = solve_ivp(rhs, (0, 80), [0.0, 0.0], rtol=1e-11, atol=1e-12, dense_output=True)
    y1, y2 = sol.sol(70.0)[0], sol.sol(80.0)[0]
    assert numbers_match(y1, y2, rtol=1e-7, atol=1e-9)
    import sympy as sp

    return sp.nsimplify(round(float(y2), 9), rational=True, tolerance=1e-8)
