"""Time constant of a geared motor-load drive, via reflected inertia and friction.

Conventions: config/conventions.md.

Motor turns N times per load turn: on the motor side J = J_m + J_L/N^2, b = b_m + b_L/N^2,
and the speed time constant is J/b.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q2",
    "topic": "Gear trains and reflected inertia",
    "family": "gear-reflected-inertia-time-constant",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D3",
}
CONVENTIONS = {"time constant": "time constant"}

# (J_m, b_m, J_L, b_L, N)
CASES = [("0.01", "0.001", "0.5", "0.1", 10), ("0.02", "0.002", "2", "0.4", 20),
         ("0.005", "0.0005", "0.2", "0.05", 5)]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    jm, bm, jl, bl, n = CASES[k]
    prompt = (
        f"A motor with rotor inertia $J_{{m}}={jm}$ kg m$^{{2}}$ and viscous friction "
        f"$b_{{m}}={bm}$ N m s drives a load with inertia $J_{{L}}={jl}$ kg m$^{{2}}$ and viscous "
        f"friction $b_{{L}}={bl}$ N m s through an ideal rigid gearbox; the motor turns {n} times "
        "for each turn of the load. What is the time constant, in seconds, of the motor speed "
        "response to a step in motor torque? Give the exact value."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    jm, bm, jl, bl, n = CASES[k]
    jm, bm, jl, bl = (sp.Rational(Fraction(v)) for v in (jm, bm, jl, bl))
    wm, wl, torque, tau_g = sp.symbols("omega_m omega_L T tau_g")
    s = sp.Symbol("s")
    # Motor: J_m s w_m + b_m w_m = T - tau_g; load: J_L s w_L + b_L w_L = n tau_g; w_m = n w_L.
    sol = sp.solve([sp.Eq(jm * s * wm + bm * wm, torque - tau_g),
                    sp.Eq(jl * s * wl + bl * wl, n * tau_g),
                    sp.Eq(wm, n * wl)], [wm, wl, tau_g], dict=True)[0]
    g = sp.cancel(sol[wm] / torque)
    den = sp.Poly(sp.fraction(g)[1], s)
    a1, a0 = den.all_coeffs()
    return sp.nsimplify(a1 / a0)


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    jm, bm, jl, bl, n = CASES[k]
    jm, bm, jl, bl = (float(Fraction(v)) for v in (jm, bm, jl, bl))

    # Simulate in load coordinates with the gear constraint enforced exactly: the gear torque
    # is eliminated by summing the motor equation (times n) and the load equation.
    def f(t, x):
        wl = x[0]
        return [(n * 1.0 - (n * n * bm + bl) * wl) / (n * n * jm + jl)]

    sol = solve_ivp(f, (0, 400), [0.0], dense_output=True, rtol=1e-11, atol=1e-13)
    final = sol.y[0, -1]
    t = np.linspace(0, 400, 4000001)
    wl = sol.sol(t)[0]
    tau = t[np.argmax(wl >= final * (1 - np.exp(-1)))]
    exact = (Fraction(CASES[k][0]) + Fraction(CASES[k][2]) / n**2) / (
        Fraction(CASES[k][1]) + Fraction(CASES[k][3]) / n**2)
    assert numbers_match(tau, float(exact), rtol=1e-4, atol=0)
    return sp.Rational(exact.numerator, exact.denominator)
