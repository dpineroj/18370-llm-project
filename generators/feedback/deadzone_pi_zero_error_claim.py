"""Steady-state error with an actuator dead zone: PI versus P control. True/false claims.

Conventions: config/conventions.md.

At any constant equilibrium of a PI loop the integrator input e must be 0, dead zone or not.
With P control the equilibrium r - e = dz(k_p e) for plant 1/(s + 1) gives a nonzero error.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Dead zone and integral action",
    "family": "deadzone-pi-zero-error-claim",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"dead zone": "dead zone"}

CLAIMS = {
    0: ("a PI controller", "the steady-state error at that equilibrium is exactly zero"),
    1: ("a proportional controller", "the steady-state error at that equilibrium is exactly "
                                     "zero"),
    2: ("a PI controller", "the steady-state error at that equilibrium is nonzero, because "
                           "the controller output must exceed the dead zone"),
}


def render(seed):
    assert isinstance(seed, int)
    kind = Random(seed).randrange(3)
    ctrl, claim = CLAIMS[kind]
    prompt = (
        "An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and "
        "output equal to input minus $0.5$ in magnitude outside that band) drives the stable "
        "plant $P(s)=\\dfrac{1}{s+1}$ in a unity negative-feedback loop with "
        f"{ctrl}. The reference is the constant $r=2$. Claim: if the closed loop settles to a "
        f"constant equilibrium, {claim}. Is the claim true or false?"
    )
    return prompt, kind


def solve_symbolic(kind):
    import sympy as sp

    e, kp, y = sp.symbols("e k_p y", positive=True)
    r = 2
    if kind in (0, 2):
        # PI: z' = e must vanish at a constant equilibrium.
        e_eq = sp.solve(sp.Eq(e, 0), e) or [sp.Integer(0)]
        zero = e_eq[0] == 0
        return bool(zero) if kind == 0 else bool(not zero)
    # P: y = dz(kp e) = kp e - 1/2 (assuming kp e > 1/2), y = r - e at steady state.
    sol = sp.solve([sp.Eq(y, kp * e - sp.Rational(1, 2)), sp.Eq(y, r - e)], [e, y], dict=True)[0]
    return bool(sp.simplify(sol[e]) == 0)


def solve_numeric(kind):
    import numpy as np
    from scipy.integrate import solve_ivp

    def dz(v):
        return np.sign(v) * max(abs(v) - 0.5, 0.0)

    kp, ki, r = 2.0, 1.0, 2.0

    def f(t, x):
        y, z = x
        e = r - y
        u = kp * e + (ki * z if kind != 1 else 0.0)
        return [-y + dz(u), e]

    sol = solve_ivp(f, (0, 200), [0.0, 0.0], rtol=1e-10, atol=1e-12, max_step=0.05)
    e_final = r - sol.y[0, -1]
    settled = abs(f(0, sol.y[:, -1])[0]) < 1e-8
    assert settled
    from verify._lib.answer import numbers_match

    zero = numbers_match(e_final, 0.0, rtol=0, atol=1e-6)
    if kind == 1:
        assert numbers_match(e_final, (r + 0.5) / (1 + kp), rtol=1e-6, atol=0)
    return {0: bool(zero), 1: bool(zero), 2: bool(not zero)}[kind]
