"""Linearization along a moving trim. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Linearization along a moving trim",
    "family": "moving-trim",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"perturbation": "Subtract the entire nominal trajectory."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert 2 <= n <= 6
    return (
        f"A normalized actuator obeys $\\dot x=u x$. Its nominal command is $u_0=0$ "
        f"until time zero and $u_0=1$ thereafter, with $x_0(0)={n}$. Linearize for "
        f"$t>0$ about the resulting nominal trajectory. In the first-order "
        f"perturbation equation for $\\delta\\dot x$, give the exact coefficient of "
        f"$\\delta u$ as a function of $t$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    t = sp.Symbol("t")
    return n * sp.exp(t)


def solve_numeric(n):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    t = sp.Symbol("t")
    times = [0.0, 1.0]
    x = solve_ivp(lambda _, y: y, (0, 1), [n], t_eval=times, rtol=1e-10, atol=1e-12).y[0]
    # Probe the input Jacobian at two trajectory points and identify exponential growth.
    gains = ((1.25 * x) - (0.75 * x)) / 0.5
    rate = np.log(gains[1] / gains[0])
    assert numbers_match(rate, round(rate), rtol=0, atol=1e-8)
    return round(gains[0]) * sp.exp(round(rate) * t)
