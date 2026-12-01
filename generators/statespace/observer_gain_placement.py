"""Full-order observer gain placing both observer poles for a two-state plant.

Conventions: config/conventions.md.

xdot = Ax + Bu, y = x1, observer xhat' = A xhat + Bu + L(y - C xhat). The error matrix A - LC
must have characteristic polynomial (s + o1)(s + o2); with A = [[0, 1], [-a0, -a1]] and
C = [1, 0] this gives l1 = o1 + o2 - a1 and l2 = o1 o2 - a0 - a1 l1.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Observer design by pole placement",
    "family": "two-state-observer-gain-placement",
    "axis_a": "A7",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"y-\\hat y": "y-\\hat y"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a0, a1 = rng.choice([-2, 1, 2, 3, 4]), rng.choice([-1, 0, 1, 2, 3])
    o1, o2 = sorted(rng.sample([2, 3, 4, 5, 6, 8, 10], 2))
    sa0 = f"-{a0}x_{{1}}" if a0 > 0 else f"+{-a0}x_{{1}}"
    sa1 = "" if a1 == 0 else (f"-{a1 if a1 != 1 else ''}x_{{2}}" if a1 > 0 else
                             f"+{-a1 if a1 != -1 else ''}x_{{2}}")
    prompt = (
        f"A plant obeys $\\dot x_{{1}}=x_{{2}}$, $\\dot x_{{2}}={sa0}{sa1}+u$ with measurement "
        "$y=x_{1}$. A full-order observer $\\dot{\\hat x}=A\\hat x+Bu+L(y-\\hat y)$ with "
        "$\\hat y=\\hat x_{1}$ and gain $L=(\\ell_{1},\\ell_{2})^{T}$ is to have its estimation "
        f"error poles at $s=-{o1}$ and $s=-{o2}$. Give the exact ordered pair "
        "$(\\ell_{1},\\ell_{2})$."
    )
    return prompt, (a0, a1, o1, o2)


def solve_symbolic(params):
    import sympy as sp

    a0, a1, o1, o2 = params
    s, l1, l2 = sp.symbols("s l1 l2")
    a = sp.Matrix([[0, 1], [-a0, -a1]])
    err = a - sp.Matrix([l1, l2]) * sp.Matrix([[1, 0]])
    poly = sp.expand(err.charpoly(s).as_expr() - (s + o1) * (s + o2))
    sol = sp.solve(sp.Poly(poly, s).all_coeffs(), [l1, l2], dict=True)[0]
    return (sol[l1], sol[l2])


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles

    from verify._lib.answer import numbers_match

    a0, a1, o1, o2 = params
    a = np.array([[0.0, 1.0], [-a0, -a1]])
    c = np.array([[1.0, 0.0]])
    # Independent route: duality, place the poles of A^T - C^T K with SciPy, then L = K^T.
    res = place_poles(a.T, c.T, [-o1, -o2])
    gain = res.gain_matrix.ravel()
    eig = np.sort(np.linalg.eigvals(a - np.outer(gain, c)).real)
    assert numbers_match(eig[0], -o2, rtol=0, atol=1e-9) and numbers_match(eig[1], -o1, rtol=0,
                                                                         atol=1e-9)
    return (float(gain[0]), float(gain[1]))
