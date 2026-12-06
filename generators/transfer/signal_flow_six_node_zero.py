"""Rightmost zero of a six-node signal flow graph with a dynamic bypass cofactor.

Conventions: config/conventions.md (each node signal is the sum of its incoming edge signals;
an edge u -> v with gain G(s) carries G(s) times the signal at u).

Topology (labels fixed, gains drawn per seed, edge order shuffled):
  R->X1: 1, X1->X2: a1/(s+b1), X2->X3: k2, X3->X4: a3/(s+b3), X4->Y: k4, X1->X4: h,
  X2->X1: f1, X3->X2: f2/(s+c), Y->X4: f3.
Loops L1 = {X1,X2}, L2 = {X2,X3} (dynamic), L3 = {X4,Y}; L1 touches L2, L3 touches neither.
Forward paths: R X1 X2 X3 X4 Y (touches every loop) and R X1 X4 Y (misses L2 only), so
the numerator of T over (s+b1)(s+b3)(s+c) is
  a1 k2 a3 k4 (s+c) + h k4 (s + c - k2 f2)(s+b1)(s+b3),
a cubic whose zeros depend on the dynamic cofactor 1 - k2 f2/(s+c).

Anti-shortcut guards applied in render(seed):
- the rightmost zero is real and at least 0.3 to the right of every other zero (real part);
- it differs by at least 5 percent from the rightmost zero obtained with cofactor 1 for the
  bypass path and with cofactor 1 - L1 - L2 (a touching loop wrongly kept);
- T(s) in lowest terms keeps all three zeros (no pole-zero cancellation);
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Zeros of a six-node signal flow graph",
    "family": "signal-flow-six-node-rightmost-zero",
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

NODES = ["X1", "X2", "X3", "X4", "Y"]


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
    """(tail, head, kind, numbers): 'gain' (k,), 'lag' (a, b) = a/(s+b)."""
    return [
        ("R", "X1", "gain", ("1",)),
        ("X1", "X2", "lag", (g["a1"], g["b1"])),
        ("X2", "X3", "gain", (g["k2"],)),
        ("X3", "X4", "lag", (g["a3"], g["b3"])),
        ("X4", "Y", "gain", (g["k4"],)),
        ("X1", "X4", "gain", (g["h"],)),
        ("X2", "X1", "gain", (g["f1"],)),
        ("X3", "X2", "lag", (g["f2"], g["c"])),
        ("Y", "X4", "gain", (g["f3"],)),
    ]


def _zeros(g, cofactor):
    """Zeros of a1 k2 a3 k4 (s+c) + h k4 Q(s) (s+b1)(s+b3), Q from the bypass cofactor."""
    import numpy as np

    f = {k: float(Fraction(v)) for k, v in g.items()}
    lag1, lag3 = np.poly1d([1, f["b1"]]), np.poly1d([1, f["b3"]])
    sc = np.poly1d([1, f["c"]])
    if cofactor == "true":
        q = sc - f["k2"] * f["f2"]
    elif cofactor == "one":
        q = sc
    else:  # cofactor 1 - L1 - L2, a touching loop wrongly kept; over (s+b1)(s+c):
        bracket = sc * lag1 - f["a1"] * f["f1"] * sc - f["k2"] * f["f2"] * lag1
        num = f["a1"] * f["k2"] * f["a3"] * f["k4"] * sc + f["h"] * f["k4"] * bracket * lag3
        return np.roots(num.coeffs)
    num = f["a1"] * f["k2"] * f["a3"] * f["k4"] * sc + f["h"] * f["k4"] * q * lag1 * lag3
    return np.roots(num.coeffs)


def _rightmost(roots):
    import numpy as np

    order = np.argsort(-roots.real)
    return roots[order[0]], roots[order[1:]]


def _admissible(g):
    import numpy as np

    zs = _zeros(g, "true")
    top, rest = _rightmost(zs)
    if abs(top.imag) > 1e-9 or np.max(rest.real) > top.real - 0.3:
        return False
    true = top.real
    for slip in ("one", "touching"):
        alt = _rightmost(_zeros(g, slip))[0]
        if abs(alt - true) < 0.05 * abs(true):
            return False
    poles = [-float(Fraction(g[k])) for k in ("b1", "b3", "c")]
    if min(abs(z - p) for z in zs for p in poles) < 0.05:
        return False
    return _rounding_safe(true)


def _edge_text(tail, head, kind, nums):
    def label(n):
        return n if n in ("R", "Y") else f"X_{{{n[1:]}}}"

    if kind == "gain":
        gain = _dec(nums[0])
    else:
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s+{_dec(nums[1])}}}"
    return f"$({label(tail)}\\rightarrow {label(head)})$ with gain ${gain}$"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = {
            "a1": rng.choice(["1", "2", "3", "4", "5"]),
            "b1": rng.choice(["0.5", "1", "2", "3"]),
            "k2": rng.choice(["0.5", "1.5", "2", "2.5"]),
            "a3": rng.choice(["1", "2", "4", "6"]),
            "b3": rng.choice(["1", "4", "5", "8"]),
            "k4": rng.choice(["0.5", "1", "2", "3"]),
            "h": rng.choice(["-0.4", "-0.8", "-1.5", "0.6", "1.2"]),
            "f1": rng.choice(["-0.5", "-1", "-1.5", "0.25"]),
            "f2": rng.choice(["-1", "-2", "-3", "1.5", "2.5"]),
            "c": rng.choice(["0.5", "2", "3", "6"]),
            "f3": rng.choice(["-0.5", "-1", "-2"]),
        }
        if _admissible(g):
            break
    edges = _edges(g)
    rng.shuffle(edges)
    lines = "\n".join(f"- {_edge_text(*e)}" for e in edges)
    prompt = (
        "A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$, "
        "$X_{4}$ and an output node $Y$. It is given only by the following list of directed "
        "edges; there are no other edges.\n\n"
        f"{lines}\n\n"
        "Each node signal other than $R$ is the sum of the signals on its incoming edges, "
        "and an edge carries its gain times the signal at its tail node. Written in lowest "
        "terms, $T(s)=Y(s)/R(s)$ has three finite zeros, and the one with the largest real "
        "part is real. Find that zero. Give it as a single real number to 4 significant "
        "figures."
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
        gain = q[0] if kind == "gain" else q[0] / (s + q[1])
        incoming[head] += gain * x[tail]
    sol = sp.solve([sp.Eq(x[n], incoming[n]) for n in NODES], [x[n] for n in NODES], dict=True)
    num, den = sp.fraction(sp.cancel(sol[0][x["Y"]] / r))
    assert sp.gcd(num, den).is_number
    zeros = sp.Poly(num, s).all_roots()
    assert len(zeros) == 3
    real = [z for z in zeros if z.is_real]
    top = max(real, key=lambda z: float(z))
    assert all(float(sp.re(z)) < float(top) - 0.29 for z in zeros if z != top)
    return top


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
    for j, (tail, head, _kind, nums) in enumerate(dyn):
        lam[j, j] = -float(Fraction(nums[1]))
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
    assert len(finite) == 3
    finite.sort(key=lambda v: -v.real)
    assert abs(finite[0].imag) < 1e-9 and finite[1].real < finite[0].real - 0.29
    zero = finite[0].real
    gain = (d_mat + c_mat @ np.linalg.solve(zero * np.eye(m) - a_mat, b_mat)).item()
    assert numbers_match(gain, 0.0, rtol=0, atol=1e-9)
    return zero


