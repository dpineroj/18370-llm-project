"""Independent symbolic and numerical checks of frozen Q3 keys, December 3.

Run with the project venv. Numerical examples are marked as such in the output.
"""

import numpy as np
import sympy as sp

from scipy.integrate import quad

s, z, k = sp.symbols("s z k", real=True)
a, b, w, t, h, q, v1, v2 = sp.symbols("a b w t h q v1 v2", positive=True)


def check(number, result, detail):
    if not result:
        raise AssertionError(f"Q3-{number:03d} FAIL: {detail}")
    print(f"Q3-{number:03d} PASS: {detail}")


def main():
    tanks = sp.Matrix([[(-q - h) / v1, q / v1], [q / v2, -q / v2]])
    poly = ((s * sp.eye(2) - tanks).det() * v1 * v2).expand()
    check(
        72,
        sp.expand(poly - (v1 * v2 * s**2 + (q * (v1 + v2) + h * v2) * s + h * q)) == 0
        and all(c.is_positive for c in sp.Poly(poly, s).all_coeffs()),
        "mass-balance determinant and strict second-order Hurwitz coefficients",
    )

    u, mean = sp.symbols("u mean", real=True)
    # Integrate the identity under integral(u)=T*mean. The remainder is a square.
    check(
        89,
        sp.expand(u**2 - mean**2 - 2 * mean * (u - mean)) == sp.expand((u - mean) ** 2)
        and sp.solve(sp.Eq(t * mean, b - a), mean) == [(b - a) / t],
        "energy excess is the integral of a square; mean fixed by endpoint",
    )
    tap = 1 - a + a / z
    reverse = tap.subs(a, 1 - a)
    check(
        105,
        sp.simplify(tap * tap.subs(z, 1 / z) - reverse * reverse.subs(z, 1 / z)) == 0
        and sp.solve(tap - reverse, a) == [sp.Rational(1, 2)],
        "reciprocal-polynomial identity and unique identical taps",
    )

    # A fixed point gives eigenvalue 1, excluded by nilpotence.
    n = sp.Symbol("n", integer=True, positive=True)
    check(
        121,
        sp.gcd(z - 1, z**5) == 1 and (z**n).subs(z, 1) == 1,
        "the nilpotence annihilator never vanishes at eigenvalue 1",
    )
    poly = z**4 + z**3 + k * z**2 + z + 1
    check(
        128,
        sp.solve(poly.subs(z, -2), k) == [-sp.Rational(7, 4)],
        "direct polynomial root constraint gives unique gain",
    )

    squared = sp.expand((1 - w**2) ** 2 + (2 * a * w) ** 2 - 4)
    D = 4 * a**2 - 2
    crossing = (-D + sp.sqrt(D**2 + 12)) / 2
    check(
        139,
        sp.simplify(squared.subs(w, sp.sqrt(crossing))) == 0
        and sp.Poly(squared.subs(w**2, z), z).TC() == -3,
        "half-amplitude crossing solves the magnitude equation; opposite-sign squared roots",
    )
    transfer = k * (1 + s / 2) / (1 + s / 10)
    check(
        147,
        sp.solve(sp.limit(transfer, s, sp.oo) - 1, k) == [sp.Rational(1, 5)],
        "high-frequency transfer limit",
    )
    gap = b * sp.exp(-a * t)
    check(
        168,
        sp.simplify(gap.diff(t) + a * gap) == 0
        and gap.subs(t, 0) == b
        and gap.is_positive
        and (-gap.diff(t)).is_positive,
        "threshold gap satisfies initial-value equation and decreases strictly",
    )

    velocity_kernel = sp.exp(-a * t) * sp.sin(w * t) / w
    ode = (
        velocity_kernel.diff(t, 2)
        + 2 * a * velocity_kernel.diff(t)
        + (a**2 + w**2) * velocity_kernel
    )
    check(
        179,
        sp.simplify(ode) == 0
        and velocity_kernel.subs(t, 0) == 0
        and velocity_kernel.diff(t).subs(t, 0) == 1
        and sp.simplify(velocity_kernel.subs(t, n * sp.pi / w)) == 0,
        "fundamental initial-velocity response satisfies ODE and has the stated sine zeros",
    )
    Z = np.array([[1.0, 3.0, 2.0], [1.0, -2.0, 0.0], [0.0, 1.0, 2.0]])
    Zi = np.linalg.inv(Z)
    U, sv, _ = np.linalg.svd(Zi)
    E = np.outer([0.6, 0.8], U[:, 0])
    X = np.arange(6).reshape(2, 3)
    err = (X + E) @ Zi - X @ Zi
    check(
        190,
        np.isclose(np.linalg.norm(E, 2), 1) and np.isclose(np.linalg.norm(err, 2), sv[0]),
        "rank-one perturbation attains the claimed spectral bound on a nonsymmetric example",
    )

    area, _ = quad(lambda x: np.exp(-4 * x), 0, 1)
    check(
        202,
        np.isclose(area, (1 - np.exp(-4)) / 4),
        "direct impulse convolution after delayed onset",
    )
    Y, init = sp.symbols("Y init", real=True)
    output = (Y - init) * sp.exp(-t / a)
    check(
        206,
        sp.solve(output.subs(t, 0), init) == [Y]
        and output.subs(init, Y) == 0
        and sp.simplify(a * (-output.diff(t)) - output) == 0,
        "sensor initialization is unique and the reconstructed state satisfies the ODE",
    )
    J = sp.Matrix([[0, -1], [1, 0]])
    R = sp.diag(1, 0)
    check(
        216,
        J.T == -J
        and R.det() == 0
        and R.is_positive_semidefinite
        and all(root.as_real_imag()[0] < 0 for root in (J - R).eigenvals()),
        "counterexample satisfies semidefinite damping and has strictly stable eigenvalues",
    )
    # u = 1/s. Strictly proper P is u times a function bounded near 0.
    P0, C0 = sp.symbols("P0 C0", finite=True)
    L = z * P0 * C0
    check(
        231,
        sp.limit(L / (1 + L), z, 0) == 0 and sp.limit(1 / (1 + L), z, 0) == 1,
        "reciprocal-frequency limits with arbitrary finite leading factors",
    )
    delay = 2.5
    samples = [0.0, 0.4, delay, delay + 1]
    area = [
        quad(lambda x: float(x >= 0), T - delay, T, points=[0] if 0 < T < delay else [])[0] / delay
        for T in samples
    ]
    check(
        235,
        np.allclose(area, [0, 0.4 / delay, 1, 1]) and sp.exp(-a * t).is_positive,
        "step-window overlaps before, at, and after settling; exponential tail is nonzero",
    )
    D = (2 + k) ** 2 - 4 * k * z
    roots = [(-(2 + k) + sig * sp.sqrt(D)) / 2 for sig in [-1, 1]]
    check(
        262,
        all(sp.simplify(r.diff(z) + k / (2 * r + 2 + k)) == 0 for r in roots)
        and sp.simplify(sum(roots).diff(z)) == 0,
        "differentiate both quadratic-formula branches away from repeated roots",
    )

    # Use traces of companion powers independently of summing root phases.
    for size in range(3, 10):
        C = sp.zeros(size)
        for i in range(1, size):
            C[i, i - 1] = 1
        C[0, -1] = -2
        for j in range(1, 3 * size + 2):
            expected = size * (-2) ** (j // size) if j % size == 0 else 0
            assert (C**j).trace() == expected
    check(268, True, "exact companion-matrix traces for degrees 3 through 9 and three periods each")
    c = sp.Symbol("c", positive=True)
    num, den = k * (s + c), (s + c) * (s**2 + 2 * a * s + b)
    target = s**2 + 2 * a * s + b + k
    check(
        273,
        sp.expand(den + num - (s + c) * target) == 0
        and sp.cancel(num / (den + num) - k / target) == 0
        and sp.factor(target.subs({a: 2, b: 3, k: 1})) == (s + 2) ** 2,
        "internal and reduced polynomials, including a triple internal pole at c=2",
    )
    inflow, A = sp.symbols("inflow A", positive=True)
    rate = (inflow - b * sp.sqrt(h)) / A
    eq = sp.solve(rate, h)[0]
    tau = sp.simplify(-1 / rate.diff(h).subs(h, eq))
    check(
        288,
        tau == 2 * A * inflow / b**2 and tau.subs(inflow, 2 * inflow) == 2 * tau,
        "equilibrium Jacobian gives time constant and doubling law",
    )
    H = (s**2 + 2 * b * w * s + w**2) / (s**2 + 2 * a * w * s + w**2)
    remainder = sp.cancel(H - sp.limit(H, s, sp.oo))
    check(
        309,
        remainder.subs(s, 0) == 0
        and sp.simplify(remainder.subs({s: w}) - (b - a) / (a + 1)) == 0
        and all(coeff.is_positive for coeff in sp.Poly(sp.denom(remainder), s).all_coeffs()),
        "stable remainder has zero signed area and a nonzero positive-real-frequency value",
    )


if __name__ == "__main__":
    main()
