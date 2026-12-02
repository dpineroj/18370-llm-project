"""Observability of a double integrator for different measured outputs.

Conventions: config/conventions.md.

xdot1 = x2, xdot2 = u. y = x2 (velocity only): [C; CA] = [[0,1],[0,0]], rank 1, not observable.
y = x1 or y = x1 + c x2: rank 2, observable.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Observability and sensor choice",
    "family": "double-integrator-observability-decision",
    "axis_a": "A7",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {"observable": "observable"}

OUTPUTS = (((0, 1), "y=x_{2}", "velocity"), ((1, 0), "y=x_{1}", "position"),
           ((1, 2), "y=x_{1}+2x_{2}", "a combination"), ((0, 3), "y=3x_{2}", "scaled velocity"))


def render(seed):
    assert isinstance(seed, int)
    c, text, what = OUTPUTS[Random(seed).randrange(len(OUTPUTS))]
    prompt = (
        "For the double integrator $\\dot x_{1}=x_{2}$, $\\dot x_{2}=u$ with the single measured "
        f"output ${text}$ ({what}), is the system observable? Answer true or false."
    )
    return prompt, c


def solve_symbolic(c):
    import sympy as sp

    a = sp.Matrix([[0, 1], [0, 0]])
    cm = sp.Matrix([list(c)])
    return cm.col_join(cm * a).rank() == 2


def solve_numeric(c):
    import numpy as np
    from scipy.linalg import expm

    from verify._lib.answer import numbers_match

    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    cm = np.array([c], float)
    # Observability Gramian over [0, 1] by quadrature.
    ts = np.linspace(0, 1, 2001)
    gram = sum(expm(a.T * t) @ cm.T @ cm @ expm(a * t) for t in ts) * (ts[1] - ts[0])
    eig = np.linalg.eigvalsh(gram)
    assert numbers_match(float(eig.max() > 0), 1.0, rtol=0, atol=0)
    return bool(eig.min() > 1e-8)
