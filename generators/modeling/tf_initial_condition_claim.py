"""True/false: what does a transfer function determine (zero-state vs. free response)?

Conventions: config/conventions.md.

G(s) = Y/U is defined with zero initial state, so it fixes the zero-state response to every input
(true) but not the response from a nonzero initial state (false): xdot = -x + u, y = x and
xdot = -x + u, y = x with a hidden mode have the same G but different free responses.
"""

META = {
    "target_section": "q2",
    "topic": "Scope of transfer-function models",
    "family": "transfer-function-initial-condition-claim",
    "axis_a": "A1",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"initial state": "initial state"}

CLAIMS = (
    ("nonzero", "the transfer function $G(s)=Y(s)/U(s)$ of a linear time-invariant system "
                "determines its output for any input and any nonzero initial state"),
    ("zero", "the transfer function $G(s)=Y(s)/U(s)$ of a linear time-invariant system "
             "determines its output for any input when the initial state is zero"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = f"Claim: {text}. Is the claim true or false? Answer true or false."
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    # Two realizations of G = 1/(s+1): one state, and two states with an unobservable mode.
    a1, b1, c1 = sp.Matrix([[-1]]), sp.Matrix([1]), sp.Matrix([[1]])
    a2, b2, c2 = sp.diag(-1, 2), sp.Matrix([1, 0]), sp.Matrix([[1, 0]])
    a2[0, 1] = 1  # the unstable state x2 feeds x1 but is not driven by u
    g1 = sp.cancel((c1 * (s * sp.eye(1) - a1).inv() * b1)[0])
    g2 = sp.cancel((c2 * (s * sp.eye(2) - a2).inv() * b2)[0])
    assert sp.simplify(g1 - g2) == 0
    if key == "zero":
        return True
    free1 = sp.cancel((c1 * (s * sp.eye(1) - a1).inv() * sp.Matrix([0]))[0])
    free2 = sp.cancel((c2 * (s * sp.eye(2) - a2).inv() * sp.Matrix([0, 1]))[0])
    return sp.simplify(free1 - free2) == 0


def solve_numeric(key):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a2 = np.array([[-1.0, 1.0], [0.0, 2.0]])
    y_free = (np.array([[1.0, 0.0]]) @ expm(a2 * 3.0) @ np.array([0.0, 1.0]))[0]
    assert numbers_match(float(y_free != 0), 1.0, rtol=0, atol=0)
    return key == "zero"
