"""Bounded zero-input motions. Conventions: config/conventions.md."""

from random import Random

META = dict(
    target_section="q3",
    topic="Bounded zero-input motions",
    family="bounded-initial-data-dimension",
    axis_a="A4",
    axis_b="B1",
    axis_c="C3",
    axis_d="D3",
)
CONVENTIONS = {
    "zero input": "homogeneous constant-coefficient equation",
    "real initial data": "dimension over the reals",
    "bounded": "nondecaying finite-amplitude oscillations qualify",
    "$D=d/dt$": "The displayed polynomial acts on the scalar output y in continuous time.",
    "first six derivatives": "Together with y, these are the seven independent initial data.",
    "$t\\geq0$": "Boundedness is required for all forward time.",
}


def render(seed):
    import sympy as sp

    a = 1 if seed == 0 else Random(seed).randint(1, 3)
    s = sp.Symbol("s")
    # Force repeated imaginary poles and a repeated strictly stable pole.
    poly = sp.Poly((s + 2 * a) ** 2 * (s * s + a * a) ** 2 * (s - a), s)
    coeff = tuple(map(int, poly.all_coeffs()))
    assert a > 0 and len(coeff) == 8
    expression = sp.latex(poly.as_expr()).replace("s", "D")
    return (
        f"Let $D=d/dt$. A scalar continuous-time system with zero input obeys "
        f"$({expression})y=0$. At $t=0$, the real initial data consist of $y$ "
        "and its first six derivatives. What is the dimension of the linear subspace "
        "of these data for which $y(t)$ stays bounded on $t\\geq0$? Bounded "
        "oscillations count even if they never decay. Give one integer.",
        coeff,
    )


def solve_symbolic(params):
    import sympy as sp

    s = sp.Symbol("s")
    roots = sp.roots(sp.Poly.from_list(params, s).as_expr(), s)
    assert sum(roots.values()) == len(params) - 1
    # All negative-real-part modes decay, including their polynomial multiples.
    # At each distinct imaginary root only the degree-zero exponential is bounded.
    return sum(m if sp.re(r) < 0 else int(sp.re(r) == 0) for r, m in roots.items())


def solve_numeric(params):
    import numpy as np
    from scipy.linalg import companion, null_space

    from verify._lib.answer import numbers_match

    matrix = companion(params)
    eig = np.linalg.eigvals(matrix)
    marginal = eig[np.abs(eig.real) < 1e-4]
    assert len(marginal) == 4
    dim = int(np.count_nonzero(eig.real < -1e-4))
    for sign in (-1, 1):
        cluster = marginal[sign * marginal.imag > 0]
        assert len(cluster) == 2
        pole = cluster.mean()
        assert numbers_match(pole.real, 0, atol=1e-7, rtol=0)
        dim += null_space(matrix - pole * np.eye(len(matrix)), rcond=1e-10).shape[1]
    return dim
