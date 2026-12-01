"""Linearized time constant of a body cooling by convection and radiation.

Conventions: config/conventions.md.

C dT/dt = P - h (T - Ta) - k (T^4 - Ta^4) about an equilibrium temperature T0: linearizing gives
C dT/dt = -(h + 4 k T0^3) dT + dP, so the time constant is C/(h + 4 k T0^3), symbolic.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Linearization of a thermal model",
    "family": "radiative-cooling-time-constant",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"small deviations": "small deviations"}


def render(seed):
    assert isinstance(seed, int)
    variant = Random(seed).randrange(2)
    output = "the time constant of the linearized model" if variant == 0 else (
        "the steady-state change in $T$ per unit small change in $P$ (the linearized DC gain)")
    prompt = (
        "A body with heat capacity $C$ receives heating power $P$ and loses heat by convection "
        "and radiation: $C\\dot T=P-h(T-T_{a})-k(T^{4}-T_{a}^{4})$, where $T$ is its absolute "
        "temperature, $T_{a}$ the constant ambient temperature, and $C,h,k>0$. Linearize the "
        "model for small deviations about an equilibrium temperature $T_{0}$ and give "
        f"{output}, as an expression in $C$, $h$, $k$ and $T_{{0}}$."
    )
    return prompt, variant


def solve_symbolic(variant):
    import sympy as sp

    c, h, k, t0, ta, p = sp.symbols("C h k T_0 T_a P", positive=True)
    temp = sp.Symbol("T", positive=True)
    f = (p - h * (temp - ta) - k * (temp**4 - ta**4)) / c
    a = sp.diff(f, temp).subs(temp, t0)
    b = sp.diff(f, p)
    return sp.simplify(-1 / a) if variant == 0 else sp.simplify(-b / a)


def solve_numeric(variant):
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    c, h, k, t0 = sp.symbols("C h k T_0", positive=True)
    # Independent route: numeric equilibrium shift for a small power step at sample values,
    # compared with the closed-form candidate.
    expr = c / (h + 4 * k * t0**3) if variant == 0 else 1 / (h + 4 * k * t0**3)
    cv, hv, kv, tav, t0v = 50.0, 2.0, 1e-8, 290.0, 400.0
    p0 = hv * (t0v - tav) + kv * (t0v**4 - tav**4)
    dp = 1e-2

    def eq(temp, power):
        return power - hv * (temp - tav) - kv * (temp**4 - tav**4)

    up = brentq(lambda x: eq(x, p0 + dp), 300.0, 500.0, xtol=1e-13)
    down = brentq(lambda x: eq(x, p0 - dp), 300.0, 500.0, xtol=1e-13)
    gain = (up - down) / (2 * dp)
    value = float(expr.subs({c: cv, h: hv, k: kv, t0: t0v}))
    check = value / cv if variant == 0 else value
    assert numbers_match(gain, check, rtol=1e-6, atol=0)
    return expr
