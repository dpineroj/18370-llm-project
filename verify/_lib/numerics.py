"""Finite ODE cross-checks and exact endpoint evidence."""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def integrate_twice(rhs, span, initial, *, samples=501, agreement_rtol=1e-8, agreement_atol=1e-10):
    grid = np.linspace(*span, samples)
    results = [
        solve_ivp(rhs, span, initial, method=method, t_eval=grid, rtol=1e-10, atol=1e-12)
        for method in ("RK45", "Radau")
    ]
    for result in results:
        if not result.success or result.t.size != grid.size or not np.all(np.isfinite(result.y)):
            raise AssertionError(f"integration failed: {result.message}")
    np.testing.assert_allclose(results[0].y, results[1].y, rtol=agreement_rtol, atol=agreement_atol)
    return grid, results[0].y


def exact_endpoint(polynomial, variable, substitutions):
    """Return exact factorization/roots; refuse floats or an incomplete root set.

    The caller must classify the returned roots and prove the intervening
    interval (e.g. Routh-Hurwitz). Sampling is not an interval proof.
    """
    expression = sp.sympify(polynomial).subs(substitutions)
    if expression.has(sp.Float):
        raise ValueError("use exact Rational endpoint substitutions, not floats")
    poly = sp.Poly(expression, variable)
    roots = sp.roots(poly, variable)
    if sum(roots.values()) != poly.degree():
        raise ValueError("symbolic roots incomplete; supply an exact Routh-Hurwitz argument")
    return sp.factor(expression), roots
