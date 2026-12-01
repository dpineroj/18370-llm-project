"""Closed-loop RHP root count of a delayed loop with an unstable pole (Nyquist; no Routh).

Conventions: config/conventions.md (unity negative feedback; Nyquist criterion Z = N + P with N
counted clockwise as w runs from -infinity to +infinity; Z counts roots of 1 + L(s) = 0 with
positive real part, of which there are finitely many for this strictly proper delayed loop).

L(s) = K e^{-tau s} / ((s - p)(s + b)) has P = 1. The characteristic equation is transcendental,
so Routh-Hurwitz cannot be applied; the count must come from the Nyquist locus.

Anti-shortcut guards applied in render(seed):
- Z is neither 0 nor P;
- the locus crosses the negative real axis left of -1 at least twice for w > 0, and L(0) and
  every crossing are at least 0.05 from -1;
- every root of 1 + L(s) = 0 is at least 0.05 from the imaginary axis.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Nyquist criterion for a delayed unstable loop",
    "family": "nyquist-delay-unstable-root-count",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "$Z=N+P$": "$Z=N+P$",
    "clockwise encirclements of $-1$": "clockwise encirclements of $-1$",
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _loop(params):
    k, tau, p, b = (float(Fraction(x)) for x in params)

    def loop(w):
        import numpy as np

        s = 1j * w
        return k * np.exp(-tau * s) / ((s - p) * (s + b))

    return loop


def _crossings(params):
    """Negative-real-axis crossings for w > 0 as (w, Re L)."""
    import numpy as np
    from scipy.optimize import brentq

    loop = _loop(params)
    k, tau, p, b = (float(Fraction(x)) for x in params)
    top = 60.0 / tau + 10 * (p + b) + 10
    w = np.linspace(1e-6, top, 400001)
    vals = loop(w)
    out = []
    for i in np.nonzero(np.sign(vals.imag[:-1]) != np.sign(vals.imag[1:]))[0]:
        root = brentq(lambda x: loop(x).imag, w[i], w[i + 1], xtol=1e-14, rtol=1e-15)
        re = loop(root).real
        if re < 0:
            out.append((root, re))
    return out


def _rhp_roots(params, dps=30):
    """Roots of (s - p)(s + b) + K e^{-tau s} with Re s > 0, by Newton from a covering grid."""
    import mpmath as mp

    mp.mp.dps = dps
    k, tau, p, b = (mp.mpf(Fraction(x).numerator) / Fraction(x).denominator for x in params)

    def f(s):
        return (s - p) * (s + b) + k * mp.exp(-tau * s)

    # For Re s >= 0, |e^{-tau s}| <= 1, so every root obeys |s - p||s + b| <= K, hence
    # |s| <= R below; the grid covers the quarter disk (conjugates give the rest).
    radius = max(p, b) + mp.sqrt(k) + 1
    found = []
    steps = 40
    for i in range(steps + 1):
        for j in range(steps + 1):
            guess = mp.mpc(radius * i / steps, radius * j / steps)
            try:
                root = mp.findroot(f, guess, tol=mp.mpf(10) ** (-dps + 5), maxsteps=60)
            except (ValueError, ZeroDivisionError):
                continue
            if mp.re(root) <= 0 or abs(f(root)) > mp.mpf(10) ** (-dps + 8) or abs(root) > radius:
                continue
            root = mp.mpc(mp.re(root), abs(mp.im(root)))
            if all(abs(root - r) > mp.mpf("1e-12") for r in found):
                found.append(root)
    return found, radius


def _admissible(params):
    import numpy as np

    k, tau, p, b = (float(Fraction(x)) for x in params)
    l0 = -k / (p * b)
    xs = _crossings(params)
    if abs(l0 + 1) < 0.05 or any(abs(x[1] + 1) < 0.05 for x in xs):
        return None
    if sum(1 for x in xs if x[1] < -1) < 2:
        return None
    # Winding count (fast floating screen).
    w = np.concatenate([np.linspace(0.0, 200.0, 400001), np.geomspace(200.0, 1e6, 100001)[1:]])
    ret = 1 + _loop(params)(w)
    z = round(-2 * (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)) + 1
    if z in (0, 1):
        return None
    roots = _rhp_roots_float(params)
    count = sum(2 if abs(r.imag) > 1e-9 else 1 for r in roots)
    if count != z or any(r.real < 0.05 for r in roots):
        return None
    return xs


def _rhp_roots_float(params):
    """Fast floating screen: vectorized Newton from the same covering grid."""
    import numpy as np

    k, tau, p, b = (float(Fraction(x)) for x in params)
    radius = max(p, b) + np.sqrt(k) + 1
    g = np.linspace(0.0, radius, 61)
    s = (g[:, None] + 1j * g[None, :]).ravel()
    for _ in range(80):
        e = k * np.exp(-tau * s)
        f = (s - p) * (s + b) + e
        df = 2 * s + b - p - tau * e
        s = s - f / df
    f = (s - p) * (s + b) + k * np.exp(-tau * s)
    good = s[(np.abs(f) < 1e-9) & (s.real > 0) & (np.abs(s) <= radius)]
    found = []
    for r in good:
        r = complex(r.real, abs(r.imag))
        if all(abs(r - q) > 1e-7 for q in found):
            found.append(r)
    return found


def _table(params, xs):
    import numpy as np

    loop = _loop(params)
    marks = {0.0} | {x[0] for x in xs if x[1] < -0.2}
    top = 1.3 * max(marks)
    pool = []
    for w in np.geomspace(0.05 * top, top, 80):
        w = float(f"{w:.2g}")
        if w not in pool and all(abs(w - m) > 0.03 * max(w, 0.05) for m in marks):
            pool.append(w)
    need = 16 - len(marks)
    if need < 0 or len(pool) < need:
        raise AssertionError("table size out of range")
    marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/s) | Re $L(j\\omega)$ | Im $L(j\\omega)$ |", "|---|---|---|"]
    for w in sorted(marks):
        val = loop(w)
        cells = [f"{v:.4f}" for v in (val.real, val.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    return "\n".join(lines)


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = (
            rng.choice(["10", "12", "15", "20", "25", "30", "40", "50"]),
            rng.choice(["1", "1.5", "2", "2.5", "3"]),
            rng.choice(["0.2", "0.25", "0.5", "1"]),
            rng.choice(["0.5", "1", "2", "4"]),
        )
        xs = _admissible(params)
        if not xs:
            continue
        try:
            table = _table(params, xs)
        except AssertionError:
            continue
        break
    k, tau, p, b = (_dec(x) for x in params)
    prompt = (
        "A loop with unity negative feedback has the loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{{k}\\,e^{{-{tau}s}}}}{{(s-{p})(s+{b})}}\n"
        "$$\n"
        "with time in seconds. The table lists $L(j\\omega)$ at selected frequencies, "
        "including every frequency $\\omega>0$ at which the locus crosses the negative real "
        "axis to the left of $-0.2$; entries are rounded to 4 decimal places, and "
        "$L(-j\\omega)$ is the complex conjugate of $L(j\\omega)$.\n\n"
        f"{table}\n\n"
        "Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in "
        "the open right half-plane and $N$ is the net number of clockwise encirclements of "
        "$-1$ by $L(j\\omega)$ as $\\omega$ increases from $-\\infty$ to $+\\infty$. Find $Z$, "
        "the number of roots of $1+L(s)=0$ with positive real part. Give $Z$ as a single "
        "integer."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    # Independent of the Nyquist plot: locate every root with Re s > 0 inside the proven
    # bounding disk by high-precision Newton iteration from a covering grid.
    roots, _ = _rhp_roots(params, dps=30)
    return sp.Integer(sum(2 if abs(complex(r).imag) > 1e-12 else 1 for r in roots))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    loop = _loop(params)
    # Nyquist winding of 1 + L(jw); conjugate symmetry doubles the w >= 0 sweep.
    w = np.concatenate([np.linspace(0.0, 200.0, 2000001), np.geomspace(200.0, 1e7, 200001)[1:]])
    ret = 1 + loop(w)
    turns = 2 * (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
    clockwise = -turns
    assert numbers_match(clockwise, round(clockwise), rtol=0, atol=1e-3)
    return round(clockwise) + 1
