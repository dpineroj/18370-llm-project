"""Direct feedthrough at a step. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Direct feedthrough at a step",
    "family": "step-jump",
    "axis_a": "A7",
    "axis_b": "B1",
    "axis_c": "C1",
    "axis_d": "D2",
}
CONVENTIONS = {"at rest": "Zero initial state.", "right-hand": "Value immediately after switching."}


def render(seed):
    n = Random(seed).randint(2, 6)
    assert n > 0
    return (
        f"A continuous-time system initially at rest satisfies $\\dot x=-{n}x+u$, "
        f"$y=x-{n + 1}u$ with time in seconds and dimensionless signals. At time zero $u$ "
        "jumps from zero to two and stays there. Give the exact right-hand output $y(0^+)$.",
        n,
    )


def solve_symbolic(n):
    return -2 * (n + 1)


def solve_numeric(n):
    import control as ct

    from verify._lib.answer import numbers_match

    sys = ct.ss([[-n]], [[1]], [[1]], [[-n - 1]])
    response = ct.forced_response(sys, [0, 0.01], [2, 2], initial_state=0)
    assert numbers_match(float(response.states[0, 0]), 0, rtol=0, atol=1e-12)
    return float(response.outputs[0])
