"""Reference gain N for unit DC gain under state feedback, matrices given.

Conventions: config/conventions.md.

u = -K x + N r gives the DC gain -C (A - B K)^{-1} B N; set it to 1.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "State feedback with reference scaling",
    "family": "state-feedback-reference-gain",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"DC gain": "DC gain"}

CASES = [
    ((0, 1, -2, -3), (4, 2), (1, 0)),
    ((0, 1, -1, -2), (3, 1), (1, 0)),
    ((0, 1, 0, -1), (2, 1), (2, 0)),
    ((0, 1, -3, -4), (1, 3), (1, 1)),
]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    a, gain, c = CASES[k]
    prompt = (
        "The system $\\dot{x}=Ax+Bu$, $y=Cx$ has $A$ with rows "
        f"$({a[0]},{a[1]})$ and $({a[2]},{a[3]})$, $B=(0,1)^{{T}}$ and $C=({c[0]},{c[1]})$. "
        f"The control is $u=-Kx+Nr$ with the row vector $K=({gain[0]},{gain[1]})$ and a "
        "constant scalar $N$. What value of $N$ makes the closed-loop DC gain from $r$ to $y$ "
        "equal to 1? Give the exact value."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    a, gain, c = CASES[k]
    A = sp.Matrix(2, 2, list(a))
    B = sp.Matrix([0, 1])
    K = sp.Matrix([list(gain)])
    C = sp.Matrix([list(c)])
    acl = A - B * K
    assert all(sp.re(ev) < 0 for ev in acl.eigenvals())
    dc = (-C * acl.inv() * B)[0]
    return sp.nsimplify(1 / dc)


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.signal import step

    from verify._lib.answer import numbers_match

    a, gain, c = CASES[k]
    A = np.array(a, dtype=float).reshape(2, 2)
    B = np.array([[0.0], [1.0]])
    K = np.array([gain], dtype=float)
    C = np.array([c], dtype=float)
    t = np.linspace(0, 60, 60001)
    _, y = step((A - B @ K, B, C, np.zeros((1, 1))), T=t)
    n = 1.0 / y[-1]
    exact = sp.nsimplify(round(n, 9))
    assert numbers_match(n, float(exact), rtol=1e-9, atol=0)
    return exact
