"""Closed loop of scalar state feedback augmented with integral action, symbolic.

Conventions: config/conventions.md.

x' = -a x + u (or x' = a x + u), z' = r - y, u = -k x + ki z, y = x:
Y/R = ki/(s^2 + (a + k) s + ki) (or ki/(s^2 + (k - a) s + ki)); unit DC gain.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Integral action in state feedback",
    "family": "integral-state-feedback-symbolic",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"\\dot z=r-y": "\\dot z=r-y"}


def render(seed):
    assert isinstance(seed, int)
    unstable = Random(seed).randrange(2) == 1
    plant = "\\dot x=ax+u" if unstable else "\\dot x=-ax+u"
    prompt = (
        f"The plant ${plant}$, $y=x$ is augmented with an integrator state $z$ obeying "
        "$\\dot z=r-y$, and the control is $u=-kx+k_{i}z$. Give the closed-loop transfer "
        "function $Y(s)/R(s)$ as a simplified rational expression in $s$, $a$, $k$ and $k_{i}$."
    )
    return prompt, unstable


def solve_symbolic(unstable):
    import sympy as sp

    s, a, k, ki = sp.symbols("s a k k_i")
    x, z, r = sp.symbols("X Z R")
    pole = a if unstable else -a
    sol = sp.solve([sp.Eq(s * x, pole * x - k * x + ki * z), sp.Eq(s * z, r - x)], [x, z],
                   dict=True)[0]
    return sp.factor(sp.cancel(sol[x] / r))


def solve_numeric(unstable):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, a, k, ki = sp.symbols("s a k k_i")
    expr = (ki / (s**2 + (k - a) * s + ki) if unstable
            else ki / (s**2 + (a + k) * s + ki))
    sign = 1 if unstable else -1
    for av, kv, kiv in ((1.0, 4.0, 3.0), (0.5, 2.5, 6.0)):
        big = np.array([[sign * av - kv, kiv], [-1.0, 0.0]])
        bvec = np.array([[0.0], [1.0]])
        cvec = np.array([[1.0, 0.0]])
        for sv in (0.3j, 1.0 + 1.5j):
            ref = (cvec @ np.linalg.solve(sv * np.eye(2) - big, bvec))[0, 0]
            got = complex(expr.subs({s: sv, a: av, k: kv, ki: kiv}))
            assert numbers_match(abs(got - ref), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
