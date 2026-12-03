"""Overall transfer function of two non-touching feedback loops given as signal equations.

Conventions: config/conventions.md.

e1 = r - H1 y1, y1 = G1 e1, y2 = G2 y1, e3 = y2 -+ H2 y, y = G3 e3 gives
Y/R = G1 G2 G3 / ((1 + G1 H1)(1 +- G3 H2)) (Mason: the two loops do not touch).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Signal-flow equations and Mason's rule",
    "family": "two-loop-signal-flow-tf",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"transfer function": "transfer function"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    s1, s2 = rng.choice(["-", "+"]), rng.choice(["-", "+"])
    prompt = (
        f"A system obeys $e_{{1}}=r{s1}H_{{1}}y_{{1}}$, $y_{{1}}=G_{{1}}e_{{1}}$, "
        f"$y_{{2}}=G_{{2}}y_{{1}}$, $e_{{3}}=y_{{2}}{s2}H_{{2}}y$ and $y=G_{{3}}e_{{3}}$, where "
        "$G_{1},G_{2},G_{3},H_{1},H_{2}$ are transfer functions. Give the transfer function "
        "$Y/R$ as an expression in $G_{1},G_{2},G_{3},H_{1},H_{2}$."
    )
    return prompt, (s1, s2)


def _sym():
    import sympy as sp

    return sp.symbols("G_1 G_2 G_3 H_1 H_2")


def solve_symbolic(signs):
    import sympy as sp

    g1, g2, g3, h1, h2 = _sym()
    r, e1, y1, y2, e3, y = sp.symbols("r e1 y1 y2 e3 y")
    k1 = -1 if signs[0] == "-" else 1
    k2 = -1 if signs[1] == "-" else 1
    sol = sp.solve([sp.Eq(e1, r + k1 * h1 * y1), sp.Eq(y1, g1 * e1), sp.Eq(y2, g2 * y1),
                    sp.Eq(e3, y2 + k2 * h2 * y), sp.Eq(y, g3 * e3)],
                   [e1, y1, y2, e3, y], dict=True)[0]
    return sp.factor(sp.simplify(sol[y] / r))


def solve_numeric(signs):
    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    syms = _sym()
    g1, g2, g3, h1, h2 = syms
    k1 = -1 if signs[0] == "-" else 1
    k2 = -1 if signs[1] == "-" else 1
    mason = g1 * g2 * g3 / ((1 - k1 * g1 * h1) * (1 - k2 * g3 * h2))
    rng = np.random.default_rng(7)
    for _ in range(5):
        vals = rng.uniform(0.2, 1.7, 5) + 1j * rng.uniform(-1, 1, 5)
        G1, G2, G3, H1, H2 = vals
        # Unknowns [e1, y1, y2, e3, y] with r = 1, solved as a linear system.
        M = np.array([[1, -k1 * H1, 0, 0, 0],
                      [-G1, 1, 0, 0, 0],
                      [0, -G2, 1, 0, 0],
                      [0, 0, -1, 1, -k2 * H2],
                      [0, 0, 0, -G3, 1]], dtype=complex)
        y = np.linalg.solve(M, np.array([1, 0, 0, 0, 0], dtype=complex))[4]
        ref = complex(mason.subs(dict(zip(syms, vals, strict=True))))
        assert numbers_match(abs(y - ref), 0.0, rtol=0, atol=1e-10)
    return sp.factor(mason)
