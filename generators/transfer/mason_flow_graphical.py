"""Transfer function of a signal-flow graph given as an edge list (Mason's rule).

Conventions: config/conventions.md. Graphical-reasoning pilot (text-only graph).
"""

META = {
    "target_section": "q3",
    "topic": "Signal-flow graph reduction",
    "family": "mason-edge-list-graphical",
    "axis_a": "A2",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D4",
}
CONVENTIONS = {
    "sum of the signals": "each node value equals the sum of its incoming branch signals",
    "single reduced fraction": "numerator and denominator with no common factor",
}

EDGES = (
    ("n1", "n2", "1"),
    ("n2", "n3", "1/(s+1)"),
    ("n3", "n4", "2/s"),
    ("n4", "n5", "1/(s+2)"),
    ("n5", "n6", "4"),
    ("n6", "n2", "-1"),
    ("n5", "n3", "-2"),
    ("n2", "n4", "1"),
)


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A signal-flow graph has nodes n1 to n6. The input R is applied at node n1 (n1 = R) "
        r"and the output is Y = n6. Its directed branches, written from -> to: gain, are "
        r"n1 -> n2: 1; n2 -> n3: $1/(s+1)$; n3 -> n4: $2/s$; n4 -> n5: $1/(s+2)$; "
        r"n5 -> n6: 4; n6 -> n2: $-1$; n5 -> n3: $-2$; n2 -> n4: 1. Every node other "
        r"than n1 takes the sum of the signals on its incoming branches. Give $Y(s)/R(s)$ "
        r"as a single reduced fraction in $s$.",
        EDGES,
    )


def _gains(edges):
    import sympy as sp

    s = sp.Symbol("s")
    return {(a, b): sp.sympify(g, locals={"s": s}) for a, b, g in edges}


def solve_symbolic(edges):
    import itertools

    import sympy as sp

    # Mason's gain formula by explicit enumeration of paths and loops.
    g = _gains(edges)
    succ = {}
    for a, b in g:
        succ.setdefault(a, []).append(b)

    def paths(node, goal, seen):
        if node == goal:
            yield [node]
            return
        for nxt in succ.get(node, []):
            if nxt not in seen:
                for rest in paths(nxt, goal, seen | {nxt}):
                    yield [node, *rest]

    def gain(nodes, closed=False):
        seq = nodes + ([nodes[0]] if closed else [])
        return sp.prod([g[(a, b)] for a, b in zip(seq, seq[1:], strict=False)])

    loops, seen_sets = [], set()
    for start in sorted({a for a, _ in g}):
        for nxt in succ.get(start, []):
            for p in paths(nxt, start, {nxt}):
                cyc = [start, *p[:-1]]
                key = frozenset(zip(cyc, cyc[1:] + cyc[:1], strict=True))
                if key not in seen_sets:
                    seen_sets.add(key)
                    loops.append((set(cyc), gain(cyc, closed=True)))

    def delta(excluded):
        usable = [lp for lp in loops if not (lp[0] & excluded)]
        total = sp.Integer(1)
        for r in range(1, len(usable) + 1):
            for combo in itertools.combinations(usable, r):
                sets = [c[0] for c in combo]
                if all(not (x & y) for x, y in itertools.combinations(sets, 2)):
                    total += (-1) ** r * sp.prod([c[1] for c in combo])
        return total

    forward = list(paths("n1", "n6", {"n1"}))
    num = sum(gain(p) * delta(set(p)) for p in forward)
    return sp.factor(sp.cancel(num / delta(set())))


def solve_numeric(edges):
    import sympy as sp

    from verify._lib.answer import numbers_match

    # Independent route: solve the node equations as a linear system.
    g = _gains(edges)
    names = ["n1", "n2", "n3", "n4", "n5", "n6"]
    x = dict(zip(names, sp.symbols("x1:7"), strict=True))
    r = sp.Symbol("r")
    eqs = [sp.Eq(x["n1"], r)]
    for node in names[1:]:
        eqs.append(sp.Eq(x[node], sum(gain * x[a] for (a, b), gain in g.items() if b == node)))
    sol = sp.solve(eqs, list(x.values()), dict=True)[0]
    tf = sp.factor(sp.cancel(sol[x["n6"]] / r))
    s = sp.Symbol("s")
    assert numbers_match(complex(tf.subs(s, 1)).imag, 0.0, atol=1e-12, rtol=0)
    return tf
