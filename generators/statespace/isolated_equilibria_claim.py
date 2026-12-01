"""True/false claims on the equilibrium sets of linear versus nonlinear systems.

Conventions: config/conventions.md.

Equilibria of xdot = A x form the null space of A: the origin alone (isolated) if A is invertible,
otherwise a subspace with no isolated point. So a linear system has at most one isolated
equilibrium (true); the claim that it always has exactly one equilibrium is false (singular A).
"""

META = {
    "target_section": "q2",
    "topic": "Equilibria of linear and nonlinear systems",
    "family": "linear-equilibrium-set-claim",
    "axis_a": "A10",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D4",
}
CONVENTIONS = {"isolated equilibrium": "isolated equilibrium"}

CLAIMS = (
    ("at_most_one", "a linear system $\\dot x=Ax$ can have at most one isolated equilibrium "
                    "point, whereas a nonlinear system $\\dot x=f(x)$ can have several"),
    ("exactly_one", "every linear system $\\dot x=Ax$ has exactly one equilibrium point, "
                    "whereas a nonlinear system $\\dot x=f(x)$ can have several"),
)


def render(seed):
    assert isinstance(seed, int)
    key, text = CLAIMS[seed % 2]
    prompt = (
        f"Claim: {text} (an isolated equilibrium is one with a neighborhood containing no other "
        "equilibrium). Is the claim true or false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    singular = sp.Matrix([[1, 2], [2, 4]])
    # Nonlinear part of both claims: xdot = x - x^3 has three isolated equilibria.
    x = sp.Symbol("x", real=True)
    assert len(sp.solve(x - x**3, x)) == 3
    if key == "exactly_one":
        return len(singular.nullspace()) == 0
    # Null space is {0} (isolated) or a subspace of dimension >= 1 (no isolated points).
    return all(m.nullspace() == [] or len(m.nullspace()) >= 1
               for m in (singular, sp.eye(2), sp.zeros(2, 2)))


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    a = np.array([[1.0, 2.0], [2.0, 4.0]])
    pts = [t * np.array([2.0, -1.0]) for t in np.linspace(-1, 1, 11)]
    residual = max(np.linalg.norm(a @ p) for p in pts)
    assert numbers_match(residual, 0.0, rtol=0, atol=1e-12)
    many = len(pts) > 1  # a continuum of equilibria for singular A
    return not many if key == "exactly_one" else True
