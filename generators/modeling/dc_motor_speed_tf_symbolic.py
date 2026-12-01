"""Armature-voltage-to-speed transfer function of a DC motor, symbolic.

Conventions: config/conventions.md.

J w' + b w = K i, L i' + R i = v - K w (torque and back-emf constants equal, SI units).
Eliminating i gives W/V = K/((J s + b)(L s + R) + K^2). One variant neglects inductance (L = 0),
giving K/(R(J s + b) + K^2).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "DC motor modeling",
    "family": "dc-motor-speed-transfer-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    with_l = Random(seed).randrange(2) == 0
    elec = "L\\dot i+Ri=v-K\\omega" if with_l else "Ri=v-K\\omega"
    prompt = (
        "A permanent-magnet DC motor has rotor inertia $J$, viscous friction $b$, armature "
        f"resistance $R${', inductance $L$' if with_l else ' (armature inductance neglected)'} "
        "and torque constant equal to back-emf constant $K$, all positive. Its equations are "
        f"$J\\dot\\omega+b\\omega=Ki$ and ${elec}$, with armature voltage $v$, current $i$ and "
        "speed $\\omega$. With zero initial conditions, find $\\Omega(s)/V(s)$ as a single "
        "simplified rational expression."
    )
    return prompt, with_l


def solve_symbolic(with_l):
    import sympy as sp

    s, j, b, r, ind, k = sp.symbols("s J b R L K", positive=True)
    w, i, v = sp.symbols("W I V")
    elec = (ind * s + r) * i if with_l else r * i
    sol = sp.solve([sp.Eq((j * s + b) * w, k * i), sp.Eq(elec, v - k * w)], [w, i], dict=True)[0]
    return sp.factor(sp.cancel(sol[w] / v))


def solve_numeric(with_l):
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, j, b, r, ind, k = sp.symbols("s J b R L K", positive=True)
    # Independent route: block diagram, forward path K/((Ls+R)(Js+b)) with back-emf feedback K.
    elec = ind * s + r if with_l else r
    fwd = k / (elec * (j * s + b))
    out = sp.factor(sp.cancel(fwd / (1 + fwd * k)))
    sample = {s: sp.Rational(1, 2) + sp.I, j: 2, b: sp.Rational(1, 3), r: 3, ind: 1, k: 2}
    assert numbers_match(abs(complex((out - solve_symbolic(with_l)).subs(sample))), 0.0,
                         rtol=0, atol=1e-12)
    return out
