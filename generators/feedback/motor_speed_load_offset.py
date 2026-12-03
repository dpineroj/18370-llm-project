"""Steady speed error of a P-controlled motor under a constant load torque.

Conventions: config/conventions.md.

J w' + b w = K_m u -+ T_L, u = k_p (r - w): steady state b w = K_m k_p (r - w) -+ T_L, so
r - w = (b r +- T_L)/(b + K_m k_p). J does not appear.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Load disturbance under proportional control",
    "family": "motor-speed-load-offset",
    "axis_a": "A3",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"load torque": "load torque"}


def render(seed):
    assert isinstance(seed, int)
    opposing = Random(seed).randrange(2) == 1
    sign, word = ("-", "opposes") if opposing else ("+", "aids")
    prompt = (
        "A DC motor speed loop obeys "
        f"$J\\dot{{\\omega}}+b\\omega=K_{{m}}u{sign}T_{{L}}$, where $J,b,K_{{m}}>0$ and the "
        f"constant load torque $T_{{L}}>0$ {word} the motion. The proportional controller is "
        "$u=k_{p}(r-\\omega)$ with $k_{p}>0$ and a constant reference $r$. Give the "
        "steady-state speed error $r-\\omega$ as an expression in $J$, $b$, $K_{m}$, $k_{p}$, "
        "$r$ and $T_{L}$."
    )
    return prompt, opposing


def solve_symbolic(opposing):
    import sympy as sp

    w, J, b, km, kp, r, tl = sp.symbols("omega J b K_m k_p r T_L", positive=True)
    load = -tl if opposing else tl
    steady = sp.solve(sp.Eq(b * w, km * kp * (r - w) + load), w)[0]
    return sp.simplify(r - steady)


def solve_numeric(opposing):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    b, km, kp, r, tl = sp.symbols("b K_m k_p r T_L", positive=True)
    expr = (b * r + (tl if opposing else -tl)) / (b + km * kp)
    for J, bv, kmv, kpv, rv, tlv in ((0.5, 0.2, 1.5, 3.0, 10.0, 2.0),
                                     (2.0, 1.0, 0.8, 5.0, 4.0, 0.7)):
        load = -tlv if opposing else tlv

        def f(t, x, J=J, bv=bv, kmv=kmv, kpv=kpv, rv=rv, load=load):
            return [(-bv * x[0] + kmv * kpv * (rv - x[0]) + load) / J]

        sol = solve_ivp(f, (0, 200), [0.0], rtol=1e-11, atol=1e-12)
        err = rv - sol.y[0, -1]
        exact = float(expr.subs({b: bv, km: kmv, kp: kpv, r: rv, tl: tlv}))
        assert numbers_match(err, exact, rtol=1e-7, atol=1e-9)
        assert np.isfinite(err)
    return expr
