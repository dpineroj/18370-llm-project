"""Minimal order with shared input and repeated modes (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Minimal order with shared input and repeated modes",
    family="kalman-minimal-mcmillan", axis_a="A7", axis_b="B1",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"zero initial state": "transfer equivalence"}


def render(seed):
    rng = Random(seed)
    a, c = rng.randint(2, 7), rng.randint(2, 6)
    b = a + rng.randint(1, 5)
    h = rng.choice([c, c+1])
    return (
        rf"Four continuous-time states obey $\dot x_1=-{a}x_1+u_1$, "
        rf"$\dot x_2=-{a}x_2+u_2$, $\dot x_3=-{a}x_3+{c}u_2$, "
        rf"$\dot x_4=-{b}x_4+u_1$. Two sensors report $y_1=x_1+x_4$ "
        rf"and $y_2=x_1+{h}x_2-x_3$. With zero initial state, what is the "
        "least number of real states in any continuous-time linear time-invariant "
        "realization reproducing both outputs for every pair of inputs? "
        "Give one integer.", (a, b, c, h)
    )


def solve_symbolic(params):
    import sympy as sp

    a, b, c, h = params
    assert b > a > 0 and c > 0
    # Distinct simple poles need rank(residue) states each, even for MIMO.
    residue_a = sp.Matrix([[1, 0], [1, h-c]])
    return residue_a.rank()+1


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    a, b, c, h = params
    state = np.diag([-a, -a, -a, -b])
    inputs = np.array([[1, 0], [0, 1], [0, c], [1, 0]])
    reach = np.hstack([np.linalg.matrix_power(state, j)@inputs for j in range(4)])

    def hankel_rank(weight):
        sensors = np.array([[1, 0, 0, 1], [1, weight, -1, 0]])
        observe = np.vstack([sensors@np.linalg.matrix_power(state, j) for j in range(4)])
        return int(np.linalg.matrix_rank(observe@reach))

    result = hankel_rank(h)
    assert not numbers_match(result, hankel_rank(2*c+1-h), rtol=0, atol=0)
    return result
