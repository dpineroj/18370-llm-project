"""True/false: can state feedback make both eigenvalues negative when one mode is unreachable?

Conventions: config/conventions.md.

xdot1 = -a x1 + u, xdot2 = c x2 (input does not reach x2). State feedback leaves the eigenvalue c
fixed, so both eigenvalues can be made negative iff c < 0. Seeds give c of either sign.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Limits of state feedback",
    "family": "uncontrollable-mode-feedback-claim",
    "axis_a": "A7",
    "axis_b": "B6",
    "axis_c": "C2",
    "axis_d": "D2",
}
CONVENTIONS = {"state feedback": "state feedback"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    a = rng.choice([1, 2, 3])
    c = rng.choice([1, 2, 4]) * (1 if seed % 2 == 0 else -1)
    cs = f"{c}x_{{2}}" if abs(c) != 1 else ("x_{2}" if c > 0 else "-x_{2}")
    prompt = (
        f"For the system $\\dot x_{{1}}=-{a if a > 1 else ''}x_{{1}}+u$, $\\dot x_{{2}}={cs}$, "
        "claim: some state feedback $u=-k_{1}x_{1}-k_{2}x_{2}$ with real gains makes both "
        "closed-loop eigenvalues negative. Is the claim true or false? Answer true or false."
    )
    return prompt, (a, c)


def solve_symbolic(params):
    import sympy as sp

    a, c = params
    k1, k2, s = sp.symbols("k1 k2 s")
    acl = sp.Matrix([[-a - k1, -k2], [0, c]])
    eig = list(acl.eigenvals().keys())
    # The eigenvalue c does not depend on the gains; the other is -a - k1 (free).
    assert c in eig
    return bool(c < 0)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, c = params
    rng = np.random.default_rng(0)
    best = np.inf
    for k1, k2 in rng.uniform(-50, 50, size=(5000, 2)):
        acl = np.array([[-a - k1, -k2], [0.0, c]])
        best = min(best, float(np.max(np.linalg.eigvals(acl).real)))
    assert numbers_match(best, min(best, float(c)), rtol=0, atol=1e-12)
    return bool(best < 0)
