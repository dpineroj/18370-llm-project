"""Steady-state true ramp error of a loop given only as a shuffled signal-flow edge list.

Conventions: config/conventions.md (each node signal is the sum of its incoming edge signals;
an edge u -> v with gain G(s) carries G(s) times the signal at u; zero initial conditions).

Hidden structure (node names are neutral in the prompt and the edges are shuffled):
  E = R - M                 (summing junction; M is the sensor output)
  I = (ki/s) E              (integral branch)
  D = kd E + W, W = -(p/s) D (local loop: D = kd s/(s+p) E, a filtered derivative)
  U = kp E + I + D + f R    (static feedforward f from the reference)
  Y = a/(s+b) U             (plant)
  M = c/(s+c) Y             (sensor lag, DC gain 1)
The controller integrates the measured error, so T(0) = Y/R(0) = 1 and the ramp error
lim (r - y) = lim_{s->0} (1 - T(s))/s is finite. Three steps are each easy to slip:
- the feedforward path R -> U -> Y misses the local loop {D, W}, so its Mason cofactor is
  1 + p/s, not 1 (dropping it makes T(0) != 1 or changes the answer);
- the question asks for the true error r - y, not the measured error r - m;
- the answer needs the first-order term of T at s = 0, where kp, the derivative filter, the
  feedforward and the sensor lag all enter.

Anti-shortcut guards applied in render(seed):
- the closed loop is stable with every pole real part <= -0.05;
- the answer differs by at least 5 percent from the measured-error value, from the value
  with cofactor 1 on the feedforward path (when that one is finite), and from the textbook
  1/Kv with Kv = ki a/b;
- the answer is at least 5 percent of a last-digit step from a rounding boundary, and its
  magnitude lies in [0.01, 100].
"""

import math
from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Steady-state ramp error from a signal flow graph",
    "family": "edge-list-ramp-true-error",
    "axis_a": "A3",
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

ROLES = ["E", "I", "D", "W", "U", "Y", "M"]


def _dec(x):
    return format(float(Fraction(x)), "g")


def _edges(g):
    """(tail, head, kind, numbers): 'gain' (k,), 'lag' (a, b) = a/(s+b), 'int' (k,) = k/s."""
    return [
        ("R", "E", "gain", ("1",)),
        ("M", "E", "gain", ("-1",)),
        ("E", "U", "gain", (g["kp"],)),
        ("E", "I", "int", (g["ki"],)),
        ("I", "U", "gain", ("1",)),
        ("E", "D", "gain", (g["kd"],)),
        ("D", "U", "gain", ("1",)),
        ("D", "W", "int", (str(-Fraction(g["p"])),)),
        ("W", "D", "gain", ("1",)),
        ("R", "U", "gain", (g["f"],)),
        ("U", "Y", "lag", (g["a"], g["b"])),
        ("Y", "M", "lag", (g["c"], g["c"])),
    ]


def _transfer(g, measured=False, cofactor_one=False):
    """Exact Y/R (or M/R) by eliminating the node equations; optional Mason slip."""
    import sympy as sp

    s = sp.Symbol("s")
    x = {n: sp.Symbol(n) for n in ROLES}
    x["R"] = sp.Integer(1)
    incoming = {n: 0 for n in ROLES}
    gains = {}
    for tail, head, kind, nums in _edges(g):
        q = [sp.Rational(v) for v in nums]
        gain = {"gain": q[0], "lag": q[0] / (s + q[-1]), "int": q[0] / s}[kind]
        incoming[head] += gain * x[tail]
        gains[(tail, head)] = gain
    sol = sp.solve([sp.Eq(x[n], incoming[n]) for n in ROLES], [x[n] for n in ROLES], dict=True)
    t = sp.cancel(sol[0][x["M" if measured else "Y"]])
    if cofactor_one:
        # Mason: T = sum P_k D_k / Delta, Delta = det(I - G). The feedforward path
        # R -> U -> Y has cofactor 1 - L, L = (D->W)(W->D); the slip uses cofactor 1.
        n = len(ROLES)
        mat = sp.eye(n)
        for (tail, head), gain in gains.items():
            if tail != "R":
                mat[ROLES.index(head), ROLES.index(tail)] -= gain
        delta = sp.cancel(mat.det())
        path = gains[("R", "U")] * gains[("U", "Y")]
        loop = gains[("D", "W")] * gains[("W", "D")]
        t = sp.cancel(t + path * loop / delta)  # replaces (1 - L) by 1
    return s, t


