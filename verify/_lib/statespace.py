"""Similarity invariance and verifier negative controls."""

import numpy as np
from scipy.linalg import expm


def assert_similarity_invariant(A, B, C, D, transform, *, rtol=1e-10, atol=1e-12):
    """Use z=T x; compare exponential responses and transfer samples."""
    A, B, C, D, T = map(lambda x: np.asarray(x, dtype=float), (A, B, C, D, transform))
    if not np.isfinite(np.linalg.cond(T)) or np.linalg.cond(T) > 1e8:
        raise ValueError("similarity transform singular or too ill-conditioned for this test")
    ti = np.linalg.inv(T)
    at, bt, cc = T @ A @ ti, T @ B, C @ ti
    for t in (0.0, 0.01, 0.3, 1.0):
        np.testing.assert_allclose(
            cc @ expm(at * t) @ bt, C @ expm(A * t) @ B, rtol=rtol, atol=atol
        )
    for s in (1 + 1j, 2 + 3j, 5 + 7j):
        identity = np.eye(A.shape[0])
        original = C @ np.linalg.solve(s * identity - A, B) + D
        changed = cc @ np.linalg.solve(s * identity - at, bt) + D
        np.testing.assert_allclose(original, changed, rtol=rtol, atol=atol)
    return at, bt, cc, D.copy()


def assert_perturbations_rejected(accepts, coefficients, *, relative_step=0.01):
    """Require the verifier to accept baseline and reject each nonzero perturbation.

    Include normalization factors in the coefficient array. This is a finite
    negative-control audit, not proof for arbitrary perturbation magnitudes.
    """
    values = np.asarray(coefficients, dtype=float)
    if not np.all(np.isfinite(values)) or relative_step <= 0:
        raise ValueError("finite coefficients and positive step required")
    if not bool(accepts(values.copy())):
        raise AssertionError("verifier rejects baseline")
    indices = np.flatnonzero(values.ravel())
    if not indices.size:
        raise ValueError("no nonzero coefficients to perturb")
    for index in indices:
        altered = values.copy()
        altered.flat[index] *= 1 + relative_step
        if bool(accepts(altered)):
            raise AssertionError(f"verifier accepted perturbed coefficient {index}")
