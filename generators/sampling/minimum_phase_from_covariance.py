"""Causal spectral factor from output covariances (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Causal spectral factor from output covariances",
    family="minimum-phase-from-covariance", axis_a="A9", axis_b="B1",
    axis_c="C3", axis_d="D4",
)
CONVENTIONS = {"causal stable inverse": "selects the spectral factor"}


def render(seed):
    rng = Random(seed)
    b = rng.randint(3, 7)
    a = 2*b+rng.choice([-3, -2, -1, 1, 2, 3])
    h0, h1, h2 = a*b, a-2*b, -2
    r0 = h0*h0+h1*h1+h2*h2
    r1, r2 = h1*(h0+h2), h0*h2
    return (
        r"A real filter $y[k]=h_0u[k]+h_1u[k-1]+h_2u[k-2]$ is driven by "
        r"zero-mean unit-variance white noise. It has $h_0>0$ and a causal stable inverse "
        r"(all zeros of $h_0 z^2+h_1 z+h_2$ lie strictly inside the unit circle). "
        rf"With $r_m=E[y[k]y[k-m]]$, measurements give $(r_0,r_1,r_2)=({r0},{r1},{r2})$. "
        "What is the signed coefficient $h_1$? Give one integer.", (r0, r1, r2)
    )


def solve_symbolic(params):
    import sympy as sp

    r0, r1, r2 = params
    z = sp.Symbol("z")
    power = r2*(z**4+1)+r1*(z**3+z)+r0*z**2
    roots = sp.roots(power, z)
    inside = [r for r in roots if abs(r) < 1]
    assert len(inside) == 2 and len(roots) == 4
    u, v = inside
    # r2=h0*h2=h0^2*u*v; positive h0 fixes the remaining sign.
    return -sp.sqrt(r2/(u*v))*(u+v)


def solve_numeric(params):
    import numpy as np
    from verify._lib.answer import numbers_match

    r0, r1, r2 = params
    n = 512
    w = 2*np.pi*np.arange(n)/n

    def coefficient(lag_one):
        power = r0+2*lag_one*np.cos(w)+2*r2*np.cos(2*w)
        assert min(power) > 0
        # The causal log factor takes half the zero-lag real cepstrum
        # and the full positive lags. Only lags zero and one enter h1.
        cepstrum = np.fft.ifft(np.log(power)).real
        return np.exp(cepstrum[0]/2)*cepstrum[1]

    value = coefficient(r1)
    assert not numbers_match(value, coefficient(-r1), rtol=0, atol=1e-8)
    return value
