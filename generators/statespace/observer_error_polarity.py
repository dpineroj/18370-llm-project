"""Observer injection with a mixed signed sensor (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Observer injection with a mixed signed sensor",
    family="observer-error-polarity", axis_a="A7", axis_b="B5",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"y-": "innovation polarity"}


def render(seed):
    rng = Random(seed)
    d = rng.randint(2, 6)
    p, q, r = sorted(rng.sample(range(1, 8), 3))
    return (
        r"A plant with state $x=(z,v,b)^T$ has $\dot z=v$, $\dot v=b$, "
        rf"$\dot b=0$ and $y=-z+{d}v$. An observer copies the three plant "
        r"equations and adds the column $L(y-\hat y)$ to their right-hand sides "
        r"in the stated order, using the same sensor equation on its estimate. "
        rf"The error $x-\hat x$ must have poles $-{p},-{q},-{r}$. "
        "Give the signed first entry of $L$ as one integer.", (d, p, q, r)
    )


def solve_symbolic(params):
    d, p, q, r = params
    assert d > 0 and 0 < p < q < r
    # det(sI-A+LC)=s^3+(-L1+dL2)s^2+(-L2+dL3)s-L3.
    last = -p*q*r
    middle = d*last-(p*q+p*r+q*r)
    return d*middle-(p+q+r)


def solve_numeric(params):
    import numpy as np
    from scipy.signal import place_poles
    from verify._lib.answer import numbers_match

    d, p, q, r = params
    a = np.diag(np.ones(2), 1)
    sensor = np.array([[-1., d, 0.]])

    def injection(row):
        gain = place_poles(a.T, row.T, [-p, -q, -r]).gain_matrix.T
        assert np.allclose(np.sort(np.linalg.eigvals(a-gain@row)), [-r, -q, -p])
        return gain[0, 0]

    result = injection(sensor)
    assert not numbers_match(result, injection(-sensor), rtol=1e-8, atol=1e-8)
    assert numbers_match(result, round(result), rtol=0, atol=1e-6)
    return round(result)
