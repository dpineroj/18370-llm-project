"""Reference prefilter with output feedthrough (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Reference prefilter with output feedthrough",
    family="state-feedback-prefilter-sign", axis_a="A8", axis_b="B5",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"u=-": "feedback polarity"}


def render(seed):
    rng = Random(seed)
    a = rng.randint(3, 9)
    p, q = sorted(rng.sample(range(2, 9), 2))
    return (
        rf"A servo obeys $\dot x=v$, $\dot v=-{a}x-v+u$, "
        rf"$y={a-1}x-u$. Apply $u=-k_x x-k_v v+k_r r$. "
        rf"The two closed-loop state poles must be $-{p}$ and $-{q}$. "
        "For every constant reference the output must converge to that reference. "
        "Give the signed reference gain $k_r$ as one integer.", (a, p, q)
    )


def solve_symbolic(params):
    a, p, q = params
    assert a > 1 and 0 < p < q
    # At equilibrium u=a*x, hence y=-x. Pole placement gives a+k_x=p*q.
    return -p*q


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles
    from verify._lib.answer import numbers_match

    a, p, q = params
    plant = np.array([[0., 1.], [-a, -1.]])
    b = np.array([[0.], [1.]])
    k = place_poles(plant, b, [-p, -q]).gain_matrix
    x = np.linalg.solve(b@k-plant, b)
    u = 1-(k@x).item()
    position_term = (a-1)*x[0, 0]
    result = 1/(position_term-u)
    assert not numbers_match(result, 1/(position_term+u), rtol=1e-8, atol=1e-9)
    return result
