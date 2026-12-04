"""Deadbeat pulse feedback with staggered encoder readings (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Deadbeat control with staggered measurements",
    family="staggered-encoder-deadbeat", axis_a="A6", axis_b="B3",
    axis_c="C3", axis_d="D1", choices=("feasible", "infeasible"),
)
CONVENTIONS = {"before the impulse": "encoder timing", "after the drift": "position timing"}


def render(seed):
    rng = Random(seed)
    t, b = rng.randint(2, 8), rng.randint(2, 7)
    return (
        rf"A cart drifts at constant velocity for ${t}$ seconds between impulses. "
        rf"Immediately before the impulse its state is $(x,v)$. A command $u$ changes "
        rf"velocity instantly to $v+{b}u$. Position is continuous. A buffered velocity "
        "encoder reports the velocity before the impulse, while a predictive position "
        "channel reports the exact position after the drift, including the effect of the "
        r"current command. The controller enforces $u=-k x_{\mathrm{after}}-h v$ "
        "at every impulse. Can finite real gains give a unique command at each step "
        "and bring every initial state to rest at the origin within two impulses and "
        "their following drifts? Answer feasible or infeasible.",
        (t, b),
    )


def solve_symbolic(params):
    import sympy as sp

    t, b = params
    # det(F)=(1-bh)/(1+btk); with h=1/b, trace(F)=1/(1+btk).
    # The implicit prediction prevents any finite deadbeat solution.
    k, h = sp.symbols("k h", real=True)
    den = 1 + b*t*k
    transition = sp.Matrix([[1, t*(1-b*h)], [-b*k, 1-b*h]]) / den
    h_zero, = sp.solve(transition.det(), h)
    trace_num = sp.cancel(transition.trace().subs(h, h_zero)).as_numer_denom()[0]
    return "feasible" if sp.solve(trace_num, k) else "infeasible"


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    t, b = params
    # To finish at (0,0), the second drift must start at position zero.
    # Starting from (1,0), this forces x1=0. Test whether the first step's
    # drift and controller equations can then agree on (v1,u0).
    matrix = [[t, 0], [1, -b], [0, 1]]
    rhs = [-1, 0, 0]
    solution = np.linalg.lstsq(matrix, rhs, rcond=None)[0]
    residual = np.linalg.norm(matrix @ solution - rhs)
    assert not numbers_match(residual, 0, rtol=0, atol=1e-10)
    return "infeasible"
