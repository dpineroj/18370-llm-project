"""Controllability lost by sampling an oscillator at a multiple of half its period.

Conventions: config/conventions.md.

x1' = x2, x2' = -w^2 x1 + u with ZOH period T: A_d = e^{AT}, B_d = int_0^T e^{A s} B ds. When
w T is a multiple of pi, A_d = +-I and the pair (A_d, B_d) loses controllability.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sampling and controllability",
    "family": "pathological-sampling-controllability",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C3",
    "axis_d": "D2",
}
CONVENTIONS = {"zero-order hold": "zero-order hold"}

# (w, T as sympy text, T display)
CASES = [(1, "pi", "\\pi"), (1, "pi/2", "\\pi/2"), (1, "2*pi", "2\\pi"), (2, "pi/2", "\\pi/2"),
         (2, "pi/4", "\\pi/4"), (1, "1", "1")]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    w, _, t_tex = CASES[k]
    term = "x_{1}" if w == 1 else f"{w * w}x_{{1}}"
    prompt = (
        f"The system $\\dot{{x}}_{{1}}=x_{{2}}$, $\\dot{{x}}_{{2}}=-{term}+u$ is sampled with a "
        f"zero-order hold and sample period $T={t_tex}$ s. Is the resulting discrete-time "
        "system controllable? Answer true or false."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    w, t_txt, _ = CASES[k]
    T = sp.sympify(t_txt)
    tau = sp.Symbol("tau", nonnegative=True)
    A = sp.Matrix([[0, 1], [-w * w, 0]])
    B = sp.Matrix([0, 1])
    ad = sp.simplify((A * T).exp())
    bd = sp.simplify(((A * tau).exp() * B).integrate((tau, 0, T)))
    return bool(sp.simplify(sp.Matrix.hstack(bd, ad * bd).det()) != 0)


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.signal import cont2discrete

    from verify._lib.answer import numbers_match

    w, t_txt, _ = CASES[k]
    T = float(sp.sympify(t_txt))
    ad, bd, *_ = cont2discrete((np.array([[0.0, 1.0], [-w * w, 0.0]]), np.array([[0.0], [1.0]]),
                                np.eye(2), np.zeros((2, 1))), T, method="zoh")
    det = float(np.linalg.det(np.hstack([bd, ad @ bd])))
    singular = numbers_match(abs(det), 0.0, rtol=0, atol=1e-9)
    return bool(not singular)
