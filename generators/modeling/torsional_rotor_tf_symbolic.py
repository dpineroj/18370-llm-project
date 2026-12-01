"""Torque-to-angle transfer function of a rotor with a torsional spring and damper, symbolic.

Conventions: config/conventions.md.

J theta'' + b theta' + k theta = tau gives Theta/T = 1/(J s^2 + b s + k); a variant drives the
rotor through a gear of ratio n (motor torque tau, rotor torque n tau), giving n/(J s^2 + b s + k).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Rotational system modeling",
    "family": "torsional-rotor-transfer-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    geared = Random(seed).randrange(2) == 1
    drive = ("a motor torque $\\tau$ applied through an ideal gear that multiplies torque by a "
             "factor $n$" if geared else "an applied torque $\\tau$")
    prompt = (
        "A rotor with moment of inertia $J$ is connected to ground by a torsional spring of "
        f"stiffness $k$ and a rotary viscous damper $b$, and is driven by {drive}. With zero "
        "initial conditions, find $\\Theta(s)/T(s)$, where $\\theta$ is the rotor angle and $T(s)$ "
        "the transform of $\\tau$, as a simplified expression in $s$, $J$, $b$, $k$"
        f"{' and $n$' if geared else ''}."
    )
    return prompt, geared


def solve_symbolic(geared):
    import sympy as sp

    s, j, b, k, n = sp.symbols("s J b k n", positive=True)
    th, tq = sp.symbols("Th Tq")
    gain = n if geared else 1
    sol = sp.solve(sp.Eq(j * s**2 * th + b * s * th + k * th, gain * tq), th)[0]
    return sp.factor(sp.cancel(sol / tq))


def solve_numeric(geared):
    import sympy as sp
    from scipy.signal import freqresp

    from verify._lib.answer import numbers_match

    s, j, b, k, n = sp.symbols("s J b k n", positive=True)
    gain = n if geared else 1
    expr = gain / (j * s**2 + b * s + k)
    vals = {j: 2.0, b: 0.5, k: 8.0, n: 3.0}
    # Independent route: frequency response of the state-space model at sample frequencies.
    num = [float(gain.subs(vals)) if geared else 1.0]
    w, h = freqresp((num, [2.0, 0.5, 8.0]), w=[0.3, 2.0, 7.0])
    for wv, hv in zip(w, h, strict=True):
        sym = complex(expr.subs(vals).subs(s, 1j * wv))
        assert numbers_match(abs(sym - hv), 0.0, rtol=0, atol=1e-12)
    return sp.factor(expr)
