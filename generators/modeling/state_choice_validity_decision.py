"""Is a proposed pair of variables a valid state vector for y'' + y = u?

Conventions: config/conventions.md.

A valid state must be an invertible linear function of (y, y'). (y, y'), (y, y + y') are valid;
(y, 2y) and (y', 3y') are not (rank 1).
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Choosing state variables",
    "family": "state-choice-validity-decision",
    "axis_a": "A1",
    "axis_b": "B3",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"state vector": "state vector"}

# rows express each candidate state in the basis (y, ydot)
CASES = (
    ("(y,\\;2y)", ((1, 0), (2, 0))),
    ("(y,\\;\\dot y)", ((1, 0), (0, 1))),
    ("(y,\\;y+\\dot y)", ((1, 0), (1, 1))),
    ("(\\dot y,\\;3\\dot y)", ((0, 1), (0, 3))),
    ("(y-\\dot y,\\;y+\\dot y)", ((1, -1), (1, 1))),
)


def render(seed):
    assert isinstance(seed, int)
    text, m = CASES[Random(seed).randrange(len(CASES))]
    prompt = (
        f"For the system $\\ddot y+y=u$, is $x={text}$ a valid choice of state vector, meaning "
        "that its value at any time, together with the input from then on, determines all "
        "future behavior? Answer true or false."
    )
    return prompt, m


def solve_symbolic(m):
    import sympy as sp

    return sp.Matrix(m).rank() == 2


def solve_numeric(m):
    import numpy as np
    from scipy.integrate import solve_ivp

    from verify._lib.answer import numbers_match

    mat = np.array(m, float)
    # Two different (y, ydot) initial states that map to the same x are indistinguishable by x.
    null = np.linalg.svd(mat)[2][-1]
    s0 = np.array([1.0, 0.5])
    s1 = s0 + null
    same_x = np.allclose(mat @ s0, mat @ s1)
    futures = []
    for st in (s0, s1):
        sol = solve_ivp(lambda _t, z: [z[1], -z[0]], (0, 2), st, rtol=1e-10, atol=1e-12)
        futures.append(sol.y[0, -1])
    differ = abs(futures[0] - futures[1]) > 1e-6
    assert numbers_match(float(np.isfinite(futures).all()), 1.0, rtol=0, atol=0)
    return not (same_x and differ)
