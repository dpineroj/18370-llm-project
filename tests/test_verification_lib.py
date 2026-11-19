import control as ct
import numpy as np
import pytest
import sympy as sp

from verify._lib.answer import extract_numbers, missing_expected_numbers
from verify._lib.falsify import edge_cases, find_counterexample
from verify._lib.loops import assert_internally_stable
from verify._lib.numerics import exact_endpoint, integrate_twice
from verify._lib.statespace import assert_perturbations_rejected, assert_similarity_invariant


def test_all_four_maps_and_retained_hidden_modes():
    p = ct.tf([1], [1, 1])
    controller = ct.tf([2], [1])
    assert set(assert_internally_stable(p, controller)) == {"S", "PS", "CS", "T"}
    hidden = ct.ss(np.diag([-1, 1]), [[1], [0]], [[1, 0]], 0)
    with pytest.raises(AssertionError, match="retained"):
        assert_internally_stable(hidden, controller)


def test_cancellation_boundary_and_singular_loop_rejected():
    with pytest.raises(AssertionError):
        assert_internally_stable(ct.tf([1], [1, -1]), ct.tf([1, -1], [1, 2]))
    with pytest.raises(AssertionError):
        assert_internally_stable(ct.tf([1], [1, 0]), ct.tf([0], [1]))
    with pytest.raises(AssertionError, match="singular"):
        assert_internally_stable(ct.tf([1], [1]), ct.tf([-1], [1]))


def test_falsification_finds_hidden_mode_and_rejects_empty_search():
    found = find_counterexample(lambda case: np.all(ct.poles(case.system).real < 0))
    assert found is not None
    assert len(edge_cases(gains=(0,))) == 8
    with pytest.raises(ValueError, match="empty"):
        find_counterexample(lambda case: True, [])


def test_similarity_and_nontrivial_negative_controls():
    assert_similarity_invariant([[-1, 1], [0, -2]], [[0], [1]], [[1, 0]], [[0]], [[2, 1], [0, 3]])
    expected = np.array([2.0, 3.0, 0.0])
    assert_perturbations_rejected(lambda values: np.allclose(values, expected), expected)
    with pytest.raises(AssertionError, match="accepted perturbed"):
        assert_perturbations_rejected(lambda values: True, expected)


def test_two_integrators_against_exact_response():
    t, y = integrate_twice(lambda t, x: -x, (0, 3), [1.0])
    np.testing.assert_allclose(y[0], np.exp(-t), rtol=1e-8, atol=1e-10)


def test_exact_endpoint_does_not_round_away_boundary():
    s, k = sp.symbols("s k")
    factor, roots = exact_endpoint(s * s + k, s, {k: 1})
    assert factor == s * s + 1 and roots == {sp.I: 1, -sp.I: 1}
    with pytest.raises(ValueError, match="exact"):
        exact_endpoint(s * s + k, s, {k: 1.0})


def test_final_answer_number_extraction_and_matching():
    text = "C(s) = 989.707252 s^2 - 1.2e-3, margin 5/3."
    actual = extract_numbers(text)
    assert actual[:2] == [989.707252, 2.0]
    assert missing_expected_numbers(actual, [989.707252, -1.2e-3], atol=1e-12) == []
    assert missing_expected_numbers(actual, [42.0]) == [42.0]
