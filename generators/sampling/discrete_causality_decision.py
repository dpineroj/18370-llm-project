"""Decide whether a discrete-time transfer function H(z) can be realized causally.

Conventions: config/conventions.md.

H(z) = N(z)/D(z) is causal iff deg N <= deg D (proper); otherwise its expansion in z^{-1} starts
with a positive power of z, so y[k] needs future inputs.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Causality of discrete transfer functions",
    "family": "discrete-causality-decision",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"causal": "causal"}

CASES = (
    ((1, 0, 1), (1, -0.5), "z^{2}+1", "z-0.5"),
    ((1, 2), (1, 0, -0.25), "z+2", "z^{2}-0.25"),
    ((2, 0, 0), (1, 0.5, 0.06), "2z^{2}", "z^{2}+0.5z+0.06"),
    ((1, 0, 0, 1), (1, 0.2, 0), "z^{3}+1", "z^{2}+0.2z"),
    ((3,), (1, -0.9), "3", "z-0.9"),
    ((1, -1, 0), (1, -0.3), "z^{2}-z", "z-0.3"),
)


def render(seed):
    assert isinstance(seed, int)
    num, den, nt, dt = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"Can the discrete-time transfer function $H(z)=\\dfrac{{{nt}}}{{{dt}}}$ be implemented "
        "by a causal system, one whose output at step $k$ depends only on inputs up to step "
        "$k$? Answer true or false."
    )
    return prompt, (num, den)


def solve_symbolic(params):
    import sympy as sp

    num, den = params
    z = sp.Symbol("z")
    h = sp.cancel(sp.Poly([sp.nsimplify(c) for c in num], z).as_expr()
                  / sp.Poly([sp.nsimplify(c) for c in den], z).as_expr())
    n, d = sp.fraction(h)
    return bool(sp.degree(n, z) <= sp.degree(d, z))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    num, den = params
    # Leading power of the Laurent expansion at z = infinity: H ~ c z^{deg N - deg D}.
    mags = [abs(np.polyval(num, x) / np.polyval(den, x)) for x in (1e6, 1e8)]
    lead = np.log10(mags[1] / mags[0]) / 2
    assert numbers_match(lead, float(round(lead)), rtol=0, atol=1e-3)
    return bool(round(lead) <= 0)
