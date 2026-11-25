"""Scalar closed-loop gain under the default in config/conventions.md."""

from fractions import Fraction
from random import Random

META = dict(
    axis_a="A2",
    axis_b="B1",
    axis_c="C1",
    axis_d="D1",
    target_section="q2",
    topic="Closed-loop transfer functions",
    family="closed-loop-dc-gain",
)
CONVENTIONS = {"unity negative feedback": "e=r-y"}


def render(seed):
    gain = Random(seed).randint(2, 40)
    return (
        f"With unity negative feedback ($e=r-y$), a plant $P(s)={gain}/(s+1)$ "
        "and controller $C(s)=1$, what is the closed-loop DC gain from reference "
        "to output? Give only the exact fraction.",
        gain,
    )


def solve_symbolic(params):
    return Fraction(params, 1 + params)


def solve_numeric(params):
    import control as ct

    from verify._lib.loops import assert_internally_stable

    plant = ct.tf([params], [1, 1])
    gang = assert_internally_stable(plant, ct.tf([1], [1]))
    return float(ct.dcgain(gang["T"]))
