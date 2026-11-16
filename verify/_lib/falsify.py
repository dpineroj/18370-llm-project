"""Deterministic bounded counterexample search, never universal certification."""

from dataclasses import dataclass

import control as ct
import numpy as np


@dataclass(frozen=True)
class Case:
    name: str
    system: object
    gain: float


def edge_cases(gains=(-1.0, 0.0, 1.0, 2.0)):
    systems = {
        "nonminimum_phase": ct.tf([1, -1], [1, 2, 1]),
        "integrator": ct.tf([1], [1, 0]),
        "double_integrator": ct.tf([1], [1, 0, 0]),
        "stable_jordan": ct.ss([[-1, 1], [0, -1]], [[0], [1]], [[1, 0]], 0),
        "boundary_jordan": ct.ss([[0, 1], [0, 0]], [[0], [1]], [[1, 0]], 0),
        "hidden_unstable": ct.ss(np.diag([-1, 1]), [[1], [0]], [[1, 0]], 0),
        "uncontrollable": ct.ss(np.diag([-1, 1]), [[1], [0]], [[1, 1]], 0),
        "unobservable": ct.ss(np.diag([-1, 1]), [[1], [1]], [[1, 0]], 0),
    }
    return [Case(name, system, gain) for name, system in systems.items() for gain in gains]


def find_counterexample(claim, cases=None, *, max_cases=1000):
    """Return first (case, reason) for a false claim, or None for this finite set.

    Exceptions propagate: a broken claim implementation is not a mathematical
    counterexample. Supply problem-specific boundary gains via edge_cases(gains).
    """
    if max_cases <= 0:
        raise ValueError("max_cases must be positive")
    evaluated = 0
    for case in edge_cases() if cases is None else cases:
        if evaluated >= max_cases:
            break
        evaluated += 1
        if not bool(claim(case)):
            return case, "claim evaluated false"
    if evaluated == 0:
        raise ValueError("empty counterexample search is not evidence")
    return None
