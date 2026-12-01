"""Symbolic transfer function of an RLC network with the output across a chosen element.

Conventions: config/conventions.md.

A source voltage v_s drives a series R-L-C loop; the output is the voltage across the resistor,
the inductor or the capacitor (chosen per seed). Impedance division gives the exact rational
function in s, R, L, C.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Electrical system modeling",
    "family": "series-rlc-element-voltage-transfer",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}

ELEMENTS = ("resistor", "inductor", "capacitor")


def render(seed):
    assert isinstance(seed, int)
    element = ELEMENTS[Random(seed).randrange(3)]
    prompt = (
        "A voltage source $v_{s}(t)$ drives a single series loop containing a resistor $R$, an "
        "inductor $L$ and a capacitor $C$ (all positive constants). With zero initial "
        f"conditions, find the transfer function $V_{{o}}(s)/V_{{s}}(s)$, where $v_{{o}}$ is the "
        f"voltage across the {element}. Give it as a single simplified rational expression in "
        "$s$, $R$, $L$ and $C$."
    )
    return prompt, element


def solve_symbolic(element):
    import sympy as sp

    s, r, ind, c = sp.symbols("s R L C", positive=True)
    z = {"resistor": r, "inductor": ind * s, "capacitor": 1 / (c * s)}
    return sp.factor(sp.cancel(z[element] / sum(z.values())))


def solve_numeric(element):
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, r, ind, c = sp.symbols("s R L C", positive=True)
    big_q, big_v = sp.symbols("Q V")
    # Independent route: the loop ODE in charge, L q'' + R q' + q/C = v_s, transformed at zero
    # initial state and solved for Q(s); element voltages are R sQ, L s^2 Q and Q/C.
    qs = sp.solve(sp.Eq(ind * s**2 * big_q + r * s * big_q + big_q / c, big_v), big_q)[0] / big_v
    out = {"resistor": r * s * qs, "inductor": ind * s**2 * qs, "capacitor": qs / c}[element]
    out = sp.factor(sp.cancel(out))
    sample = {s: sp.Rational(3, 7) + sp.I, r: 2, ind: sp.Rational(1, 3), c: 5}
    assert numbers_match(complex(out.subs(sample)).real,
                         complex(solve_symbolic(element).subs(sample)).real, rtol=1e-12, atol=0)
    return out
