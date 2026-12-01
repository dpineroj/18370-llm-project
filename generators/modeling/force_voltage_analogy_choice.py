"""Force-voltage analogy: which electrical element corresponds to a given mechanical element?

Conventions: config/conventions.md.

Force <-> voltage, velocity <-> current. F = m dv/dt <-> V = L di/dt (mass -> inductor);
F = b v <-> V = R i (damper -> resistor); F = k int v <-> V = (1/C) int i (spring -> capacitor).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Electromechanical analogies",
    "family": "force-voltage-analogy-choice",
    "axis_a": "A1",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
    "choices": ("inductor", "capacitor", "resistor"),
}
CONVENTIONS = {"force-voltage analogy": "force-voltage analogy"}

ELEMENTS = (("mass", "a mass $m$"), ("damper", "a viscous damper $b$"),
            ("spring", "a spring $k$"))


def render(seed):
    assert isinstance(seed, int)
    key, text = ELEMENTS[Random(seed).randrange(3)]
    prompt = (
        "In the force-voltage analogy between mechanical and electrical systems (force "
        "corresponds to voltage and velocity corresponds to current), which electrical element "
        f"corresponds to {text}? Answer with exactly one of: inductor, capacitor, resistor."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    # Mechanical impedance F/V in s: mass m s, damper b, spring k/s.
    mech = {"mass": s, "damper": sp.Integer(1), "spring": 1 / s}[key]
    elec = {"inductor": s, "resistor": sp.Integer(1), "capacitor": 1 / s}  # V/I
    return next(name for name, z in elec.items() if sp.simplify(z - mech) == 0)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    w = np.array([1.0, 10.0])
    mech = {"mass": 1j * w, "damper": np.ones(2), "spring": 1 / (1j * w)}[key]
    elec = {"inductor": 1j * w, "capacitor": 1 / (1j * w), "resistor": np.ones(2)}
    hits = [n for n, z in elec.items() if np.allclose(z, mech)]
    assert numbers_match(float(len(hits)), 1.0, rtol=0, atol=0)
    return hits[0]
