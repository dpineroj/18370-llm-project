"""Closed-loop RHP pole count from a tabulated Nyquist locus with two unstable open-loop poles.

Conventions: config/conventions.md (unity negative feedback; Nyquist criterion Z = N + P with
N the net number of clockwise encirclements of -1 as w runs from -infinity to +infinity).

Anti-shortcut guards applied in render(seed):
- L(jw) crosses the negative real axis at least twice to the left of -1 with opposite
  directions (one clockwise and one counterclockwise contribution) and at least once
  between -1 and 0, so a single-crossing heuristic miscounts N;
- every real-axis crossing and L(0) is at least 0.05 away from -1, and every closed-loop
  root is at least 0.05 away from the imaginary axis, so the tabulated rounding cannot
  change the count;
- the exact Routh first column has no zero entry (the symbolic count needs no epsilon);
- Z != P (here Z is 0 or 4: the closed-loop constant term is positive, so Z is even), so the
  "opposite crossings cancel, hence N = 0 and Z = P" shortcut is wrong.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Nyquist criterion with two unstable open-loop poles",
    "family": "nyquist-table-two-rhp-poles",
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

UNSTABLE = 2


def _dec(x):
    return format(float(Fraction(x)), "g")


def _sample(rng):
    zeros = rng.sample(["0.5", "1", "2", "3", "4", "5", "6", "8", "10"], rng.choice([1, 2, 3, 4]))
    if rng.random() < 0.5:
        rhp = ("real", *sorted(rng.sample(["0.5", "1", "2", "3", "4", "5"], 2), key=Fraction))
    else:
        rhp = ("pair", rng.choice(["0.25", "0.5", "1"]), rng.choice(["1", "2", "3"]))
    freqs = rng.sample(["1.5", "2", "3", "4", "5", "6", "8", "10"], rng.choice([1, 2]))
    res = tuple((rng.choice(["0.02", "0.05", "0.1", "0.15"]), w)
                for w in sorted(freqs, key=Fraction))
    extra = [rng.choice(["0.5", "1", "2", "5", "10"]) for _ in range(rng.choice([0, 1]))]
    gain = rng.choice(["1", "2", "3", "5", "8", "10", "15", "20", "30", "50", "80", "100",
                       "150", "200", "300"])
    zeros, extra = tuple(sorted(zeros, key=Fraction)), tuple(sorted(extra, key=Fraction))
    return gain, zeros, rhp, res, extra


def _polys(params):
    """Exact (numerator, denominator) coefficient lists, highest power first."""
    import sympy as sp

    gain, zeros, rhp, res, extra = params
    s = sp.Symbol("s")
    q = sp.Rational
    num = q(gain) * sp.prod([s + q(z) for z in zeros])
    if rhp[0] == "real":
        unstable = (s - q(rhp[1])) * (s - q(rhp[2]))
    else:
        unstable = s**2 - 2 * q(rhp[1]) * s + q(rhp[1]) ** 2 + q(rhp[2]) ** 2
    den = unstable * sp.prod([s**2 + 2 * q(z) * q(w) * s + q(w) ** 2 for z, w in res])
    den *= sp.prod([s + q(p) for p in extra])
    return sp.Poly(num, s).all_coeffs(), sp.Poly(sp.expand(den), s).all_coeffs()


def _routh_first_column(coeffs):
    rows = [list(coeffs[0::2]), list(coeffs[1::2])]
    width = len(rows[0])
    rows = [r + [0] * (width - len(r)) for r in rows]
    while len(rows) < len(coeffs):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return None
        new = [(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [0]
        rows.append(new)
    return [r[0] for r in rows]


def _closed_loop(params):
    num, den = _polys(params)
    num = [0] * (len(den) - len(num)) + list(num)
    return [a + b for a, b in zip(den, num, strict=True)]


def _crossings(num, den):
    """Negative-real-axis crossings (w > 0) of N(jw)/D(jw): (w, Re, dIm/dw sign)."""
    import numpy as np

    def split(p):
        n = len(p) - 1
        re, im = np.poly1d([0.0]), np.poly1d([0.0])
        for k, c in enumerate(p):
            e = n - k
            term = float(c) * np.poly1d([1.0] + [0.0] * e)
            re += [1, 0, -1, 0][e % 4] * term
            im += [0, 1, 0, -1][e % 4] * term
        return re, im

    nr, ni = split(num)
    dr, di = split(den)
    imag, real, mag = ni * dr - nr * di, nr * dr + ni * di, dr * dr + di * di
    out = []
    for r in sorted(r.real for r in imag.r if abs(r.imag) < 1e-9 and r.real > 1e-9):
        re = real(r) / mag(r)
        if re < 0:
            out.append((r, re, float(np.sign(np.polyder(imag)(r)))))
    return out


def _float_polys(params):
    import numpy as np

    gain, zeros, rhp, res, extra = params
    f = lambda x: float(Fraction(x))  # noqa: E731
    num = f(gain) * np.poly([-f(z) for z in zeros])
    if rhp[0] == "real":
        unstable = np.poly([f(rhp[1]), f(rhp[2])])
    else:
        unstable = np.array([1.0, -2 * f(rhp[1]), f(rhp[1]) ** 2 + f(rhp[2]) ** 2])
    den = np.polymul(unstable, np.poly([-f(p) for p in extra]))
    for z, w in res:
        den = np.polymul(den, [1.0, 2 * f(z) * f(w), f(w) ** 2])
    return num, den


def _admissible(params):
    import numpy as np

    num, den = _float_polys(params)
    if len(num) >= len(den):
        return None
    xs = _crossings(num, den)
    l0 = float(num[-1] / den[-1])
    if abs(l0 + 1) < 0.05 or any(abs(x[1] + 1) < 0.05 for x in xs):
        return None
    left = [x for x in xs if x[1] < -1]
    right = [x for x in xs if -1 < x[1] < 0]
    if len(left) < 2 or {x[2] for x in left} != {-1.0, 1.0} or not right:
        return None
    roots = np.roots(np.polyadd(den, num))
    if np.min(np.abs(roots.real)) < 0.05 or int(np.sum(roots.real > 0)) == UNSTABLE:
        return None
    if _routh_first_column([Fraction(c) for c in _closed_loop(params)]) is None:
        return None
    return xs


def _table(params, xs):
    import numpy as np

    num, den = _polys(params)
    marks = {0.0} | {x[0] for x in xs}
    top = 3 * max(x[0] for x in xs)
    pool = []
    for w in np.geomspace(0.02 * top, top, 80):
        w = float(f"{w:.2g}")
        if w not in pool and all(abs(w - m) > 0.03 * max(w, 0.1) for m in marks):
            pool.append(w)
    need = 16 - len(marks)
    if need > 0:
        if len(pool) < need:
            raise AssertionError("not enough distinct table frequencies")
        marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/s) | Re $L(j\\omega)$ | Im $L(j\\omega)$ |", "|---|---|---|"]
    for w in sorted(marks):
        val = np.polyval([float(c) for c in num], 1j * w) / np.polyval(
            [float(c) for c in den], 1j * w)
        cells = [f"{v:.4f}" for v in (val.real, val.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    assert 14 <= len(lines) - 2 <= 18
    return "\n".join(lines)


def _coef(x):
    return "" if Fraction(x) == 1 else _dec(x)


def _factored(params):
    gain, zeros, rhp, res, extra = params
    q = Fraction
    num = _dec(gain) + "".join(f"(s+{_dec(z)})" for z in zeros)
    if rhp[0] == "real":
        den = f"(s-{_dec(rhp[1])})(s-{_dec(rhp[2])})"
    else:
        den = f"(s^{{2}}-{_coef(2 * q(rhp[1]))}s+{_dec(q(rhp[1]) ** 2 + q(rhp[2]) ** 2)})"
    for z, w in res:
        den += f"(s^{{2}}+{_coef(2 * q(z) * q(w))}s+{_dec(q(w) ** 2)})"
    den += "".join(f"(s+{_dec(p)})" for p in extra)
    return num, den


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        xs = _admissible(params)
        if xs:
            try:
                table = _table(params, xs)
            except AssertionError:
                continue
            break
    num, den = _factored(params)
    prompt = (
        "A loop with unity negative feedback has the loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "The table lists $L(j\\omega)$ at selected frequencies, including every frequency "
        "$\\omega>0$ at which the locus crosses the negative real axis; entries are rounded "
        "to 4 decimal places, and $L(-j\\omega)$ is the complex conjugate of $L(j\\omega)$.\n\n"
        f"{table}\n\n"
        "Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in "
        "the open right half-plane and $N$ is the net number of clockwise encirclements of "
        "$-1$ by $L(j\\omega)$ as $\\omega$ increases from $-\\infty$ to $+\\infty$. Find $Z$, "
        "the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. "
        "Give $Z$ as a single integer."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    # Exact Routh array of the closed-loop polynomial D + N with rational coefficients.
    column = _routh_first_column([sp.Rational(c) for c in _closed_loop(params)])
    signs = [sp.sign(c) for c in column]
    return sp.Integer(sum(1 for a, b in zip(signs, signs[1:], strict=False) if a != b))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    num, den = (np.array([float(c) for c in p]) for p in _polys(params))
    # Independent route: winding of 1 + L(jw); conjugate symmetry doubles the w >= 0 sweep.
    w = np.concatenate([np.linspace(0.0, 60.0, 600001), np.geomspace(60.0, 1e7, 200001)[1:]])
    ret = 1 + np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
    turns = 2 * (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
    clockwise = -turns
    assert numbers_match(clockwise, round(clockwise), rtol=0, atol=1e-3)
    p = int(np.sum(np.roots(den).real > 0))
    assert p == UNSTABLE
    z = round(clockwise) + p
    closed = np.polyadd(den, num)
    assert z == int(np.sum(np.roots(closed).real > 0))
    return z
