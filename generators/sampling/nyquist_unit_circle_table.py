"""Discrete-time Nyquist count from a tabulated locus of L(e^{jw}) with an unstable pole.

Conventions: config/conventions.md (discrete-time unity negative feedback; closed-loop poles are
roots of 1 + L(z) = 0; instability means |z| > 1). With the unit circle traversed
counterclockwise (w from -pi to pi) and deg N < deg D, Z = N + P where N counts clockwise
encirclements of -1 and P, Z count poles of L and of the closed loop with |z| > 1.

Anti-shortcut guards applied in render(seed):
- the locus endpoints L(1) and L(-1) are real, so they act as half crossings; the interior
  locus crosses the negative real axis left of -1 at least once;
- Z is neither 0 nor P, so neither "stable" nor "N = 0" is right;
- every crossing and both endpoints are at least 0.05 from -1, and every closed-loop pole is
  at least 0.02 from the unit circle.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Discrete-time Nyquist criterion",
    "family": "nyquist-unit-circle-table",
    "axis_a": "A9",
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


def _sample(rng):
    gain = rng.choice(["0.2", "0.3", "0.5", "0.8", "1", "1.5", "2", "3"])
    zeros = tuple(sorted(rng.sample(["-0.8", "-0.5", "0", "0.3", "0.6"], rng.choice([1, 2])),
                         key=Fraction))
    unstable = rng.choice(["1.1", "1.2", "1.5", "2", "-1.25", "-1.5"])
    a0 = rng.choice(["0.64", "0.81", "0.9025"])
    a1 = rng.choice(["-1.6", "-1.2", "-0.8", "0", "0.8", "1.2", "1.6"])
    extra = tuple(rng.sample(["-0.3", "0.2", "0.5"], rng.choice([0, 1])))
    if Fraction(a1) ** 2 >= 4 * Fraction(a0):
        return None
    return gain, zeros, unstable, (a1, a0), extra


def _exact(params):
    """Numerator and denominator coefficient lists (Fractions), highest power first."""
    gain, zeros, unstable, (a1, a0), extra = params
    q = Fraction

    def mul(a, b):
        out = [q(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out

    num = [q(gain)]
    for z in zeros:
        num = mul(num, [q(1), -q(z)])
    den = mul([q(1), -q(unstable)], [q(1), q(a1), q(a0)])
    for p in extra:
        den = mul(den, [q(1), -q(p)])
    return num, den


def _floats(params):
    import numpy as np

    num, den = _exact(params)
    return np.array([float(c) for c in num]), np.array([float(c) for c in den])


def _closed(params):
    num, den = _exact(params)
    num = [Fraction(0)] * (len(den) - len(num)) + num
    return [a + b for a, b in zip(den, num, strict=True)]


def _crossings(params):
    import numpy as np
    from scipy.optimize import brentq

    num, den = _floats(params)

    def loop(w):
        z = np.exp(1j * w)
        return np.polyval(num, z) / np.polyval(den, z)

    w = np.linspace(1e-9, np.pi - 1e-9, 200001)
    v = loop(w)
    out = []
    for i in np.nonzero(np.sign(v.imag[:-1]) != np.sign(v.imag[1:]))[0]:
        r = brentq(lambda x: loop(x).imag, w[i], w[i + 1], xtol=1e-15, rtol=1e-15)
        if loop(r).real < 0:
            out.append((r, loop(r).real))
    return out, loop


def _admissible(params):
    import numpy as np

    if params is None:
        return None
    num, den = _floats(params)
    roots = np.roots(np.polyadd(den, num))
    z = int(np.sum(np.abs(roots) > 1))
    if np.min(np.abs(np.abs(roots) - 1)) < 0.02 or z in (0, 1):
        return None
    xs, loop = _crossings(params)
    ends = [loop(0.0).real, loop(np.pi).real]
    if any(abs(v + 1) < 0.05 for v in ends) or any(abs(x[1] + 1) < 0.05 for x in xs):
        return None
    if not any(x[1] < -1 for x in xs):
        return None
    if _bilinear_count(params) is None:
        return None
    return xs, loop


def _bilinear_count(params):
    """Exact count of closed-loop roots with |z| > 1 via z = (1+w)/(1-w) and Routh in w."""
    c = _closed(params)
    n = len(c) - 1
    # sum_k c_k (1+w)^(n-k) (1-w)^k, coefficients in w (highest first).
    poly = [Fraction(0)] * (n + 1)
    for k, ck in enumerate(c):
        term = [Fraction(1)]
        for _ in range(n - k):
            term = [a + b for a, b in zip([*term, 0], [0, *term], strict=True)]
        for _ in range(k):
            term = [a - b for a, b in zip([*term, 0], [0, *term], strict=True)]
        # term is in ascending powers of w; accumulate into descending order.
        for power, coef in enumerate(term):
            poly[n - power] += ck * coef
    if poly[0] == 0:
        return None
    rows = [poly[0::2], poly[1::2]]
    width = len(rows[0])
    rows = [r + [Fraction(0)] * (width - len(r)) for r in rows]
    while len(rows) < len(poly):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return None
        rows.append([(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)]
                    + [Fraction(0)])
    col = [r[0] for r in rows]
    return sum(1 for x, y in zip(col, col[1:], strict=False) if (x > 0) != (y > 0))


def _table(xs, loop):
    import numpy as np

    marks = {0.0, float(np.pi)} | {x[0] for x in xs}
    pool = []
    for w in np.linspace(0.05, 3.1, 120):
        w = round(float(w), 2)
        if w not in pool and all(abs(w - m) > 0.04 for m in marks):
            pool.append(w)
    need = 16 - len(marks)
    if need < 0 or len(pool) < need:
        raise AssertionError("table size")
    marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/sample) | Re $L(e^{j\\omega})$ | Im $L(e^{j\\omega})$ |",
             "|---|---|---|"]
    for w in sorted(marks):
        v = loop(w)
        cells = [f"{x:.4f}" for x in (v.real, v.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    return "\n".join(lines)


def _factored(params):
    gain, zeros, unstable, (a1, a0), extra = params

    def lin(r):
        r = Fraction(r)
        if r == 0:
            return "z"
        return f"(z-{_dec(r)})" if r > 0 else f"(z+{_dec(-r)})"

    num = _dec(gain) + "".join(lin(z) for z in zeros)
    a1f = Fraction(a1)
    mid = "" if a1f == 0 else (f"+{_dec(a1f)}z" if a1f > 0 else f"-{_dec(-a1f)}z")
    den = lin(unstable) + f"(z^{{2}}{mid}+{_dec(a0)})" + "".join(lin(p) for p in extra)
    return num, den


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        got = _admissible(params)
        if not got:
            continue
        try:
            table = _table(*got)
        except AssertionError:
            continue
        break
    num, den = _factored(params)
    prompt = (
        "A discrete-time loop with unity negative feedback has the loop transfer function\n"
        "$$\n"
        f"L(z)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "The table lists $L(e^{j\\omega})$ for selected $\\omega$ in $[0,\\pi]$, including "
        "$\\omega=0$, $\\omega=\\pi$ and every $\\omega$ in $(0,\\pi)$ at which the locus crosses "
        "the negative real axis; entries are rounded to 4 decimal places, and "
        "$L(e^{-j\\omega})$ is the complex conjugate of $L(e^{j\\omega})$.\n\n"
        f"{table}\n\n"
        "Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of "
        "$L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by "
        "$L(e^{j\\omega})$ as $\\omega$ increases from $-\\pi$ to $\\pi$. Find $Z$, the number "
        "of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    return sp.Integer(_bilinear_count(params))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    num, den = _floats(params)
    w = np.linspace(-np.pi, np.pi, 2000001)
    z = np.exp(1j * w)
    ret = 1 + np.polyval(num, z) / np.polyval(den, z)
    ccw = (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
    assert numbers_match(ccw, round(ccw), rtol=0, atol=1e-6)
    p = int(np.sum(np.abs(np.roots(den)) > 1))
    assert p == 1
    zc = -round(ccw) + p
    assert zc == int(np.sum(np.abs(np.roots(np.polyadd(den, num))) > 1))
    return zc
