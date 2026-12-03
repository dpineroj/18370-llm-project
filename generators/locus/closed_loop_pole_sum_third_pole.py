"""Third closed-loop pole and gain, given the complex pair, via the constant pole sum.

Conventions: config/conventions.md.

For L = K/(s(s + p)(s + q)) the closed-loop polynomial s^3 + (p + q)s^2 + p q s + K has a pole
sum -(p + q) independent of K, so the third pole is -(p + q) - 2 Re(pair); K is the product.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Root-locus pole-sum property",
    "family": "closed-loop-pole-sum-third-pole",
    "axis_a": "A5",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {"closed-loop poles": "closed-loop poles"}

# (p, q, a, b-display, b-squared): pair at -a +- i b.
CASES = [(2, 4, "1/2", "\\frac{\\sqrt{11}}{2}", "11/4"),
         (1, 5, "1/4", "\\frac{\\sqrt{35}}{4}", "35/16"),
         (3, 3, "1/2", "\\frac{\\sqrt{15}}{2}", "15/4")]


def render(seed):
    assert isinstance(seed, int)
    k = Random(seed).randrange(len(CASES))
    p, q, a, b_tex, _ = CASES[k]
    den = f"s(s+{p})^{{2}}" if p == q else f"s(s+{p})(s+{q})"
    a_tex = "\\frac{1}{2}" if a == "1/2" else "\\frac{1}{4}"
    prompt = (
        f"For the unity negative-feedback loop with $L(s)=\\dfrac{{K}}{{{den}}}$, one value "
        f"$K>0$ places two of the closed-loop poles at $s=-{a_tex}\\pm i{b_tex}$. Give the "
        "third closed-loop pole and that value of $K$ as an ordered pair (pole, $K$). Give "
        "exact values."
    )
    return prompt, k


def solve_symbolic(k):
    import sympy as sp

    p, q, a, _, b2 = CASES[k]
    a, b2 = sp.Rational(a), sp.Rational(b2)
    s, K, c = sp.symbols("s K c")
    char = sp.expand(s * (s + p) * (s + q) + K)
    target = sp.expand((s**2 + 2 * a * s + a**2 + b2) * (s + c))
    sol = sp.solve(sp.Poly(char - target, s).all_coeffs(), [K, c], dict=True)
    assert len(sol) == 1 and sol[0][K] > 0
    return (-sol[0][c], sol[0][K])


def solve_numeric(k):
    import numpy as np
    import sympy as sp
    from scipy.optimize import brentq

    from verify._lib.answer import numbers_match

    p, q, a, _, b2 = CASES[k]
    a, b = float(sp.Rational(a)), float(sp.sqrt(sp.Rational(b2)))

    def pair_real(kv):
        roots = np.roots([1.0, p + q, p * q, kv])
        cplx = [r for r in roots if abs(r.imag) > 1e-9]
        return (cplx[0].real if cplx else -10.0) + a

    # Sweep K upward from the breakaway; the complex pair's real part moves right with K.
    grid = np.linspace(0.5, 200, 4000)
    vals = [pair_real(g) for g in grid]
    i = next(j for j in range(1, len(grid)) if vals[j - 1] < 0 <= vals[j] and vals[j - 1] > -9)
    kv = brentq(pair_real, grid[i - 1], grid[i], xtol=1e-14)
    roots = np.roots([1.0, p + q, p * q, kv])
    third = min((r for r in roots if abs(r.imag) < 1e-9), key=lambda r: r.real).real
    cplx = [r for r in roots if abs(r.imag) > 1e-9]
    assert numbers_match(abs(cplx[0].imag), b, rtol=1e-8, atol=0)
    exact_third = -(p + q) + 2 * sp.Rational(CASES[k][2])
    exact_k = -exact_third * (sp.Rational(CASES[k][2]) ** 2 + sp.Rational(CASES[k][4]))
    assert numbers_match(third, float(exact_third), rtol=1e-9, atol=0)
    assert numbers_match(kv, float(exact_k), rtol=1e-9, atol=0)
    return (exact_third, exact_k)
