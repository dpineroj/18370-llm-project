"""Minimax nominal model with actual-relative uncertainty. Conventions: config/conventions.md."""

from random import Random

META = {
    "target_section": "q3",
    "topic": "Minimax nominal model with actual-relative uncertainty",
    "family": "inverse-relative-center",
    "axis_a": "A10",
    "axis_b": "B2",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"actual-relative": "The denominator in the relative error is the actual plant."}


def render(seed):
    n = Random(seed).randint(3, 6)
    assert 3 <= n <= 6
    return (
        "Two plants have the form $P_i(s)=a_i/(s+1)$, $a_i>0$. Their measured "
        f"unity negative feedback DC gains with unit controller are ${n}/{n + 1}$ "
        f"and $p/(1+p)$ where $p>{n}$. Choose a nominal model $P_0=a_0/(s+1)$ to "
        "minimize the larger actual-relative DC error $|(P_0(0)-P_i(0))/P_i(0)|$ "
        "over the two plants. Give the unique optimal $a_0$ as an exact function "
        "of $p$.",
        n,
    )


def solve_symbolic(n):
    import sympy as sp

    p = sp.Symbol("p", positive=True)
    return 2 * n * p / (n + p)


def solve_numeric(n):
    from functools import partial

    import numpy as np
    import sympy as sp

    from verify._lib.answer import numbers_match

    close = partial(numbers_match, atol=1e-9, rtol=1e-8)

    from scipy.optimize import minimize_scalar

    p = sp.Symbol("p", positive=True)
    ps = np.array([2 * n, 3 * n], dtype=float)
    opt = []
    for v in ps:
        measured = np.array([n / (n + 1), v / (1 + v)])
        gains = measured / (1 - measured)

        def worst(k, gains=gains):
            return np.max(abs(k / gains - 1))

        sol = minimize_scalar(worst, bounds=(n, v), method="bounded", options={"xatol": 1e-12})
        opt.append(sol.x)
    # Inverse optimal gain is affine in inverse p by the two opposite active errors.
    slope, offset = np.polyfit(1 / ps, 1 / np.array(opt), 1)
    assert close(2 * slope, 1) or abs(2 * slope - 1) < 1e-6
    assert abs(2 * n * offset - 1) < 1e-6
    return 1 / (sp.Rational(round(2 * slope), 2) / p + sp.Rational(round(2 * n * offset), 2 * n))
