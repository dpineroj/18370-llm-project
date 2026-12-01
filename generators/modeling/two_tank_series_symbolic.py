"""Transfer function of two non-interacting tanks in series, symbolic.

Conventions: config/conventions.md.

Tank i has cross-section A_i and a linear outlet resistance R_i (outflow q_i = h_i / R_i); tank 1
drains freely into tank 2. Q_in to h2 (or to q2, per seed): h2 = R2/((A1 R1 s + 1)(A2 R2 s + 1)).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Fluid system modeling",
    "family": "two-tank-series-transfer-symbolic",
    "axis_a": "A1",
    "axis_b": "B2",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"zero initial conditions": "zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    out = "level $h_{2}$" if Random(seed).randrange(2) == 0 else "outflow $q_{2}$"
    prompt = (
        "Two tanks are connected in series without interaction: inflow $q_{in}$ enters tank 1, "
        "tank 1 drains through a linear outlet into tank 2, and tank 2 drains through its own "
        "linear outlet. Tank $i$ has cross-sectional area $A_{i}$ and outlet flow "
        "$q_{i}=h_{i}/R_{i}$, with level $h_{i}$, so $A_{1}\\dot h_{1}=q_{in}-q_{1}$ and "
        "$A_{2}\\dot h_{2}=q_{1}-q_{2}$. "
        f"With zero initial conditions, find the transfer function from $q_{{in}}$ to the {out} "
        "as a simplified expression in $s$, $A_{1}$, $A_{2}$, $R_{1}$, $R_{2}$."
    )
    return prompt, out.split("$")[1]


def solve_symbolic(target):
    import sympy as sp

    s, a1, a2, r1, r2 = sp.symbols("s A_1 A_2 R_1 R_2", positive=True)
    h1, h2, q = sp.symbols("H1 H2 Q")
    sol = sp.solve([sp.Eq(a1 * s * h1, q - h1 / r1), sp.Eq(a2 * s * h2, h1 / r1 - h2 / r2)],
                   [h1, h2], dict=True)[0]
    out = sol[h2] if target == "h_{2}" else sol[h2] / r2
    return sp.factor(sp.cancel(out / q))


def solve_numeric(target):
    import sympy as sp

    from verify._lib.answer import numbers_match

    s, a1, a2, r1, r2 = sp.symbols("s A_1 A_2 R_1 R_2", positive=True)
    # Independent route: cascade of two first-order lags (non-interacting tanks).
    g1 = 1 / (a1 * r1 * s + 1)
    g2 = r2 / (a2 * r2 * s + 1)
    out = sp.factor(g1 * g2 if target == "h_{2}" else g1 * g2 / r2)
    sample = {s: sp.Rational(1, 3) + sp.I, a1: 2, a2: 3, r1: sp.Rational(1, 2), r2: 5}
    assert numbers_match(abs(complex((out - solve_symbolic(target)).subs(sample))), 0.0,
                         rtol=0, atol=1e-12)
    return out
