"""Stability of an inverse system. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q2",
    topic="Stability of an inverse system",
    family="stable-causal-inverse",
    axis_a="A2",
    axis_b="B3",
    axis_c="C1",
    axis_d="D4",
)
CONVENTIONS = {
    "minimal": "no cancellations",
    "biproper": "equal polynomial degrees",
    "BIBO stable": "strictly left-half-plane inverse poles",
    "simple pole": "The listed single pole is the full pole set.",
    "simple zero": "The listed single zero is the full zero set.",
    "high-frequency gain is one": "The direct gain fixes the normalization.",
}


def render(seed):
    rng = Random(seed)
    pole, zero = -rng.randint(5, 8), rng.choice([-2, 2, 3])
    assert pole != zero and zero != 0
    return (
        f"A minimal continuous-time SISO transfer function is biproper, with one "
        f"simple pole at {pole} and one simple zero at {zero} in inverse seconds. "
        "Its high-frequency gain is one. Is its exact causal inverse BIBO stable "
        "(all inverse poles strictly in the left half-plane)? Answer true or false.",
        (pole, zero),
    )


def solve_symbolic(params):
    pole, zero = params
    return zero < 0


def solve_numeric(params):
    import control as ct

    from verify._lib.answer import numbers_match

    pole, zero = params
    system = ct.ss([[pole]], [[1]], [[pole - zero]], [[1]])
    # Eliminate u from y=Cx+u to form the inverse realization.
    inverse = ct.ss(system.A - system.B @ system.C, system.B, -system.C, system.D)
    assert numbers_match(float(inverse.D.item()), 1, atol=1e-12, rtol=0)
    return bool(all(p.real < 0 for p in ct.poles(inverse)))