def _ramp_error(s, t):
    import sympy as sp

    if sp.simplify(t.subs(s, 0) - 1) != 0:
        return None
    return sp.limit((1 - t) / s, s, 0)


def _poles(g):
    import numpy as np
    import sympy as sp

    s, t = _transfer(g)
    den = sp.Poly(sp.fraction(t)[1], s).all_coeffs()
    return np.roots([float(c) for c in den])


def _rounding_safe(value, sig=4, margin=0.05):
    if not math.isfinite(value) or value == 0:
        return False
    exponent = math.floor(math.log10(abs(value))) - sig + 1
    scaled = abs(value) / 10.0**exponent
    return abs(scaled - math.floor(scaled) - 0.5) >= margin and "e" not in f"{value:.{sig}g}"


def _admissible(g):
    if max(_poles(g).real) > -0.05:
        return False
    s, t = _transfer(g)
    true = _ramp_error(s, t)
    if true is None:
        return False
    true = float(true)
    if not 0.01 <= abs(true) <= 100 or not _rounding_safe(true):
        return False
    slips = [float(_ramp_error(*_transfer(g, measured=True)))]
    alt = _ramp_error(*_transfer(g, cofactor_one=True))
    if alt is not None:
        slips.append(float(alt))
    kv = float(Fraction(g["ki"]) * Fraction(g["a"]) / Fraction(g["b"]))
    slips.append(1 / kv)
    return all(abs(x - true) >= 0.05 * abs(true) for x in slips)


def _edge_text(tail, head, kind, nums, names):
    if kind == "gain":
        gain = _dec(nums[0])
    elif kind == "lag":
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s+{_dec(nums[1])}}}"
    else:
        gain = f"\\dfrac{{{_dec(nums[0])}}}{{s}}"
    return f"$({names[tail]}\\rightarrow {names[head]})$ with gain ${gain}$"


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        g = {
            "kp": rng.choice(["1", "2", "3", "4"]),
            "ki": rng.choice(["0.5", "1", "2", "3"]),
            "kd": rng.choice(["0.2", "0.5", "1"]),
            "p": rng.choice(["5", "10", "20"]),
            "f": rng.choice(["0.2", "0.5", "1", "1.5"]),
            "a": rng.choice(["1", "2", "4"]),
            "b": rng.choice(["0.5", "1", "2"]),
            "c": rng.choice(["2", "5", "10"]),
        }
        if _admissible(g):
            break
    labels = list(range(1, 7))
    rng.shuffle(labels)
    hidden = ["E", "I", "D", "W", "U", "M"]
    names = {"R": "R", "Y": "Y"} | {h: f"X_{{{k}}}" for h, k in zip(hidden, labels, strict=True)}
    edges = _edges(g)
    rng.shuffle(edges)
    lines = "\n".join(f"- {_edge_text(*e, names)}" for e in edges)
    prompt = (
        "A feedback system is described by a signal flow graph with a source node $R$, "
        "internal nodes $X_{1},\\dots,X_{6}$ and an output node $Y$. It is given only by the "
        "following list of directed edges; there are no other edges.\n\n"
        f"{lines}\n\n"
        "Each node signal other than $R$ is the sum of the signals on its incoming edges, and "
        "an edge carries its gain times the signal at its tail node. All initial conditions "
        "are zero, time is in seconds, and the closed loop is stable. The reference is the "
        "unit ramp $r(t)=t$ for $t\\geq 0$ applied at $R$. Find "
        "$\\lim_{t\\to\\infty}\\left(r(t)-y(t)\\right)$, where $y(t)$ is the signal at $Y$. Give "
        "it as a single real number to 4 significant figures."
    )
    return prompt, tuple(sorted(g.items()))


def solve_symbolic(params):
    g = dict(params)
    s, t = _transfer(g)
    value = _ramp_error(s, t)
    assert value is not None
    return value


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    g = dict(params)
    # Independent route: a state-space realization of the graph, then T(0) = D - C A^-1 B and
    # lim (1 - T(s))/s = -T'(0) = C A^-2 B (A Hurwitz), all in floating point.
    edges = _edges(g)
    nodes = ROLES
    index = {n: i for i, n in enumerate(nodes)}
    dyn = [e for e in edges if e[2] != "gain"]
    n, m = len(nodes), len(dyn)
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
    assert np.max(np.linalg.eigvals(a_mat).real) < 0
    inv = np.linalg.inv(a_mat)
    dc = (d_mat - c_mat @ inv @ b_mat).item()
    assert numbers_match(dc, 1.0, rtol=0, atol=1e-9)
    return (c_mat @ inv @ inv @ b_mat).item()
