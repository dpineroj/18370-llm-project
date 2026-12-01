"""Finite zero of a five-node signal flow graph given only as a shuffled list of edges.

Conventions: config/conventions.md (each node signal is the sum of its incoming edge signals;
an edge u -> v with gain G(s) carries G(s) times the signal at u).

Topology (labels fixed, gains drawn per seed, edge order shuffled):
  R->X1: 1, X1->X2: a/(s+b), X2->X3: c, X3->Y: e/s, R->X3: h,
  X2->X1: g1, X3->X2: g2, Y->X3: g3.
Loops L1 = {X1,X2}, L2 = {X2,X3} (shares X2 with L1 and X3 with L3), L3 = {X3,Y}; L1 and
L3 do not touch. Forward paths: R X1 X2 X3 Y (touches every loop) and R X3 Y (misses L1),
so the second path's cofactor is 1 - L1. The numerator of T is proportional to
ac + h(s + b - a g1): the single zero is s = -(b - a g1 + ac/h), and it depends on that
cofactor directly.

Anti-shortcut guards applied in render(seed):
- the zero obtained with cofactor 1 for the bypass path, -(b + ac/h), differs from the true
  zero by at least 5 percent, and so does the zero with the cofactor sign flipped;
- T(s) in lowest terms has exactly one finite zero (no pole-zero cancellation) and a
  stable second-order denominator;
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Zeros from a signal flow graph",
    "family": "signal-flow-edge-list-zero",
    "axis_a": "A2",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {
    "sum of the signals on its incoming edges": "sum of the signals on its incoming edges",
    "times the signal at its tail node": "times the signal at its tail node",
    "4 significant figures": "4 significant figures",
}

NODES = ["X1", "X2", "X3", "Y"]


def _dec(x):
    return format(float(Fraction(x)), "g")


def _rounding_safe(value, sig=4, margin=0.05):
    import math

    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        return False
    return "e" not in f"{value:.{sig}g}"


def _edges(g):
    """(tail, head, kind, numbers): 'gain' (k,), 'lag' (a, b) = a/(s+b), 'int' (e,) = e/s."""
    return [
        ("R", "X1", "gain", ("1",)),
        ("X1", "X2", "lag", (g["a"], g["b"])),
        ("X2", "X3", "gain", (g["c"],)),
        ("X3", "Y", "int", (g["e"],)),
        ("R", "X3", "gain", (g["h"],)),
        ("X2", "X1", "gain", (g["g1"],)),
        ("X3", "X2", "gain", (g["g2"],)),
        ("Y", "X3", "gain", (g["g3"],)),
    ]


def _admissible(g):
    import numpy as np

    f = {k: float(Fraction(v)) for k, v in g.items()}
    true = -(f["b"] - f["a"] * f["g1"] + f["a"] * f["c"] / f["h"])
    slips = [-(f["b"] + f["a"] * f["c"] / f["h"]),
             -(f["b"] + f["a"] * f["g1"] + f["a"] * f["c"] / f["h"])]
    if any(abs(x - true) < 0.05 * abs(true) for x in slips):
        return False
    den = [1 - f["c"] * f["g2"],
           f["b"] - f["a"] * f["g1"] - f["c"] * f["g2"] * f["b"] - f["e"] * f["g3"],
           -f["e"] * f["g3"] * f["b"] + f["a"] * f["g1"] * f["e"] * f["g3"]]
    if abs(den[0]) < 0.05:
        return False
    poles = np.roots(den)
    if np.max(poles.real) > -0.05 or np.min(np.abs(poles - true)) < 0.05:
        return False
    return _rounding_safe(true)


def _edge_text(tail, head, kind, nums):
    def label(n):
        return n if n in ("R", "Y") else f"X_{{{n[1:]}}}"

    if kind == "gain":
        gain = _dec(nums[0])
    elif kind == "lag":
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s+{_dec(nums[1])}}}"
    else:
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s}}"
    return f"$({label(tail)}\\rightarrow {label(head)})$ with gain ${gain}$"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = {
            "a": rng.choice(["1", "2", "3", "4", "5"]),
            "b": rng.choice(["0.5", "1", "2", "3", "4"]),
            "c": rng.choice(["0.5", "1.5", "2", "2.5", "3"]),
            "e": rng.choice(["0.5", "1", "2", "4"]),
            "h": rng.choice(["0.3", "0.7", "1.3", "1.5", "2.5", "3"]),
            "g1": rng.choice(["-0.5", "-1", "-1.5", "-2", "0.25"]),
            "g2": rng.choice(["-0.2", "-0.4", "-0.6", "-1.5"]),
            "g3": rng.choice(["-0.5", "-1", "-2", "-3"]),
        }
        if _admissible(g):
            break
    edges = _edges(g)
    rng.shuffle(edges)
    lines = "\n".join(f"- {_edge_text(*e)}" for e in edges)
    prompt = (
        "A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ "
        "and an output node $Y$. It is given only by the following list of directed edges; "
        "there are no other edges.\n\n"
        f"{lines}\n\n"
        "Each node signal other than $R$ is the sum of the signals on its incoming edges, "
        "and an edge carries its gain times the signal at its tail node. Written in lowest "
        "terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a "
        "single real number to 4 significant figures."
    )
    return prompt, tuple(sorted(g.items()))


def solve_symbolic(params):
    import sympy as sp

    g = dict(params)
    s, r = sp.symbols("s R")
    x = {n: sp.Symbol(n) for n in NODES}
    x["R"] = r
    incoming = {n: 0 for n in NODES}
    for tail, head, kind, nums in _edges(g):
        q = [sp.Rational(v) for v in nums]
        gain = {"gain": q[0], "lag": q[0] / (s + q[-1]), "int": q[0] / s}[kind]
        incoming[head] += gain * x[tail]
    # Gaussian elimination of (I - A(s)) x = b(s) R, then the numerator in lowest terms.
    sol = sp.solve([sp.Eq(x[n], incoming[n]) for n in NODES], [x[n] for n in NODES], dict=True)
    num, den = sp.fraction(sp.cancel(sol[0][x["Y"]] / r))
    assert sp.gcd(num, den).is_number
    zeros = sp.Poly(num, s).all_roots()
    assert len(zeros) == 1
    return zeros[0]


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import eigvals

    from verify._lib.answer import numbers_match

    g = dict(params)
    edges = _edges(g)
    index = {n: i for i, n in enumerate(NODES)}
    dyn = [e for e in edges if e[2] != "gain"]
    n, m = len(NODES), len(dyn)
    static, from_state = np.zeros((n, n)), np.zeros((n, m))
    from_ref, lam, drive = np.zeros((n, 1)), np.zeros((m, m)), np.zeros((m, n))
    for tail, head, kind, nums in edges:
        if kind == "gain":
            target = from_ref[:, 0] if tail == "R" else static[:, index[tail]]
            target[index[head]] += float(Fraction(nums[0]))
    for j, (tail, head, kind, nums) in enumerate(dyn):
        lam[j, j] = -float(Fraction(nums[1])) if kind == "lag" else 0.0
        drive[j, index[tail]] = float(Fraction(nums[0]))
        from_state[index[head], j] = 1.0
    solve = np.linalg.inv(np.eye(n) - static)
    a_mat = lam + drive @ solve @ from_state
    b_mat = drive @ solve @ from_ref
    c_mat = (solve @ from_state)[index["Y"] : index["Y"] + 1]
    d_mat = (solve @ from_ref)[index["Y"] : index["Y"] + 1]
    # Independent route: finite generalized eigenvalues of the Rosenbrock system pencil.
    pencil = np.block([[a_mat, b_mat], [c_mat, d_mat]])
    mass = np.zeros_like(pencil)
    mass[:m, :m] = np.eye(m)
    vals = eigvals(pencil, mass)
    finite = [v for v in vals if np.isfinite(v) and abs(v) < 1e6]
    assert len(finite) == 1 and abs(finite[0].imag) < 1e-9
    zero = finite[0].real
    gain = (d_mat + c_mat @ np.linalg.solve(zero * np.eye(m) - a_mat, b_mat)).item()
    assert numbers_match(gain, 0.0, rtol=0, atol=1e-9)
    return zero
