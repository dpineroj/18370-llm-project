"""Observability from two phase-staggered sample streams (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Observability from two phase-staggered sample streams",
    family="dual-strobe-alias-observability", axis_a="A9", axis_b="B1",
    axis_c="C3", axis_d="D3",
)
CONVENTIONS = {"same offset": "periodic sample schedule"}


def render(seed):
    rng = Random(seed)
    n = rng.randint(4, 10)
    p = rng.randint(1, n-1)
    period, q = n*n, n-p
    return (
        r"A vibration sensor reads $y(t)=A\cos(\omega_1 t)+B\sin(\omega_1 t)"
        r"+C\cos(\omega_2 t)+D\sin(\omega_2 t)$ with four unknown real "
        rf"amplitudes. In radians per second, $\omega_1=2\pi({4*p+1})/{4*period}$ "
        rf"and $\omega_2=2\pi({4*q-1})/{4*period}$. At every integer $k\geq0$ "
        rf"it records $y({period}k)$ and $y({period}k+\ell)$, using the same offset "
        rf"$\ell$ in seconds every cycle. How many integers $1\leq\ell<{period}$ "
        "allow unique recovery of all four amplitudes from the noiseless records? "
        "Give one integer.", (period, p, q)
    )


def solve_symbolic(params):
    from math import gcd

    period, p, q = params
    assert p > 0 and q > 0 and period > p+q
    # The modes advance by opposite quarter turns per period. Demodulating
    # gives two complex equations for mode 1 and the conjugate of mode 2.
    # Their rows coincide iff (p+q)*offset/period is an integer.
    return period-gcd(period, p+q)


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    period, p, q = params

    def count(second):
        frequencies = 2*np.pi*np.array([p+0.25, second-0.25])/period
        totals = 0
        # Subsequent periods only repeat or negate these rows.
        for offset in range(1, period):
            times = np.array([0, period, offset, period+offset])
            angles = times[:, None]*frequencies
            matrix = np.column_stack((np.cos(angles), np.sin(angles)))
            smallest = np.linalg.svd(matrix, compute_uv=False)[-1]
            totals += int(smallest > 1e-9)
        return totals

    value = count(q)
    assert not numbers_match(value, count(q+1), rtol=0, atol=0)
    return value
