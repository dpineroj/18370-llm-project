"""Stall torque of a permanent-magnet DC motor.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "DC motor modeling",
    "family": "motor-stall-torque-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"stall": "shaft held at zero speed"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A DC motor has armature resistance $2\ \Omega$, armature inductance $0.5$ H and "
        r"torque constant $0.1$ N m/A, and is driven by a constant $12$ V supply. Its "
        r"armature equation is $L\,di/dt=V-Ri-K\omega$ and its torque is $\tau=Ki$. With the "
        r"shaft held at stall ($\omega=0$), give the steady torque in N m exactly.",
        (2, 0.5, 0.1, 12),
    )


def solve_symbolic(params):
    import sympy as sp

    r, ell, k, v = (sp.nsimplify(x) for x in params)
    i = sp.Symbol("i")
    return k * sp.solve(sp.Eq(v - r * i, 0), i)[0]


def solve_numeric(params):
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    r, ell, k, v = params
    sol = solve_ivp(lambda t, x: [(v - r * x[0]) / ell], (0, 20), [0.0], rtol=1e-12, atol=1e-12)
    current = sol.y[0][-1]
    assert numbers_match(current, v / r, atol=1e-6, rtol=0)
    return round(k * current, 9)
