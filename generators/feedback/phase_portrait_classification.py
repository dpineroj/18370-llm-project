"""Classify the equilibrium of a 2D linear system (node, saddle, focus, center).

Conventions: config/conventions.md.

By the eigenvalues of A: real same sign -> node (stable if negative); real opposite signs ->
saddle; complex with nonzero real part -> focus (stable if negative); purely imaginary -> center.
Seeds construct each class with integer entries.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Phase-plane classification",
    "family": "linear-equilibrium-type-classification",
    "axis_a": "A10",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
    "choices": ("stable node", "unstable node", "saddle", "stable focus", "unstable focus",
                "center"),
}
CONVENTIONS = {"stable focus": "stable focus"}

MATS = (
    [[-3, 1], [0, -1]], [[2, 1], [1, 2]], [[1, 2], [3, 2]], [[-1, -4], [2, -1]],
    [[1, -3], [3, 1]], [[0, 2], [-8, 0]], [[-2, 1], [1, -2]], [[2, 5], [-1, 0]],
)


def _row(coefs):
    parts = []
    for c, v in zip(coefs, ("x_{1}", "x_{2}"), strict=True):
        if c == 0:
            continue
        mag = "" if abs(c) == 1 else str(abs(c))
        parts.append(("-" if c < 0 else ("+" if parts else "")) + mag + v)
    return "".join(parts) or "0"


def render(seed):
    assert isinstance(seed, int)
    a = MATS[seed % len(MATS)]
    if Random(seed).randrange(2):
        a = [[a[1][1], a[1][0]], [a[0][1], a[0][0]]]  # relabel the states
    prompt = (
        f"Classify the equilibrium at the origin of $\\dot x_{{1}}={_row(a[0])}$, "
        f"$\\dot x_{{2}}={_row(a[1])}$ as a stable node, unstable node, saddle, stable focus, "
        "unstable focus, or center. Answer with exactly one of: stable node, unstable node, "
        "saddle, stable focus, unstable focus, center."
    )
    return prompt, tuple(map(tuple, a))


def solve_symbolic(a):
    import sympy as sp

    m = sp.Matrix(a)
    tr, det = m.trace(), m.det()
    disc = tr**2 - 4 * det
    if det < 0:
        return "saddle"
    if disc >= 0:
        return "stable node" if tr < 0 else "unstable node"
    if tr == 0:
        return "center"
    return "stable focus" if tr < 0 else "unstable focus"


def solve_numeric(a):
    import numpy as np

    from verify._lib.answer import numbers_match

    ev = np.linalg.eigvals(np.array(a, dtype=float))
    if np.max(np.abs(ev.imag)) > 1e-9:
        if numbers_match(float(ev[0].real), 0.0, rtol=0, atol=1e-9):
            return "center"
        return "stable focus" if ev[0].real < 0 else "unstable focus"
    if ev[0].real * ev[1].real < 0:
        return "saddle"
    return "stable node" if np.max(ev.real) < 0 else "unstable node"
