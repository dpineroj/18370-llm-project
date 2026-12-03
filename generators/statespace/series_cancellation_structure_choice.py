"""Series connection with a pole-zero cancellation: which property is lost?

Conventions: config/conventions.md.

u -> G1 -> G2 -> y. If a zero of the upstream block cancels a pole of the downstream block, that
mode of G2 is never excited: controllable fails, observable holds. If a pole of the upstream block
is cancelled by a zero of the downstream block, that mode is invisible at y: observable fails.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Pole-zero cancellation in series connections",
    "family": "series-cancellation-structure-choice",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D1",
    "choices": ("controllable and observable", "controllable but not observable",
                "observable but not controllable", "neither"),
}
CONVENTIONS = {"minimal realization": "minimal realization"}


def _blocks(params):
    zero_first, a, b = params
    lead = (f"\\dfrac{{s+{a}}}{{s+{b}}}", f"\\dfrac{{1}}{{s+{a}}}")
    return lead if zero_first else lead[::-1]


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    zero_first = rng.randrange(2) == 1
    a = rng.choice([1, 2])
    b = rng.choice([3, 4, 5])
    g1, g2 = _blocks((zero_first, a, b))
    prompt = (
        f"Two first-order blocks are connected in series: the input $u$ drives "
        f"$G_{{1}}(s)={g1}$, whose output drives $G_{{2}}(s)={g2}$, whose output is $y$. The "
        "series system is realized with two states, one state from a minimal realization of "
        "each block. Is this two-state realization controllable from $u$ and observable from "
        "$y$? Answer with exactly one of: controllable and observable, controllable but not "
        "observable, observable but not controllable, neither."
    )
    return prompt, (zero_first, a, b)


def _matrices(params, lib):
    """State-space of the series system; x1 belongs to G1, x2 to G2."""
    zero_first, a, b = params
    if zero_first:
        # G1 = 1 + (a - b)/(s + b); G2 = 1/(s + a).
        A = lib([[-b, 0], [a - b, -a]])
        B = lib([[1], [1]])
        C = lib([[0, 1]])
    else:
        # G1 = 1/(s + a); G2 = 1 + (a - b)/(s + b).
        A = lib([[-a, 0], [1, -b]])
        B = lib([[1], [0]])
        C = lib([[1, a - b]])
    return A, B, C


def _label(ctrb, obsv):
    return {(True, True): "controllable and observable",
            (True, False): "controllable but not observable",
            (False, True): "observable but not controllable",
            (False, False): "neither"}[(ctrb, obsv)]


def solve_symbolic(params):
    import sympy as sp

    A, B, C = _matrices(params, sp.Matrix)
    s = sp.Symbol("s")
    zero_first, a, b = params
    tf = sp.cancel((C * (s * sp.eye(2) - A).inv() * B)[0])
    expected = sp.cancel((s + a) / (s + b) / (s + a))
    assert sp.simplify(tf - expected) == 0
    ctrb = sp.Matrix.hstack(B, A * B).rank() == 2
    obsv = sp.Matrix.vstack(C, C * A).rank() == 2
    return _label(ctrb, obsv)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    A, B, C = _matrices(params, lambda m: np.array(m, dtype=float))
    _, a, b = params
    eig = sorted(np.linalg.eigvals(A).real)
    assert numbers_match(eig[0], -b, rtol=1e-12, atol=0)
    assert numbers_match(eig[1], -a, rtol=1e-12, atol=0)
    # PBH tests at each eigenvalue.
    ctrb = obsv = True
    for lam in np.linalg.eigvals(A):
        m = lam * np.eye(2) - A
        ctrb &= np.linalg.matrix_rank(np.hstack([m, B]), tol=1e-9) == 2
        obsv &= np.linalg.matrix_rank(np.vstack([m, C]), tol=1e-9) == 2
    return _label(bool(ctrb), bool(obsv))
