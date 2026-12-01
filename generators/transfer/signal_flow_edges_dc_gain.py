"""DC gain of a six-node signal flow graph given only as a shuffled list of directed edges.

Conventions: config/conventions.md (each node signal is the sum of its incoming edge signals;
an edge u -> v with gain G(s) carries G(s) times the signal at u).

Topology (labels fixed, gains drawn per seed, edge order shuffled):
  R->X1: 1, X1->X2: a1/(s+b1), X2->X3: k2, X3->X4: a3/(s+b3), X4->Y: k4, X1->X4: h,
  X2->X1: f1, X3->X2: f2, Y->X4: f3.
Loops L1 = {X1,X2}, L2 = {X2,X3} (shares X2 with L1), L3 = {X4,Y} (touches neither).
Forward paths: R X1 X2 X3 X4 Y (touches every loop) and R X1 X4 Y (misses L2), so the
second path's cofactor is 1 - L2.

Anti-shortcut guards applied in render(seed):
- the true T(0) differs by at least 2 percent from each of three Mason slips: cofactor
  1 for the bypass path, adding the touching pair L1*L2 to the determinant, and dropping
  the non-touching pairs;
- the closed loop is stable (all poles of the realization in the open left half-plane), so
  T(0) is the steady-state gain;
- the answer is at least 5 percent of a last-digit step from a rounding boundary.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Signal flow graph reduction",
    "family": "signal-flow-edge-list-dc-gain",
    "axis_a": "A1",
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
    """(tail, head, kind, numbers): kind 'gain' (k,) or 'lag' (a, b) for a/(s+b)."""
    return [
        ("R", "X1", "gain", ("1",)),
        ("X1", "X2", "lag", (g["a1"], g["b1"])),
        ("X2", "X3", "gain", (g["k2"],)),
        ("X3", "X4", "lag", (g["a3"], g["b3"])),
        ("X4", "Y", "gain", (g["k4"],)),
        ("X1", "X4", "gain", (g["h"],)),
        ("X2", "X1", "gain", (g["f1"],)),
        ("X3", "X2", "gain", (g["f2"],)),
        ("Y", "X4", "gain", (g["f3"],)),
    ]


def _dc_variants(g):
    """True Mason DC gain and three classic slips, all at s = 0, as floats."""
    f = {k: float(Fraction(v)) for k, v in g.items()}
    l1 = f["a1"] / f["b1"] * f["f1"]
    l2 = f["k2"] * f["f2"]
    l3 = f["k4"] * f["f3"]
    p1 = f["a1"] / f["b1"] * f["k2"] * f["a3"] / f["b3"] * f["k4"]
    p2 = f["h"] * f["k4"]
    delta = 1 - l1 - l2 - l3 + l1 * l3 + l2 * l3
    true = (p1 + p2 * (1 - l2)) / delta
    slips = [
        (p1 + p2) / delta,
        (p1 + p2 * (1 - l2)) / (delta + l1 * l2),
        (p1 + p2 * (1 - l2)) / (1 - l1 - l2 - l3),
    ]
    return true, slips


def _realization(g):
    """State-space (A, B, C, D) of the graph: one state per lag edge."""
    import numpy as np

    edges = _edges(g)
    index = {n: i for i, n in enumerate(NODES)}
    lags = [e for e in edges if e[2] == "lag"]
    n, m = len(NODES), len(lags)
    static = np.zeros((n, n))
    from_state = np.zeros((n, m))
    from_ref = np.zeros((n, 1))
    lam = np.zeros((m, m))
    drive = np.zeros((m, n))
    for tail, head, kind, nums in edges:
        if kind == "gain":
            k = float(Fraction(nums[0]))
            if tail == "R":
                from_ref[index[head], 0] += k
            else:
                static[index[head], index[tail]] += k
    for j, (tail, head, _, (a, b)) in enumerate(lags):
        lam[j, j] = -float(Fraction(b))
        drive[j, index[tail]] = float(Fraction(a))
        from_state[index[head], j] = 1.0
    solve = np.linalg.inv(np.eye(n) - static)
    a_mat = lam + drive @ solve @ from_state
    b_mat = drive @ solve @ from_ref
    c_mat = (solve @ from_state)[index["Y"] : index["Y"] + 1]
    d_mat = (solve @ from_ref)[index["Y"] : index["Y"] + 1]
    return a_mat, b_mat, c_mat, d_mat


def _admissible(g):
    import numpy as np

    true, slips = _dc_variants(g)
    if any(abs(x - true) < 0.02 * abs(true) for x in slips):
        return False
    a_mat, *_ = _realization(g)
    if np.max(np.linalg.eigvals(a_mat).real) > -0.05:
        return False
    return _rounding_safe(true)


def _edge_text(tail, head, kind, nums):
    name = {"R": "R", "Y": "Y"}.get(tail, f"X_{{{tail[1:]}}}")
    dest = {"R": "R", "Y": "Y"}.get(head, f"X_{{{head[1:]}}}")
    if kind == "gain":
        gain = _dec(nums[0])
    else:
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s+{_dec(nums[1])}}}"
    return f"$({name}\\rightarrow {dest})$ with gain ${gain}$"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = {
            "a1": rng.choice(["1", "2", "3", "4", "5"]),
            "b1": rng.choice(["1", "2", "4", "5"]),
            "k2": rng.choice(["0.5", "1.5", "2", "2.5", "3"]),
            "a3": rng.choice(["1", "2", "3", "6"]),
            "b3": rng.choice(["1", "2", "3", "4"]),
            "k4": rng.choice(["0.5", "1", "1.5", "2", "3"]),
            "h": rng.choice(["0.5", "0.8", "1.2", "2", "3"]),
            "f1": rng.choice(["-0.5", "-1", "-2", "0.25"]),
            "f2": rng.choice(["-0.4", "-0.6", "-1.5", "0.2"]),
            "f3": rng.choice(["-0.5", "-1.5", "-2", "0.3"]),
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
        "and an edge carries its gain times the signal at its tail node. Let "
        "$T(s)=Y(s)/R(s)$; the closed loop is stable. Find the DC gain $T(0)$. Give $T(0)$ as "
        "a single number to 4 significant figures."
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
    # Gaussian elimination of (I - A(s)) x = b(s) R.
    sol = sp.solve([sp.Eq(x[n], incoming[n]) for n in NODES], [x[n] for n in NODES], dict=True)
    transfer = sp.cancel(sol[0][x["Y"]] / r)
    return sp.nsimplify(transfer.subs(s, 0))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a_mat, b_mat, c_mat, d_mat = _realization(dict(params))
    assert np.max(np.linalg.eigvals(a_mat).real) < 0
    dc = (d_mat - c_mat @ np.linalg.solve(a_mat, b_mat)).item()
    # Cross-check against a small-s frequency evaluation of the same realization.
    s = 1e-9j
    near = (d_mat + c_mat @ np.linalg.solve(s * np.eye(len(a_mat)) - a_mat, b_mat)).item()
    assert numbers_match(near.real, dc, rtol=1e-6, atol=0)
    return dc
