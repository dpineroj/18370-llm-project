"""Lead compensator gain, zero and remaining pole by pole placement, sandwiched context.

Conventions: config/conventions.md. Q3 style S (sandwich: unneeded context, data, context, ask).
"""

META = {
    "target_section": "q3",
    "topic": "Lead compensator design by pole placement",
    "family": "lead-pole-sandwich",
    "axis_a": "A8",
    "axis_b": "B5",
    "axis_c": "C2",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "e = r - y",
    "ordered triple": "answer format (a, b, c)",
}


def render(seed):
    assert isinstance(seed, int)
    return (
        r"A camera gimbal uses a brushless motor with a $12$-pole rotor and a "
        r"magnetic encoder, powered from a $3$-cell battery; none of these details "
        r"enter the model below. In normalized units the plant is "
        r"$P(s)=\dfrac{1}{s(s+1)}$ and the compensator is "
        r"$C(s)=\dfrac{K(s+z)}{s+10}$ with the pole fixed at $-10$, in unity "
        r"negative feedback. The gains $K$ and $z$ are to be chosen so that two of "
        r"the three closed-loop poles are exactly $-2\pm 2j$. A competing design "
        r"with the compensator pole at $-20$ was also worked out but was not "
        r"selected, and the gimbal specification also limits the closed-loop "
        r"bandwidth to $20$ rad/s. For the compensator with its pole at $-10$, "
        r"report the ordered triple $(K,z,s_3)$, where $s_3$ is the remaining "
        r"closed-loop pole. Give exact values.",
        (1, 10, (2, 2)),
    )


def solve_symbolic(params):
    import sympy as sp

    a, p, (sigma, omega) = params
    s, k, z, r = sp.symbols("s k z r")
    char = sp.expand(s * (s + a) * (s + p) + k * (s + z))
    target = sp.expand(((s + sigma) ** 2 + omega**2) * (s + r))
    sol = sp.solve(sp.Poly(char - target, s).all_coeffs(), [k, z, r], dict=True)
    assert len(sol) == 1
    return sp.Tuple(sol[0][k], sol[0][z], -sol[0][r])


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    a, p, (sigma, omega) = params
    target = complex(-sigma, omega)
    # Independent route: the characteristic equation at the target pole is linear in
    # (K, K z); solve its real and imaginary parts as a 2x2 linear system.
    base = target * (target + a) * (target + p)
    m = np.array([[target.real, 1.0], [target.imag, 0.0]])
    rhs = -np.array([base.real, base.imag])
    k, kz = np.linalg.solve(m, rhs)
    poles = np.roots(np.polyadd(np.poly([0, -a, -p]), [0, 0, k, kz]))
    third = [x.real for x in poles if abs(x.imag) < 1e-6]
    assert len(third) == 1 and numbers_match(min(abs(poles - target)), 0.0, atol=1e-8, rtol=0)
    return (k, kz / k, third[0])
