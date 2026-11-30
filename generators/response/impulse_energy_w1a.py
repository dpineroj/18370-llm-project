"""Energy of the impulse response of a first-order lag.

Conventions: config/conventions.md.
"""

META = {
    "target_section": "q2",
    "topic": "Impulse response energy",
    "family": "impulse-response-energy-w1a",
    "axis_a": "A3",
    "axis_b": "B1",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {"impulse response": "output for a unit impulse from zero initial conditions"}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A system $G(s)=\dfrac{1}{s+2}$ has impulse response $h(t)$. Give the exact value of "
        r"$\int_0^\infty h(t)^2\,dt$.",
        2,
    )


def solve_symbolic(a):
    import sympy as sp

    t = sp.Symbol("t", positive=True)
    return sp.integrate(sp.exp(-2 * a * t), (t, 0, sp.oo))


def solve_numeric(a):
    from scipy.integrate import quad
    from scipy.linalg import solve_continuous_lyapunov

    from verify._lib.answer import numbers_match

    # Observability Gramian route: a W + W a + 1 = 0 gives W = integral of h^2.
    w = solve_continuous_lyapunov([[-a]], [[-1.0]])[0, 0]
    val, _ = quad(lambda t: (2.718281828459045 ** (-a * t)) ** 2, 0, 50)
    assert numbers_match(val, w, atol=1e-9, rtol=0)
    return float(w)
