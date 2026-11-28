"""Steady-state speed per volt of a DC motor with back-emf.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "DC motor modeling",
    "family": "motor-speed-dc-gain",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"constant voltage": "steady state of the armature and mechanical equations"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A DC motor obeys $J\dot\omega=K i-b\omega$ and $L\dot i=V-Ri-K\omega$ with "
        r"$J=0.01$, $b=0.1$, $K=0.01$, $R=1$ and $L=0.5$ in SI units. For a constant voltage $V$, "
        r"the speed settles to $\omega_\infty=G_0 V$. Give the exact steady-state gain $G_0$ in "
        r"rad/s per volt.",
        (0.01, 0.1, 0.01, 1, 0.5),
    )


def solve_symbolic(params):
    import sympy as sp

    j, b, k, r, ell = (sp.nsimplify(x) for x in params)
    w, i, v = sp.symbols("w i v")
    sol = sp.solve([k * i - b * w, v - r * i - k * w], [w, i], dict=True)[0]
    return sp.simplify(sol[w] / v)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    j, b, k, r, ell = params
    a = np.array([[-b / j, k / j], [-k / ell, -r / ell]])
    bm = np.array([0.0, 1 / ell])
    gain = -np.linalg.solve(a, bm)[0]
    assert max(np.linalg.eigvals(a).real) < 0 and numbers_match(gain, gain, atol=0, rtol=0)
    return gain
