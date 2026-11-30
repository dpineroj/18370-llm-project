"""Natural frequency and damping of a series RLC network.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Electrical circuit modeling",
    "family": "rlc-natural-damping-w1a",
    "axis_a": "A1",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D3",
}
CONVENTIONS = {"ordered pair": "answer format (a, b)"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A series RLC circuit with $R=2\ \Omega$, $L=1$ H and $C=0.25$ F is driven by a "
        r"source voltage $v_s$, and the output is the capacitor voltage $v_C$. Writing "
        r"$V_C/V_s=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$, report the ordered "
        r"pair $(\omega_n,\zeta)$ with $\omega_n$ in rad/s. Give exact values.",
        (2, 1, 0.25),
    )


def solve_symbolic(params):
    import sympy as sp

    r, ell, c = (sp.nsimplify(x) for x in params)
    wn = 1 / sp.sqrt(ell * c)
    return sp.Tuple(wn, r * c * wn / 2)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    r, ell, c = params
    # State equations: L i' = vs - R i - vC, C vC' = i; eigenvalues give wn and zeta.
    eig = np.linalg.eigvals(np.array([[-r / ell, -1 / ell], [1 / c, 0.0]]))
    wn = float(np.sqrt(np.prod(eig).real))
    zeta = float(-np.sum(eig).real / (2 * wn))
    assert numbers_match(wn**2 * ell * c, 1.0, atol=1e-12, rtol=0)
    return (wn, zeta)
