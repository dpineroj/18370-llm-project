"""True/false: about which axis is a root locus symmetric?

Conventions: config/conventions.md.

Closed-loop polynomials have real coefficients, so roots come in conjugate pairs: the locus is
symmetric about the real axis (true) but not, in general, about the imaginary axis (false; e.g.
K/(s(s+2)) has a branch on [-2, 0] only).
"""

META = {
    "target_section": "q2",
    "topic": "Root-locus symmetry",
    "family": "root-locus-symmetry-claim",
    "axis_a": "A5",
    "axis_b": "B6",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"real-coefficient": "real-coefficient"}

CLAIMS = (("real", "real axis"), ("imag", "imaginary axis"))


def render(seed):
    assert isinstance(seed, int)
    key, axis = CLAIMS[seed % 2]
    prompt = (
        "Claim: for every real-coefficient rational open-loop transfer function $L(s)$, the root "
        f"locus of $1+KL(s)=0$ for $K>0$ is symmetric about the {axis}. Is the claim true or "
        "false? Answer true or false."
    )
    return prompt, key


def solve_symbolic(key):
    import sympy as sp

    s, k = sp.symbols("s K")
    poly = sp.Poly(s * (s + 2) * (s + 5) + k * (s + 1), s)
    # K = 30 gives a complex pair plus a real root; compare roots to high precision.
    roots = sp.Poly(poly.as_expr().subs(k, 30), s).nroots(n=40)
    conj_ok = all(any(abs(sp.conjugate(r) - q) < 1e-30 for q in roots) for r in roots)
    mirror_ok = all(any(abs(-sp.conjugate(r) - q) < 1e-30 for q in roots) for r in roots)
    return bool(conj_ok) if key == "real" else bool(mirror_ok)


def solve_numeric(key):
    import numpy as np

    from verify._lib.answer import numbers_match

    rng = np.random.default_rng(11)
    ok_real, ok_imag = True, True
    for _ in range(50):
        den = np.poly(-rng.uniform(0, 5, 3))
        num = np.poly(-rng.uniform(0, 5, 1))
        for kv in (0.5, 5.0):
            r = np.sort_complex(np.roots(np.polyadd(den, kv * num)))
            ok_real &= np.allclose(np.sort_complex(np.conj(r)), r, atol=1e-8)
            ok_imag &= np.allclose(np.sort_complex(-np.conj(r)), r, atol=1e-8)
    assert numbers_match(float(ok_real), 1.0, rtol=0, atol=0)
    return bool(ok_real if key == "real" else ok_imag)
