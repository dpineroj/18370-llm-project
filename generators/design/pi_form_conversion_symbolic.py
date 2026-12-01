"""Convert parallel PI/PD gains to the ideal-form time constant, symbolically.

Conventions: config/conventions.md.

k_p + k_i/s = K(1 + 1/(T_i s)) gives K = k_p, T_i = k_p/k_i.
k_p + k_d s = K(1 + T_d s) gives K = k_p, T_d = k_d/k_p.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Controller parameterizations",
    "family": "pi-pd-form-conversion-symbolic",
    "axis_a": "A8",
    "axis_b": "B2",
    "axis_c": "C1",
    "axis_d": "D1",
}
CONVENTIONS = {"ideal form": "ideal form"}


def render(seed):
    assert isinstance(seed, int)
    pd = Random(seed).randrange(2) == 1
    if pd:
        par, ideal, ask, names = ("k_{p}+k_{d}s", "K\\left(1+T_{d}s\\right)", "T_{d}",
                                  "$k_{p}$ and $k_{d}$")
        kind = "PD"
    else:
        par, ideal, ask, names = ("k_{p}+\\dfrac{k_{i}}{s}", "K\\left(1+\\dfrac{1}{T_{i}s}\\right)",
                                  "T_{i}", "$k_{p}$ and $k_{i}$")
        kind = "PI"
    prompt = (
        f"A {kind} controller is written in parallel form $C(s)={par}$ and, equivalently, in "
        f"ideal form $C(s)={ideal}$, with all gains positive. Give ${ask}$ as an expression in "
        f"{names}."
    )
    return prompt, pd


def solve_symbolic(pd):
    import sympy as sp

    s, kp, big_k, tc = sp.symbols("s k_p K T", positive=True)
    k2 = sp.Symbol("k_d" if pd else "k_i", positive=True)
    par = kp + k2 * s if pd else kp + k2 / s
    ideal = big_k * (1 + tc * s) if pd else big_k * (1 + 1 / (tc * s))
    coeffs = sp.Poly(sp.expand((par - ideal) * s), s).all_coeffs()
    sol = sp.solve(coeffs, (big_k, tc), dict=True)[0]
    return sp.simplify(sol[tc])


def solve_numeric(pd):
    import sympy as sp

    from verify._lib.answer import numbers_match

    kp = sp.Symbol("k_p", positive=True)
    k2 = sp.Symbol("k_d" if pd else "k_i", positive=True)
    expr = k2 / kp if pd else kp / k2
    for kpv, k2v in ((2.0, 0.5), (0.3, 7.0)):
        tv = float(expr.subs({kp: kpv, k2: k2v}))
        for sv in (0.4j, 1.0 + 2.0j):
            par = kpv + k2v * sv if pd else kpv + k2v / sv
            ideal = kpv * (1 + tv * sv) if pd else kpv * (1 + 1 / (tv * sv))
            assert numbers_match(abs(par - ideal), 0.0, rtol=0, atol=1e-12)
    return sp.simplify(expr)
