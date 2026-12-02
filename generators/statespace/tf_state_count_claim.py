"""True/false: must realizations of the same transfer function have the same state dimension?

Conventions: config/conventions.md.

No: 1/(s+1) is realized by xdot = -x + u, y = x, and by a 2-state model with an extra
unobservable mode (false). Minimal realizations do all share the same dimension (true).
"""

META = {
    "target_section": "q2",
    "topic": "Realization dimension",
    "family": "realization-state-count-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"state-space realizations": "state-space realizations"}

CLAIMS = (("any", "any two state-space realizations"),
          ("minimal", "any two minimal (controllable and observable) state-space realizations"))


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        f"Claim: {text} of the same proper rational transfer function have the same number of "
        "state variables. Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s = sp.Symbol("s")
    g1 = sp.cancel((sp.Matrix([[1]]) * (s * sp.eye(1) - sp.Matrix([[-1]])).inv()
                    * sp.Matrix([1]))[0])
    a2 = sp.diag(-1, -3)
    g2 = sp.cancel((sp.Matrix([[1, 0]]) * (s * sp.eye(2) - a2).inv() * sp.Matrix([1, 1]))[0])
    assert sp.simplify(g1 - g2) == 0
    if key == "any":
        return False
    # Minimal dimension = degree of the reduced denominator (McMillan degree), unique.
    return sp.degree(sp.fraction(g1)[1], s) == sp.degree(sp.fraction(g2)[1], s)


def solve_numeric(key):
    import numpy as np
    from scipy.signal import ss2tf

    from verify._lib.answer import numbers_match

    n1, d1 = ss2tf([[-1.0]], [[1.0]], [[1.0]], [[0.0]])
    n2, d2 = ss2tf(np.diag([-1.0, -3.0]), [[1.0], [1.0]], [[1.0, 0.0]], [[0.0]])
    for sv in (0.5j, 2.0 + 1.0j):
        g1 = np.polyval(n1[0], sv) / np.polyval(d1, sv)
        g2 = np.polyval(n2[0], sv) / np.polyval(d2, sv)
        assert numbers_match(abs(g1 - g2), 0.0, rtol=0, atol=1e-12)
    return key == "minimal"
